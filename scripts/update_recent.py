#!/usr/bin/env python3
"""
Fetch Abdualhadi Khalifa's latest original (non-fork) repositories from the
GitHub API, refresh data/recent_repos.json, and regenerate assets/recent-ledger.svg
plus the compact quick-links block inside README.md (between markers).

Pure Python standard library — designed to run unattended in GitHub Actions.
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
sys.path.insert(0, str(ROOT / "scripts"))
import build_assets  # noqa: E402

USER = "absholi7ly"
SKIP_REPOS = {"absholi7ly", "absholi7ly.github.io"}
CACHE_PATH = ROOT / "data" / "recent_repos.json"
LEDGER_PATH = ROOT / "assets" / "recent-ledger.svg"
README_PATH = ROOT / "README.md"

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.IGNORECASE)

# Human-curated concise metadata overrides for known flagship repositories
CURATED_META: Dict[str, Dict[str, str]] = {
    "Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell": {
        "title": "Deep-Technical-Report · PHP2Shell",
        "tag": "MONOGRAPH",
        "lang": "REPORT",
        "status": "PUBLISHED",
        "summary": "12-section Zend patch diff, SAPI matrix & Docker lab",
        "tone": "rust",
    },
    "Php2shell-Scanner": {
        "title": "Php2shell-Scanner",
        "tag": "DEFENSE TOOL",
        "lang": "PYTHON",
        "status": "RELEASE v1.0",
        "summary": "Zero-exploit SOC/CERT exposure auditor & php.ini check",
        "tone": "teal",
    },
    "PoC-Pods-Unauthenticated-Privilege-Escalation": {
        "title": "PoC-Pods-Unauthenticated-PrivEsc",
        "tag": "CVE-2026-19598",
        "lang": "PYTHON",
        "status": "VERIFIED POC",
        "summary": "Async aiohttp PoC for pods_error() check bypass",
        "tone": "copper",
    },
    "Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE": {
        "title": "Elementor-Pro-Upload-to-RCE",
        "tag": "CVE-2026-32475",
        "lang": "PYTHON",
        "status": "VERIFIED POC",
        "summary": "Dual-loop UPLOAD_ERR_NO_FILE validation bypass PoC",
        "tone": "copper",
    },
    "jsPDF-Object-Injection": {
        "title": "jsPDF-Object-Injection",
        "tag": "CVE-2026-25755",
        "lang": "ADVISORY",
        "status": "WRITE-UP",
        "summary": "Root-cause analysis of addJS() PDF object injection",
        "tone": "slate",
    },
    "CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass": {
        "title": "FortiCloud-SSO-Auth-Bypass",
        "tag": "CVE-2026-24858",
        "lang": "ADVISORY",
        "status": "WRITE-UP",
        "summary": "SSO token bypass & FortiOS / FMG / FAZ build matrix",
        "tone": "slate",
    },
}


def fetch_repos() -> List[Dict]:
    url = f"https://api.github.com/users/{USER}/repos?per_page=30&sort=pushed&type=owner"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "absholi7ly-profile-ledger",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def normalize(repo: Dict) -> Dict[str, str]:
    name = repo["name"]
    pushed = (repo.get("pushed_at") or "")[:10]
    if name in CURATED_META:
        item = dict(CURATED_META[name])
        item["repo"] = name
        item["date"] = pushed
        return item

    desc = " ".join((repo.get("description") or "").split())
    cve = CVE_RE.search(name) or CVE_RE.search(desc)
    lang = (repo.get("language") or "DOCS").upper()
    if "scanner" in name.lower() or "tool" in desc.lower():
        status, tone = "TOOL", "teal"
    elif "poc" in name.lower() or "exploit" in name.lower():
        status, tone = "POC", "copper"
    elif "report" in name.lower() or "analysis" in desc.lower():
        status, tone = "REPORT", "rust"
    else:
        status, tone = "PUBLISHED", "slate"

    short_title = name.replace("_", " ").replace("-", " ")
    if len(short_title) > 34:
        short_title = short_title[:33].rstrip() + "…"

    return {
        "title": short_title,
        "repo": name,
        "tag": cve.group(0).upper() if cve else lang,
        "lang": lang,
        "date": pushed,
        "status": status,
        "summary": desc[:61].rstrip() + ("…" if len(desc) > 61 else "") if desc else "Technical research repository",
        "tone": tone,
    }


def update_readme_links(items: List[Dict[str, str]]) -> None:
    if not README_PATH.exists():
        return
    txt = README_PATH.read_text(encoding="utf-8")
    start = "<!-- RECENT-LINKS:START -->"
    end = "<!-- RECENT-LINKS:END -->"
    if start not in txt or end not in txt:
        return
    links = " &nbsp;·&nbsp; ".join(
        f'<a href="https://github.com/{USER}/{it["repo"]}"><strong>0{i+1} {build_assets.esc(it["title"].split(" · ")[-1].split("-")[0][:14])}</strong></a>'
        for i, it in enumerate(items[:6])
    )
    block = f'{start}\n  <sub><strong>LATEST</strong> &nbsp;·&nbsp; {links}</sub>\n  {end}'
    updated = re.sub(
        re.escape(start) + r".*?" + re.escape(end),
        block,
        txt,
        flags=re.DOTALL,
    )
    README_PATH.write_text(updated, encoding="utf-8")


def main() -> None:
    try:
        raw = fetch_repos()
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"Skipping remote fetch ({exc}); keeping existing ledger.", file=sys.stderr)
        return

    own = [
        r for r in raw
        if not r.get("fork") and not r.get("archived") and r.get("name") not in SKIP_REPOS
    ]
    own.sort(key=lambda r: r.get("pushed_at", ""), reverse=True)
    items = [normalize(r) for r in own[:6]]
    if not items:
        print("No repositories returned; keeping existing ledger.", file=sys.stderr)
        return

    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    label = f"SYNCED {today}"
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(
        json.dumps({"updated_label": label, "items": items}, indent=2) + "\n",
        encoding="utf-8",
    )
    svg = build_assets.build_recent_ledger(items, label)
    LEDGER_PATH.write_text(svg, encoding="utf-8")
    update_readme_links(items)
    print(f"Updated recent-ledger.svg with {len(items)} repositories ({label}).")


if __name__ == "__main__":
    main()
