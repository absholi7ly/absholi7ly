#!/usr/bin/env python3
"""
Refresh the native Markdown "Latest Repositories & Releases" table inside
README.md (between <!-- RECENT-TABLE:START --> and <!-- RECENT-TABLE:END -->)
and cache the snapshot in data/recent_repos.json.

No images generated for text — everything remains crisp, clickable, selectable,
and natively theme-adaptive on GitHub. Pure Python standard library.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
USER = "absholi7ly"
SKIP_REPOS = {"absholi7ly", "absholi7ly.github.io"}
CACHE_PATH = ROOT / "data" / "recent_repos.json"
README_PATH = ROOT / "README.md"

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.IGNORECASE)

CURATED: Dict[str, Dict[str, str]] = {
    "Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell": {
        "label": "PHP2Shell Deep Technical Report",
        "kind": "Monograph · Report",
        "status": "`Published`",
        "summary": "12-section Zend patch diff (`CVE-2026-109618` / `19`), SAPI risk matrix & Docker lab",
    },
    "Php2shell-Scanner": {
        "label": "Php2shell-Scanner",
        "kind": "Python · Defensive",
        "status": "`Release v1.0`",
        "summary": "Non-destructive SOC/CERT exposure auditor & local `php.ini` readiness check",
    },
    "PoC-Pods-Unauthenticated-Privilege-Escalation": {
        "label": "Pods PrivEsc PoC",
        "kind": "Python · `CVE-2026-19598`",
        "status": "`PoC Published`",
        "summary": "Async `aiohttp` PoC for non-terminating `pods_error()` handling *(credit: Wordfence)*",
    },
    "Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE": {
        "label": "Elementor Pro Upload RCE PoC",
        "kind": "Python · `CVE-2026-32475`",
        "status": "`PoC Published`",
        "summary": "Dual-loop `UPLOAD_ERR_NO_FILE` validation bypass *(credit: Tin Pham / Patchstack)*",
    },
    "jsPDF-Object-Injection": {
        "label": "jsPDF Object Injection",
        "kind": "Write-up · `CVE-2026-25755`",
        "status": "`Advisory`",
        "summary": "Unescaped PDF string delimiters in `addJS()` enabling AcroJS escape (`< 4.2.0`)",
    },
    "CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass": {
        "label": "FortiCloud SSO Auth Bypass",
        "kind": "Write-up · `CVE-2026-24858`",
        "status": "`Advisory`",
        "summary": "SSO token bypass mechanics & affected FortiOS / FortiManager / FortiAnalyzer builds",
    },
}


def fetch_repos() -> List[Dict]:
    url = f"https://api.github.com/users/{USER}/repos?per_page=30&sort=pushed&type=owner"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "absholi7ly-profile-sync",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_row(repo: Dict) -> Dict[str, str]:
    name = repo["name"]
    date = (repo.get("pushed_at") or "")[:10]
    url = f"https://github.com/{USER}/{name}"
    if name in CURATED:
        meta = dict(CURATED[name])
        meta["repo"] = name
        meta["url"] = url
        meta["date"] = date
        return meta

    desc = " ".join((repo.get("description") or "").split())
    cve = CVE_RE.search(name) or CVE_RE.search(desc)
    lang = repo.get("language") or "Write-up"
    kind = f"{lang} · `{cve.group(0).upper()}`" if cve else lang
    status = "`Tool`" if ("scanner" in name.lower() or "tool" in desc.lower()) else (
        "`PoC`" if ("poc" in name.lower() or "exploit" in name.lower()) else "`Published`"
    )
    summary = (desc[:88].rstrip(" ,;:-") + "…") if len(desc) > 88 else (desc or "Security research repository")
    return {
        "label": name.replace("_", " ").replace("-", " ")[:36],
        "repo": name,
        "url": url,
        "kind": kind,
        "status": status,
        "summary": summary.replace("|", "/"),
        "date": date,
    }


def render_table(items: List[Dict[str, str]], synced: str) -> str:
    lines = [
        "| Repository | Focus | Status | Updated |",
        "| :--- | :--- | :---: | :---: |",
    ]
    for it in items:
        lines.append(
            f"| [**{it['label']}**]({it['url']})<br><sub>{it['summary']}</sub> "
            f"| {it['kind']} | {it['status']} | `{it['date']}` |"
        )
    lines.append("")
    lines.append(f"<sub>Auto-synced from public original repositories (forks excluded) · Last sync: `{synced}`</sub>")
    return "\n".join(lines)


def update_readme(table_md: str) -> None:
    txt = README_PATH.read_text(encoding="utf-8")
    start = "<!-- RECENT-TABLE:START -->"
    end = "<!-- RECENT-TABLE:END -->"
    if start not in txt or end not in txt:
        raise RuntimeError("Missing RECENT-TABLE markers in README.md")
    block = f"{start}\n{table_md}\n{end}"
    updated = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, txt, flags=re.DOTALL)
    README_PATH.write_text(updated, encoding="utf-8")


def main() -> None:
    try:
        raw = fetch_repos()
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"Skipping remote fetch ({exc}); keeping existing table.", file=sys.stderr)
        return

    own = [
        r for r in raw
        if not r.get("fork") and not r.get("archived") and r.get("name") not in SKIP_REPOS
    ]
    own.sort(key=lambda r: r.get("pushed_at", ""), reverse=True)
    items = [format_row(r) for r in own[:6]]
    if not items:
        print("No repositories returned; keeping existing table.", file=sys.stderr)
        return

    synced = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(
        json.dumps({"synced": synced, "items": items}, indent=2) + "\n",
        encoding="utf-8",
    )
    update_readme(render_table(items, synced))
    print(f"Updated native recent-repos table ({len(items)} entries, synced {synced}).")


if __name__ == "__main__":
    main()
