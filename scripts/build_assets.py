#!/usr/bin/env python3
"""
Generate lightweight, theme-adaptive (Light & Dark) precision SVG accents
for the absholi7ly GitHub Profile README.

Design rule: Keep the README 80%+ real native GitHub text, links, code, and
tables. SVGs serve ONLY as purposeful visual identity anchors:
  - assets/hero-light.svg & assets/hero-dark.svg (252px compact identity header)
  - assets/workflow-light.svg & assets/workflow-dark.svg (112px 5-stage bus)
  - assets/signal-light.svg & assets/signal-dark.svg (10px animated hairline)

Pure Python stdlib — zero external dependencies, pure SMIL animation.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Dict, List, Tuple
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES: Dict[str, Dict[str, str]] = {
    "light": {
        "bg0": "#F5F7FA",
        "bg1": "#EBF0F5",
        "card": "#FFFFFF",
        "border": "#D0D9E3",
        "rule": "#DDE4EC",
        "ink": "#16202C",
        "ink2": "#455568",
        "muted": "#5E7083",
        "decor": "#C4D0DC",
        "teal": "#0F766E",
        "teal_soft": "#D9F0EC",
        "amber": "#B46524",
        "amber_soft": "#F6E8DA",
        "rust": "#B23A48",
        "grid_op": "0.55",
    },
    "dark": {
        "bg0": "#151B24",
        "bg1": "#1C2430",
        "card": "#202A38",
        "border": "#303D4F",
        "rule": "#283344",
        "ink": "#E6ECF2",
        "ink2": "#A3B1C2",
        "muted": "#8798AC",
        "decor": "#39485D",
        "teal": "#53B8AA",
        "teal_soft": "#1C3536",
        "amber": "#DC9F56",
        "amber_soft": "#382B1E",
        "rust": "#E06D75",
        "grid_op": "0.42",
    },
}

FONT_SANS = '"Segoe UI", "Helvetica Neue", -apple-system, BlinkMacSystemFont, "DejaVu Sans", Arial, sans-serif'
FONT_MONO = '"SFMono-Regular", ui-monospace, Menlo, Consolas, "DejaVu Sans Mono", monospace'


def esc(text: str) -> str:
    return escape(text, {'"': "&quot;"})


def polar(cx: float, cy: float, r: float, deg: float) -> Tuple[float, float]:
    rad = math.radians(deg - 90.0)
    return cx + r * math.cos(rad), cy + r * math.sin(rad)


def arc_path(cx: float, cy: float, r: float, a0: float, a1: float) -> str:
    x1, y1 = polar(cx, cy, r, a0)
    x2, y2 = polar(cx, cy, r, a1)
    large = 1 if ((a1 - a0) % 360) > 180 else 0
    return f"M {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 {large} 1 {x2:.2f} {y2:.2f}"


def sector_path(cx: float, cy: float, r: float, a0: float, a1: float) -> str:
    x1, y1 = polar(cx, cy, r, a0)
    x2, y2 = polar(cx, cy, r, a1)
    return f"M {cx:.2f} {cy:.2f} L {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 0 1 {x2:.2f} {y2:.2f} Z"


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 1200, 252
    uid = f"h-{mode}"
    cx, cy = 1044, 126

    minor: List[str] = []
    major: List[str] = []
    for deg in range(0, 360, 10):
        rin = 86 if deg % 30 == 0 else 91
        x1, y1 = polar(cx, cy, rin, deg)
        x2, y2 = polar(cx, cy, 96, deg)
        (major if deg % 30 == 0 else minor).append(f"M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}")

    fx, fy = cx + 14, cy - 8
    wave_d = f"M {cx-60} {cy+12} L {cx-34} {cy+12} L {cx-24} {cy+2} L {cx-10} {cy+2} L {cx} {cy+12} L {cx+60} {cy+12}"
    fault_d = f"M {cx-60} {cy-8} L {cx-22} {cy-8} L {cx-12} {cy-20} L {cx-2} {cy-8} L {fx} {fy} L {cx+24} {cy-28} L {cx+36} {cy-28} L {cx+46} {cy-8} L {cx+60} {cy-8}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t desc">
  <title id="t">Abdualhadi Khalifa — Cybersecurity Researcher</title>
  <desc id="desc">Identity banner for Abdualhadi Khalifa (@absholi7ly) featuring the AK geometric monogram and an animated fault-line optical reticle.</desc>
  <defs>
    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="100%" stop-color="{t['bg1']}"/>
    </linearGradient>
    <radialGradient id="{uid}-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['teal']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['teal']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{uid}-warm" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['amber']}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{t['amber']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-sweep" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t['teal']}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{t['teal']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['teal']}"/>
      <stop offset="52%" stop-color="{t['amber']}"/>
      <stop offset="100%" stop-color="{t['rust']}"/>
    </linearGradient>
    <linearGradient id="{uid}-beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['amber']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['amber']}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t['amber']}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="{uid}-dots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="14" cy="14" r="0.9" fill="{t['decor']}" opacity="{t['grid_op']}"/>
    </pattern>
    <clipPath id="{uid}-clip">
      <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="12"/>
    </clipPath>
  </defs>

  <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="url(#{uid}-bg)" stroke="{t['border']}" stroke-width="1.2"/>
  <g clip-path="url(#{uid}-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-dots)"/>
    <ellipse cx="1044" cy="126" rx="220" ry="165" fill="url(#{uid}-glow)"/>
    <ellipse cx="210" cy="40" rx="260" ry="130" fill="url(#{uid}-warm)"/>
    <!-- Top precision accent stripe -->
    <rect x="0" y="0" width="{w}" height="3.5" fill="url(#{uid}-bar)"/>

    <!-- Bespoke geometric AK monogram -->
    <g transform="translate(46,42) scale(1.12)">
      <polygon points="24,1 46,13 46,35 24,47 2,35 2,13" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.5"/>
      <path d="M 11 33 L 19 14 L 24 27 M 14.5 26 L 21.5 26" fill="none" stroke="{t['ink']}" stroke-width="2.2" stroke-linecap="square"/>
      <path d="M 27.5 14 L 27.5 33 M 36.5 15 L 28.5 23.5 L 37 33" fill="none" stroke="{t['ink2']}" stroke-width="2.0" stroke-linecap="square"/>
      <line x1="8" y1="35" x2="40" y2="12" stroke="{t['amber']}" stroke-width="1.5">
        <animate attributeName="opacity" values="0.6;1;0.6" dur="4s" repeatCount="indefinite"/>
      </line>
      <circle cx="24" cy="23.5" r="2.2" fill="{t['amber']}"/>
    </g>

    <!-- Eyebrow status line -->
    <circle cx="118" cy="60" r="3.2" fill="{t['teal']}">
      <animate attributeName="opacity" values="0.4;1;0.4" dur="2.8s" repeatCount="indefinite"/>
    </circle>
    <text x="129" y="64" font-family='{FONT_MONO}' font-size="11.2" font-weight="700" letter-spacing="2" fill="{t['teal']}">@ABSHOLI7LY  ·  LIBYA</text>
    <text x="118" y="84" font-family='{FONT_MONO}' font-size="10.4" letter-spacing="1.4" fill="{t['muted']}">INDEPENDENT SECURITY RESEARCH</text>

    <!-- Main Identity Wordmark -->
    <text x="46" y="152" font-family='{FONT_SANS}' font-size="52" font-weight="700" letter-spacing="2" fill="{t['ink']}">Abdualhadi Khalifa</text>

    <!-- Animated accent datum line -->
    <line x1="46" y1="170" x2="670" y2="170" stroke="{t['rule']}" stroke-width="1.2"/>
    <rect x="46" y="168.8" width="140" height="2.6" fill="url(#{uid}-beam)">
      <animate attributeName="x" values="46;530;46" dur="7.5s" repeatCount="indefinite"/>
    </rect>

    <!-- Subtitle -->
    <text x="46" y="199" font-family='{FONT_SANS}' font-size="16" font-weight="500" fill="{t['ink2']}">Cybersecurity Researcher  ·  Vulnerability &amp; Exploit Analysis  ·  Python Security Tooling</text>
    <text x="46" y="224" font-family='{FONT_MONO}' font-size="12" font-style="italic" fill="{t['muted']}">“My account is not always useful to you.”</text>

    <!-- Right-side compact animated optical reticle -->
    <circle cx="{cx}" cy="{cy}" r="96" fill="{t['card']}" fill-opacity="0.7" stroke="{t['border']}" stroke-width="1"/>
    <path d="{" ".join(minor)}" stroke="{t['decor']}" stroke-width="0.8"/>
    <path d="{" ".join(major)}" stroke="{t['muted']}" stroke-width="1.2"/>

    <g>
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="64s" repeatCount="indefinite"/>
      <path d="{arc_path(cx, cy, 80, 14, 92)}" fill="none" stroke="{t['amber']}" stroke-width="2.2"/>
      <path d="{arc_path(cx, cy, 80, 140, 215)}" fill="none" stroke="{t['muted']}" stroke-width="1.3" opacity="0.6"/>
      <path d="{arc_path(cx, cy, 80, 240, 326)}" fill="none" stroke="{t['teal']}" stroke-width="2"/>
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="40s" repeatCount="indefinite"/>
      <circle cx="{cx}" cy="{cy}" r="67" fill="none" stroke="{t['border']}" stroke-width="1" stroke-dasharray="6 4"/>
      <path d="{arc_path(cx, cy, 67, 212, 274)}" fill="none" stroke="{t['rust']}" stroke-width="2"/>
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="12s" repeatCount="indefinite"/>
      <path d="{sector_path(cx, cy, 78, -42, 0)}" fill="url(#{uid}-sweep)"/>
      <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-78}" stroke="{t['teal']}" stroke-width="1.2" opacity="0.75"/>
    </g>

    <circle cx="{cx}" cy="{cy}" r="56" fill="{t['bg0']}" stroke="{t['border']}" stroke-width="1"/>
    <path d="{wave_d}" fill="none" stroke="{t['teal']}" stroke-width="1.6"/>
    <path d="{fault_d}" fill="none" stroke="{t['amber']}" stroke-width="1.7"/>
    <circle r="2.5" fill="{t['teal']}"><animateMotion dur="4.2s" repeatCount="indefinite" path="{wave_d}"/></circle>
    <circle cx="{fx}" cy="{fy}" r="3.5" fill="none" stroke="{t['rust']}" stroke-width="1.2">
      <animate attributeName="r" values="3.5;24;28" dur="3.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.85;0.15;0" dur="3.4s" repeatCount="indefinite"/>
    </circle>
    <polygon points="{fx},{fy-4.5} {fx+4.5},{fy} {fx},{fy+4.5} {fx-4.5},{fy}" fill="{t['card']}" stroke="{t['rust']}" stroke-width="1.5"/>
    <text x="{cx}" y="{cy+33}" text-anchor="middle" font-family='{FONT_MONO}' font-size="7.4" letter-spacing="1" fill="{t['muted']}">FAULT TRACE</text>
  </g>
</svg>
'''


def build_workflow(mode: str) -> str:
    t = THEMES[mode]
    w, h = 1200, 108
    uid = f"wf-{mode}"
    stages = [
        ("01", "SURFACE", "Entrypoints & scope", t["teal"], t["teal_soft"]),
        ("02", "ISOLATE", "Source & patch diff", t["ink2"], t["bg1"]),
        ("03", "DISSECT", "Broken invariant", t["rust"], t["amber_soft"]),
        ("04", "VERIFY", "Isolated lab PoC", t["amber"], t["amber_soft"]),
        ("05", "ENGINEER", "Scanner & mitigation", t["teal"], t["teal_soft"]),
    ]
    xs = [120, 360, 600, 840, 1080]
    y = 40
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t desc">',
        f'  <title id="t">Research Pipeline — Surface to Engineer</title>',
        f'  <desc id="desc">Five-stage vulnerability research workflow: Surface, Isolate, Dissect, Verify, Engineer.</desc>',
        f'  <defs>',
        f'    <linearGradient id="{uid}-bus" x1="0" y1="0" x2="1" y2="0">',
        f'      <stop offset="0%" stop-color="{t["teal"]}"/>',
        f'      <stop offset="50%" stop-color="{t["amber"]}"/>',
        f'      <stop offset="100%" stop-color="{t["teal"]}"/>',
        f'    </linearGradient>',
        f'  </defs>',
        f'  <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="10" fill="{t["bg0"]}" stroke="{t["border"]}" stroke-width="1"/>',
        f'  <line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="{t["rule"]}" stroke-width="2.5"/>',
        f'  <line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="url(#{uid}-bus)" stroke-width="1.4" stroke-dasharray="6 6" opacity="0.7"/>',
        f'  <circle cx="{xs[0]}" cy="{y}" r="4.5" fill="{t["amber"]}">',
        f'    <animateMotion dur="7s" repeatCount="indefinite" path="M 0 0 L {xs[-1]-xs[0]} 0"/>',
        f'  </circle>',
    ]
    for i, (num, title, sub, col, fill) in enumerate(stages):
        x = xs[i]
        delay = f"{i*1.4:.1f}s"
        parts.extend(
            [
                f'  <circle cx="{x}" cy="{y}" r="18" fill="{t["card"]}" stroke="{col}" stroke-width="1.8"/>',
                f'  <circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{col}" stroke-width="1.2" opacity="0">',
                f'    <animate attributeName="r" values="18;28" dur="7s" begin="{delay}" repeatCount="indefinite"/>',
                f'    <animate attributeName="opacity" values="0;0.7;0;0" keyTimes="0;0.05;0.2;1" dur="7s" begin="{delay}" repeatCount="indefinite"/>',
                f'  </circle>',
                f'  <text x="{x}" y="{y+4.2}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="11.2" font-weight="700" fill="{col}">{num}</text>',
                f'  <text x="{x}" y="77" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="12" font-weight="700" letter-spacing="1.6" fill="{t["ink"]}">{title}</text>',
                f'  <text x="{x}" y="94" text-anchor="middle" font-family=\'{FONT_SANS}\' font-size="11.6" fill="{t["muted"]}">{esc(sub)}</text>',
            ]
        )
        if i < len(stages) - 1:
            mx = (xs[i] + xs[i + 1]) / 2
            parts.append(
                f'  <path d="M {mx-4} {y-4.5} L {mx+4} {y} L {mx-4} {y+4.5}" fill="none" stroke="{t["muted"]}" stroke-width="1.4"/>'
            )
    parts.append("</svg>\n")
    return "\n".join(parts)


def build_signal(mode: str) -> str:
    t = THEMES[mode]
    w, h = 1200, 12
    uid = f"sg-{mode}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="presentation">
  <defs>
    <linearGradient id="{uid}-g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['teal']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['teal']}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{t['amber']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="6" x2="{w}" y2="6" stroke="{t['rule']}" stroke-width="1"/>
  <rect x="-180" y="5" width="220" height="2" rx="1" fill="url(#{uid}-g)">
    <animate attributeName="x" values="-220;1200" dur="6.5s" repeatCount="indefinite"/>
  </rect>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {}
    for mode in ("light", "dark"):
        outputs[ASSETS / f"hero-{mode}.svg"] = build_hero(mode)
        outputs[ASSETS / f"workflow-{mode}.svg"] = build_workflow(mode)
        outputs[ASSETS / f"signal-{mode}.svg"] = build_signal(mode)

    total = 0
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        sz = len(content.encode("utf-8"))
        total += sz
        print(f"wrote {path.relative_to(ROOT)} ({sz:,} B)")
    print(f"Total: {len(outputs)} SVGs, {total:,} bytes")


if __name__ == "__main__":
    main()
