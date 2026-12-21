#!/usr/bin/env python3
"""
Generate warm archival-edition unified SVG boards for the absholi7ly GitHub
Profile ("FAULT//LINE — LIGHT EDITION").

Design philosophy:
  - Restful warm alabaster/stone drafting paper (zero harsh black, zero glare)
  - Burnished copper (#A65224), deep botanical sage-teal (#1A6E63), and muted
    oxide crimson (#A53835) accents
  - Seamless, hairline-joined multi-band boards so elements sit flush together
    with minimal whitespace
  - Pure SVG + SMIL animations only (no <script>, no <foreignObject>, no
    external URLs or webfonts)

Pure Python standard library — zero external dependencies.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Dict, List, Tuple
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
LINKS_DIR = ASSETS / "links"
DATA_DIR = ROOT / "data"

# ---------------------------------------------------------------------------
# Warm Archival Laboratory Palette (High Comfort, WCAG AA/AAA Verified)
# ---------------------------------------------------------------------------
BG_CANVAS = "#EFECE4"        # Warm oat-linen drafting canvas
BG_CARD = "#F7F4EE"          # Soft cream lifted surface
BG_INSET = "#E7E2D7"         # Subtle sandstone blueprint recess
BG_HEADER = "#EAE5DA"        # Quiet warm header band tint

BORDER_OUTER = "#C9C0B0"     # Warm travertine frame border
BORDER_INNER = "#D7D0C2"     # Etched hairline panel divider
RULE = "#DAD3C5"             # Delicate drafting rule
RULE_SOFT = "#E3DDD0"        # Subtle blueprint grid lines

INK_PRIMARY = "#1E2630"      # Deep soft slate-ink (~12.8:1 on BG_CARD)
INK_SECONDARY = "#43505E"    # Calm pewter slate (~7.2:1 on BG_CARD)
INK_MUTED = "#5D6B78"        # Secondary readable copy (~4.9:1 on BG_CARD)
INK_DECOR = "#B8B0A0"        # Decorative ticks / hairlines only

COPPER = "#A65224"           # Primary precision accent (~5.1:1 on BG_CARD)
COPPER_WASH = "#F1E3D4"      # Soft copper tint fill
COPPER_SOFT = "#C97D4F"      # Gentle secondary stroke

TEAL = "#1A6E63"             # Defensive / verified / active (~5.6:1 on BG_CARD)
TEAL_WASH = "#DAEAE5"        # Soft sage-teal tint fill

RUST = "#A53835"             # Fault / risk boundary (~5.5:1 on BG_CARD)
RUST_WASH = "#F2DDD9"        # Soft oxide wash fill

SLATE_WASH = "#E5E7E6"       # Neutral chip wash

FONT_SANS = '"Segoe UI", "Helvetica Neue", -apple-system, BlinkMacSystemFont, "DejaVu Sans", Arial, sans-serif'
FONT_MONO = '"SFMono-Regular", ui-monospace, Menlo, Consolas, "DejaVu Sans Mono", monospace'


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def esc(text: str) -> str:
    return escape(text, {'"': "&quot;"})


def svg_wrap(
    width: int,
    height: int,
    title: str,
    desc: str,
    defs: str,
    body: str,
) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="t desc">
  <title id="t">{esc(title)}</title>
  <desc id="desc">{esc(desc)}</desc>
  <defs>
{defs}
  </defs>
{body}
</svg>
'''


def base_defs(uid: str, w: int, h: int) -> str:
    return f'''    <linearGradient id="{uid}-paper" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F5F2EB"/>
      <stop offset="55%" stop-color="{BG_CANVAS}"/>
      <stop offset="100%" stop-color="#EAE5DA"/>
    </linearGradient>
    <radialGradient id="{uid}-copper-halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{COPPER}" stop-opacity="0.11"/>
      <stop offset="65%" stop-color="{COPPER}" stop-opacity="0.03"/>
      <stop offset="100%" stop-color="{COPPER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{uid}-teal-halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{TEAL}" stop-opacity="0.10"/>
      <stop offset="65%" stop-color="{TEAL}" stop-opacity="0.02"/>
      <stop offset="100%" stop-color="{TEAL}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-copper-beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{COPPER}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{COPPER}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{COPPER}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="{uid}-grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{RULE_SOFT}" stroke-width="0.65"/>
      <path d="M 30 0 L 34 0 M 0 30 L 0 34" fill="none" stroke="{BORDER_INNER}" stroke-width="0.7" opacity="0.65"/>
    </pattern>
    <clipPath id="{uid}-clip">
      <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="10"/>
    </clipPath>'''


def sheet_frame(
    uid: str,
    w: int,
    h: int,
    grid_opacity: float = 0.52,
    corners: bool = True,
) -> str:
    parts = [
        f'  <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="10" fill="url(#{uid}-paper)" stroke="{BORDER_OUTER}" stroke-width="1.2"/>',
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-grid)" opacity="{grid_opacity:.2f}"/>',
    ]
    if corners:
        b, m = 12, 10
        for d in [
            f"M {m} {m+b} L {m} {m} L {m+b} {m}",
            f"M {w-m-b} {m} L {w-m} {m} L {w-m} {m+b}",
            f"M {m} {h-m-b} L {m} {h-m} L {m+b} {h-m}",
            f"M {w-m-b} {h-m} L {w-m} {h-m} L {w-m} {h-m-b}",
        ]:
            parts.append(
                f'    <path d="{d}" fill="none" stroke="{COPPER}" stroke-width="1.3" opacity="0.72"/>'
            )
    parts.append("  </g>")
    return "\n".join(parts)


def ak_crest(x: float, y: float, scale: float = 1.0) -> str:
    return f'''  <g transform="translate({x:.1f},{y:.1f}) scale({scale:.3f})">
    <polygon points="24,1 46,13 46,35 24,47 2,35 2,13" fill="{BG_CARD}" stroke="{BORDER_OUTER}" stroke-width="1.5"/>
    <polygon points="24,5 42,15 42,33 24,43 6,33 6,15" fill="none" stroke="{BORDER_INNER}" stroke-width="0.9"/>
    <path d="M 11 33 L 19 14 L 24 27 M 14.5 26 L 21.5 26" fill="none" stroke="{INK_PRIMARY}" stroke-width="2.2" stroke-linecap="square"/>
    <path d="M 27.5 14 L 27.5 33 M 36.5 15 L 28.5 23.5 L 37 33" fill="none" stroke="{INK_SECONDARY}" stroke-width="2.0" stroke-linecap="square"/>
    <line x1="7" y1="36" x2="41" y2="11" stroke="{COPPER}" stroke-width="1.5" opacity="0.9">
      <animate attributeName="opacity" values="0.6;1;0.6" dur="4.2s" repeatCount="indefinite"/>
    </line>
    <circle cx="24" cy="23.5" r="2.2" fill="{COPPER}"/>
  </g>'''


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


def pill(x: float, y: float, w: float, h: float, text: str, ink: str, fill: str) -> str:
    return (
        f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" '
        f'fill="{fill}" stroke="{ink}" stroke-opacity="0.38" stroke-width="0.9"/>\n'
        f'    <text x="{x + w/2:.1f}" y="{y + h/2 + 3.4:.1f}" text-anchor="middle" '
        f'font-family=\'{FONT_MONO}\' font-size="9.2" font-weight="600" letter-spacing="1.0" fill="{ink}">{esc(text)}</text>'
    )


def band_header(x: float, y: float, w: float, code: str, title: str, right: str, accent: str) -> str:
    return (
        f'    <rect x="{x}" y="{y}" width="{w}" height="34" fill="{BG_HEADER}" opacity="0.9"/>\n'
        f'    <line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="{RULE}" stroke-width="1"/>\n'
        f'    <line x1="{x}" y1="{y+34}" x2="{x+w}" y2="{y+34}" stroke="{RULE}" stroke-width="1"/>\n'
        f'    <line x1="{x}" y1="{y+34}" x2="{x+180}" y2="{y+34}" stroke="{accent}" stroke-width="2"/>\n'
        f'    <polygon points="{x+24},{y+17} {x+29},{y+12} {x+34},{y+17} {x+29},{y+22}" fill="none" stroke="{accent}" stroke-width="1.3"/>\n'
        f'    <circle cx="{x+29}" cy="{y+17}" r="1.6" fill="{accent}"/>\n'
        f'    <text x="{x+44}" y="{y+21}" font-family=\'{FONT_MONO}\' font-size="10.4" font-weight="700" letter-spacing="1.8" fill="{accent}">{esc(code)}</text>\n'
        f'    <line x1="{x+76}" y1="{y+10}" x2="{x+76}" y2="{y+24}" stroke="{BORDER_OUTER}" stroke-width="0.9"/>\n'
        f'    <text x="{x+88}" y="{y+21.5}" font-family=\'{FONT_SANS}\' font-size="13.5" font-weight="700" letter-spacing="1.8" fill="{INK_PRIMARY}">{esc(title)}</text>\n'
        f'    <text x="{x+w-24}" y="{y+21}" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1.2" fill="{INK_MUTED}">{esc(right)}</text>'
    )


# ---------------------------------------------------------------------------
# BOARD 01: Unified Identity + Evolution Timeline + 5-Stage Signal Bus
# (1200 x 640 — seamless integrated sheet, zero wasted gaps)
# ---------------------------------------------------------------------------
def build_board_01() -> str:
    w, h = 1200, 640
    uid = "b01"
    cx, cy = 948, 198

    defs = base_defs(uid, w, h) + f'''
    <linearGradient id="{uid}-sweep" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{COPPER}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{COPPER}" stop-opacity="0.01"/>
    </linearGradient>
    <clipPath id="{uid}-core-clip">
      <circle cx="{cx}" cy="{cy}" r="76"/>
    </clipPath>'''

    minor, major = [], []
    for deg in range(0, 360, 6):
        rin = 120 if deg % 30 == 0 else 125
        rout = 131
        x1, y1 = polar(cx, cy, rin, deg)
        x2, y2 = polar(cx, cy, rout, deg)
        (major if deg % 30 == 0 else minor).append(f"M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}")

    cardinals = [(0, "000°"), (90, "090°"), (180, "180°"), (270, "270°")]
    card_svg = [
        f'    <text x="{polar(cx, cy, 143, d)[0]:.1f}" y="{polar(cx, cy, 143, d)[1]+3:.1f}" '
        f'text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" fill="{INK_MUTED}">{t}</text>'
        for d, t in cardinals
    ]

    fx, fy = cx + 15, cy - 10

    # Evolution timeline entries (Band 2: y = 358..452)
    milestones = [
        (
            "2024",
            "WEB & ACCESS TOOLING",
            "403Ruaad · MetaInjector · XSS Corpus",
            "GHES · LiteSpeed · Confluence · FreeRDP",
            TEAL,
        ),
        (
            "2025",
            "PROTOCOLS & STATIC ANALYSIS",
            "Tomcat 24813 & 31650 · Ivanti · mod_ssl",
            "Node.js Win · WinRAR · ZeroHuntAI",
            COPPER,
        ),
        (
            "2026",
            "ENGINE INTERNALS & DEFENSE",
            "PHP2Shell Monograph + Defensive Scanner",
            "Elementor Pro · Pods · jsPDF · FortiCloud",
            RUST,
        ),
    ]

    # 5-stage pipeline (Band 3: y = 452..640)
    stages = [
        ("01", "SURFACE", "Target & SAPI mapping", TEAL),
        ("02", "ISOLATE", "Source & patch diffing", INK_SECONDARY),
        ("03", "DISSECT", "Broken invariant trace", RUST),
        ("04", "VERIFY", "Controlled lab PoC", COPPER),
        ("05", "ENGINEER", "Defensive scanner & fix", TEAL),
    ]
    xs = [132, 366, 600, 834, 1068]
    bus_y = 534

    parts = [
        sheet_frame(uid, w, h, grid_opacity=0.58, corners=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <ellipse cx="{cx}" cy="{cy}" rx="250" ry="185" fill="url(#{uid}-copper-halo)"/>',
        f'    <ellipse cx="220" cy="140" rx="280" ry="160" fill="url(#{uid}-teal-halo)"/>',
        # Top status rail
        f'    <rect x="0" y="0" width="{w}" height="32" fill="{BG_HEADER}" opacity="0.92"/>',
        f'    <line x1="0" y1="32" x2="{w}" y2="32" stroke="{RULE}" stroke-width="1"/>',
        f'    <text x="28" y="20" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="600" letter-spacing="1.8" fill="{INK_SECONDARY}">FAULT//LINE  ·  INDEPENDENT RESEARCH LAB  ·  LIGHT ARCHIVAL EDITION</text>',
        f'    <circle cx="884" cy="16.5" r="3" fill="{TEAL}"><animate attributeName="opacity" values="0.45;1;0.45" dur="2.8s" repeatCount="indefinite"/></circle>',
        f'    <text x="894" y="20" font-family=\'{FONT_MONO}\' font-size="9.4" letter-spacing="1.4" fill="{TEAL}">SIGNAL NOMINAL</text>',
        f'    <text x="1172" y="20" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9.4" letter-spacing="1.5" fill="{INK_MUTED}">LIBYA · 2026.12</text>',
        # Vertical hairline dividing identity & optical reticle
        f'    <line x1="722" y1="48" x2="722" y2="342" stroke="{RULE}" stroke-width="1" stroke-dasharray="3 4"/>',
        # Left Identity Block
        ak_crest(32, 54, 1.0),
        f'    <text x="92" y="73" font-family=\'{FONT_MONO}\' font-size="10.4" font-weight="700" letter-spacing="2" fill="{COPPER}">SPECIMEN 01  //  @ABSHOLI7LY</text>',
        f'    <text x="92" y="91" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1.3" fill="{INK_MUTED}">INDEPENDENT SECURITY RESEARCHER</text>',
        f'    <text x="32" y="160" font-family=\'{FONT_SANS}\' font-size="54" font-weight="700" letter-spacing="2.8" fill="{INK_PRIMARY}">ABDUALHADI</text>',
        f'    <text x="34" y="210" font-family=\'{FONT_SANS}\' font-size="50" font-weight="300" letter-spacing="10" fill="{INK_SECONDARY}">KHALIFA</text>',
        # Animated copper sweep datum
        f'    <line x1="32" y1="229" x2="682" y2="229" stroke="{RULE}" stroke-width="1.2"/>',
        f'    <rect x="32" y="227.6" width="130" height="2.8" fill="url(#{uid}-copper-beam)">',
        f'      <animate attributeName="x" values="32;552;32" dur="8.5s" repeatCount="indefinite"/>',
        f'    </rect>',
        f'    <polygon points="468,229 474,223 480,229 474,235" fill="{BG_CARD}" stroke="{COPPER}" stroke-width="1.3"/>',
        f'    <text x="32" y="258" font-family=\'{FONT_MONO}\' font-size="11.2" font-weight="700" letter-spacing="1.5" fill="{COPPER}">CYBERSECURITY RESEARCHER  ·  EXPLOIT ANALYSIS  ·  PYTHON TOOLING</text>',
        f'    <text x="32" y="284" font-family=\'{FONT_SANS}\' font-size="14.2" fill="{INK_SECONDARY}">Tracing invariant failures across engine internals, HTTP/TLS parsers, and web</text>',
        f'    <text x="32" y="303" font-family=\'{FONT_SANS}\' font-size="14.2" fill="{INK_SECONDARY}">applications — turning root causes into reproducible PoCs and defensive tools.</text>',
        # Authentic bio epigraph
        f'    <line x1="32" y1="319" x2="32" y2="338" stroke="{TEAL}" stroke-width="2.2"/>',
        f'    <text x="44" y="332" font-family=\'{FONT_MONO}\' font-size="11" font-style="italic" fill="{INK_MUTED}">“My account is not always useful to you.”</text>',
        pill(474, 316, 208, 24, "OPEN FOR AUTHORIZED WORK", TEAL, TEAL_WASH),
        # Right Signature Optical Reticle (Light Archival Brass/Copper Edition)
        f'    <path d="M 756 64 L 756 50 L 770 50 M 1126 50 L 1140 50 L 1140 64 M 756 328 L 756 342 L 770 342 M 1126 342 L 1140 342 L 1140 328" fill="none" stroke="{INK_DECOR}" stroke-width="1.2"/>',
        f'    <line x1="{cx-136}" y1="{cy}" x2="{cx+136}" y2="{cy}" stroke="{BORDER_INNER}" stroke-width="0.8"/>',
        f'    <line x1="{cx}" y1="{cy-135}" x2="{cx}" y2="{cy+135}" stroke="{BORDER_INNER}" stroke-width="0.8"/>',
        f'    <circle cx="{cx}" cy="{cy}" r="131" fill="{BG_CARD}" fill-opacity="0.55" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <path d="{" ".join(minor)}" stroke="{INK_DECOR}" stroke-width="0.7"/>',
        f'    <path d="{" ".join(major)}" stroke="{INK_MUTED}" stroke-width="1.1"/>',
        *card_svg,
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="84s" repeatCount="indefinite"/>',
        f'      <path d="{arc_path(cx, cy, 114, 10, 82)}" fill="none" stroke="{COPPER}" stroke-width="2" opacity="0.85"/>',
        f'      <path d="{arc_path(cx, cy, 114, 130, 196)}" fill="none" stroke="{INK_MUTED}" stroke-width="1.2" opacity="0.55"/>',
        f'      <path d="{arc_path(cx, cy, 114, 228, 322)}" fill="none" stroke="{TEAL}" stroke-width="1.8" opacity="0.8"/>',
        f'      <circle cx="{polar(cx, cy, 114, 10)[0]:.1f}" cy="{polar(cx, cy, 114, 10)[1]:.1f}" r="2.6" fill="{COPPER}"/>',
        f'      <circle cx="{polar(cx, cy, 114, 322)[0]:.1f}" cy="{polar(cx, cy, 114, 322)[1]:.1f}" r="2.4" fill="{TEAL}"/>',
        f'    </g>',
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="50s" repeatCount="indefinite"/>',
        f'      <circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{BORDER_OUTER}" stroke-width="0.9" stroke-dasharray="8 5 2 5"/>',
        f'      <path d="{arc_path(cx, cy, 96, 40, 118)}" fill="none" stroke="{INK_SECONDARY}" stroke-width="1.4" opacity="0.6"/>',
        f'      <path d="{arc_path(cx, cy, 96, 212, 272)}" fill="none" stroke="{RUST}" stroke-width="1.8" opacity="0.82"/>',
        f'    </g>',
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="14s" repeatCount="indefinite"/>',
        f'      <path d="{sector_path(cx, cy, 111, -38, 0)}" fill="url(#{uid}-sweep)" opacity="0.9"/>',
        f'      <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-111}" stroke="{COPPER}" stroke-width="1.2" opacity="0.75"/>',
        f'    </g>',
        f'    <circle cx="{cx}" cy="{cy}" r="76" fill="{BG_CARD}" stroke="{BORDER_OUTER}" stroke-width="1.3"/>',
        f'    <g clip-path="url(#{uid}-core-clip)">',
        f'      <path d="M {cx-76} {cy-36} H {cx+76} M {cx-76} {cy-18} H {cx+76} M {cx-76} {cy+18} H {cx+76} M {cx-76} {cy+36} H {cx+76}" stroke="{RULE_SOFT}" stroke-width="0.8"/>',
        f'      <path d="M {cx-36} {cy-76} V {cy+76} M {cx+36} {cy-76} V {cy+76}" stroke="{RULE_SOFT}" stroke-width="0.8"/>',
        f'      <path d="M {cx-78} {cy+14} L {cx-46} {cy+14} L {cx-34} {cy+3} L {cx-16} {cy+3} L {cx-4} {cy+14} L {cx+78} {cy+14}" fill="none" stroke="{TEAL}" stroke-width="1.7"/>',
        f'      <path d="M {cx-78} {cy-10} L {cx-30} {cy-10} L {cx-18} {cy-24} L {cx-4} {cy-10} L {fx} {fy} L {cx+26} {cy-36} L {cx+42} {cy-36} L {cx+54} {cy-10} L {cx+78} {cy-10}" fill="none" stroke="{COPPER}" stroke-width="1.8"/>',
        f'      <path d="M {fx} {fy} L {cx+26} {cy-36} L {cx+42} {cy-36} L {cx+54} {cy-10}" fill="none" stroke="{RUST}" stroke-width="2.2"><animate attributeName="opacity" values="0.48;1;0.48" dur="2.5s" repeatCount="indefinite"/></path>',
        f'      <circle r="2.5" fill="{TEAL}"><animateMotion dur="5s" repeatCount="indefinite" path="M {cx-78} {cy+14} L {cx-46} {cy+14} L {cx-34} {cy+3} L {cx-16} {cy+3} L {cx-4} {cy+14} L {cx+78} {cy+14}"/></circle>',
        f'      <circle cx="{fx}" cy="{fy}" r="4" fill="none" stroke="{RUST}" stroke-width="1.2"><animate attributeName="r" values="4;28;34" dur="3.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.85;0.15;0" dur="3.6s" repeatCount="indefinite"/></circle>',
        f'      <polygon points="{fx},{fy-5.5} {fx+5.5},{fy} {fx},{fy+5.5} {fx-5.5},{fy}" fill="{BG_CARD}" stroke="{RUST}" stroke-width="1.7"/>',
        f'      <circle cx="{fx}" cy="{fy}" r="2" fill="{COPPER}"/>',
        f'      <text x="{cx}" y="{cy+40}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="7.6" letter-spacing="1" fill="{TEAL}">RINIT · PARSE · EXIT</text>',
        f'      <text x="{cx-22}" y="{cy-42}" font-family=\'{FONT_MONO}\' font-size="8" font-weight="700" letter-spacing="1" fill="{RUST}">Δ FAULT</text>',
        f'    </g>',
        f'    <text x="764" y="72" font-family=\'{FONT_MONO}\' font-size="8.6" letter-spacing="1.1" fill="{INK_MUTED}">SYS // TRACE</text>',
        f'    <text x="764" y="84" font-family=\'{FONT_MONO}\' font-size="8.8" font-weight="700" fill="{COPPER}">INVARIANT</text>',
        f'    <text x="1132" y="72" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="8.6" letter-spacing="1.1" fill="{INK_MUTED}">LAYER 03</text>',
        f'    <text x="1132" y="84" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="8.8" font-weight="700" fill="{TEAL}">AUDITING</text>',
        f'    <text x="764" y="324" font-family=\'{FONT_MONO}\' font-size="8.4" fill="{INK_MUTED}">FIG 0.1</text>',
        f'    <text x="764" y="335" font-family=\'{FONT_MONO}\' font-size="8.4" fill="{INK_SECONDARY}">RETICLE</text>',
        f'    <text x="1132" y="324" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="8.4" fill="{INK_MUTED}">SWEEP</text>',
        f'    <text x="1132" y="335" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="8.4" fill="{INK_SECONDARY}">14S ARC</text>',
        # BAND 2 — Flush Research Evolution Timeline (2024 → 2025 → 2026)
        band_header(0, 356, w, "T-01", "RESEARCH EVOLUTION", "2024 → 2026 TRAJECTORY", COPPER),
        f'    <rect x="0" y="390" width="{w}" height="68" fill="{BG_CARD}"/>',
    ]

    col_w = w // 3
    for i, (yr, title, l1, l2, col) in enumerate(milestones):
        tx = i * col_w
        if i > 0:
            parts.append(f'    <line x1="{tx}" y1="398" x2="{tx}" y2="450" stroke="{RULE}" stroke-width="1"/>')
        parts.extend(
            [
                f'    <rect x="{tx+24}" y="408" width="52" height="30" rx="5" fill="{TEAL_WASH if col==TEAL else (COPPER_WASH if col==COPPER else RUST_WASH)}" stroke="{col}" stroke-opacity="0.45" stroke-width="1"/>',
                f'    <text x="{tx+50}" y="427" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="13" font-weight="700" fill="{col}">{yr}</text>',
                f'    <text x="{tx+90}" y="416" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.2" fill="{INK_PRIMARY}">{esc(title)}</text>',
                f'    <text x="{tx+90}" y="432" font-family=\'{FONT_SANS}\' font-size="11.2" fill="{INK_SECONDARY}">{esc(l1)}</text>',
                f'    <text x="{tx+90}" y="446" font-family=\'{FONT_SANS}\' font-size="10.4" fill="{INK_MUTED}">{esc(l2)}</text>',
            ]
        )

    # BAND 3 — Flush 5-Stage Signal Bus Pipeline
    parts.append(
        band_header(0, 458, w, "01", "FAULT//LINE PROTOCOL", "5-STAGE INVESTIGATION BUS", TEAL)
    )
    parts.extend(
        [
            f'    <line x1="{xs[0]}" y1="{bus_y}" x2="{xs[-1]}" y2="{bus_y}" stroke="{BORDER_OUTER}" stroke-width="2"/>',
            f'    <line x1="{xs[0]}" y1="{bus_y}" x2="{xs[-1]}" y2="{bus_y}" stroke="{COPPER}" stroke-width="1" stroke-dasharray="5 7" opacity="0.55"/>',
            f'    <rect x="{xs[0]-16}" y="{bus_y-2}" width="32" height="4" rx="2" fill="url(#{uid}-copper-beam)">',
            f'      <animateMotion dur="7.5s" repeatCount="indefinite" path="M 0 0 L {xs[-1]-xs[0]} 0"/>',
            f'    </rect>',
            f'    <circle cx="{xs[0]}" cy="{bus_y}" r="4.2" fill="{COPPER}">',
            f'      <animateMotion dur="7.5s" repeatCount="indefinite" path="M 0 0 L {xs[-1]-xs[0]} 0"/>',
            f'    </circle>',
        ]
    )
    for i, (num, title, sub, col) in enumerate(stages):
        x = xs[i]
        delay = f"{i*1.5:.1f}s"
        fill_w = TEAL_WASH if col == TEAL else (RUST_WASH if col == RUST else (COPPER_WASH if col == COPPER else SLATE_WASH))
        parts.extend(
            [
                f'    <line x1="{x}" y1="{bus_y+18}" x2="{x}" y2="564" stroke="{BORDER_OUTER}" stroke-width="1.1"/>',
                f'    <circle cx="{x}" cy="{bus_y}" r="18" fill="{BG_CARD}" stroke="{col}" stroke-width="1.5"/>',
                f'    <circle cx="{x}" cy="{bus_y}" r="18" fill="none" stroke="{col}" stroke-width="1.2" opacity="0">',
                f'      <animate attributeName="r" values="18;28" dur="7.5s" begin="{delay}" repeatCount="indefinite"/>',
                f'      <animate attributeName="opacity" values="0;0.75;0;0" keyTimes="0;0.05;0.2;1" dur="7.5s" begin="{delay}" repeatCount="indefinite"/>',
                f'    </circle>',
                f'    <text x="{x}" y="{bus_y+4}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="11.2" font-weight="700" fill="{col}">{num}</text>',
                f'    <rect x="{x-98}" y="564" width="196" height="58" rx="6" fill="{BG_CARD}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
                f'    <line x1="{x-82}" y1="564" x2="{x+82}" y2="564" stroke="{col}" stroke-width="2"/>',
                f'    <text x="{x}" y="587" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="11.8" font-weight="700" letter-spacing="1.6" fill="{INK_PRIMARY}">{title}</text>',
                f'    <text x="{x}" y="606" text-anchor="middle" font-family=\'{FONT_SANS}\' font-size="11.2" fill="{INK_MUTED}">{esc(sub)}</text>',
            ]
        )
        if i < len(stages) - 1:
            mx = (xs[i] + xs[i + 1]) / 2
            parts.append(
                f'    <path d="M {mx-4} {bus_y-4.5} L {mx+4} {bus_y} L {mx-4} {bus_y+4.5}" fill="none" stroke="{INK_MUTED}" stroke-width="1.3"/>'
            )
    parts.append("  </g>")
    return svg_wrap(
        w,
        h,
        "Abdualhadi Khalifa — FAULT//LINE Unified Observatory Board",
        "Warm archival edition hero plate combining identity, animated optical fault reticle, 2024–2026 research evolution timeline, and 5-stage investigation pipeline.",
        defs,
        "\n".join(parts),
    )


# ---------------------------------------------------------------------------
# COMPACT NAVIGATION KEYS (236 x 40) & CHANNEL CHIPS (166 x 34)
# ---------------------------------------------------------------------------
def build_nav_key(num: str, label: str, accent: str, uid: str) -> str:
    w, h = 236, 40
    defs = f'''    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F9F6F0"/>
      <stop offset="100%" stop-color="#EAE5DA"/>
    </linearGradient>'''
    body = f'''  <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="6" fill="url(#{uid}-bg)" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <rect x="0.8" y="9" width="3" height="22" rx="1.5" fill="{accent}"/>
  <text x="18" y="24.5" font-family='{FONT_MONO}' font-size="11" font-weight="700" letter-spacing="1.2" fill="{accent}">{esc(num)}</text>
  <line x1="45" y1="11" x2="45" y2="29" stroke="{BORDER_OUTER}" stroke-width="0.9"/>
  <text x="58" y="24.5" font-family='{FONT_MONO}' font-size="11.2" font-weight="700" letter-spacing="1.6" fill="{INK_PRIMARY}">{esc(label)}</text>
  <path d="M 212 16 L 218 20 L 212 24" fill="none" stroke="{INK_MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'''
    return svg_wrap(w, h, f"{num} {label}", f"Jump to {label}", defs, body)


def build_channel_chip(label: str, accent: str, uid: str) -> str:
    w, h = 166, 34
    defs = f'''    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F9F6F0"/>
      <stop offset="100%" stop-color="#EBE6DB"/>
    </linearGradient>'''
    fs = 9.3 if len(label) > 11 else 10.2
    ls = 0.7 if len(label) > 11 else 1.2
    body = f'''  <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="6" fill="url(#{uid}-bg)" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <circle cx="17" cy="17" r="2.8" fill="{accent}"/>
  <text x="29" y="20.6" font-family='{FONT_MONO}' font-size="{fs}" font-weight="700" letter-spacing="{ls}" fill="{INK_PRIMARY}">{esc(label)}</text>'''
    return svg_wrap(w, h, label, f"Open {label}", defs, body)


def build_subpage_header(code: str, title: str, right: str, accent: str, uid: str) -> str:
    w, h = 1200, 60
    defs = base_defs(uid, w, h)
    body = f'''  <rect x="0.8" y="2" width="{w-1.6}" height="{h-4}" rx="8" fill="url(#{uid}-paper)" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <rect x="0.8" y="14" width="3.5" height="{h-28}" rx="1.6" fill="{accent}"/>
  <line x1="22" y1="49" x2="1178" y2="49" stroke="{RULE}" stroke-width="0.9"/>
  <line x1="22" y1="49" x2="240" y2="49" stroke="{accent}" stroke-width="1.8"/>
  <polygon points="24,30 31,23 38,30 31,37" fill="none" stroke="{accent}" stroke-width="1.4"/>
  <circle cx="31" cy="30" r="2" fill="{accent}"/>
  <text x="48" y="34" font-family='{FONT_MONO}' font-size="11.5" font-weight="700" letter-spacing="2.2" fill="{accent}">{esc(code)}</text>
  <line x1="88" y1="19" x2="88" y2="40" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <text x="104" y="35.5" font-family=\'{FONT_SANS}\' font-size="19.5" font-weight="700" letter-spacing="2.6" fill="{INK_PRIMARY}">{esc(title)}</text>
  <text x="1174" y="34" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="1.4" fill="{INK_MUTED}">{esc(right)}</text>'''
    return svg_wrap(w, h, f"{code} {title}", right, defs, body)


# ---------------------------------------------------------------------------
# BOARD 02: Latest Repositories & Completed Works Ledger + Focus Matrix
# (1200 x 438 — reused by scripts/update_recent.py for daily auto-refresh!)
# ---------------------------------------------------------------------------
DEFAULT_RECENT: List[Dict[str, str]] = [
    {
        "title": "Deep-Technical-Report · PHP2Shell",
        "repo": "Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell",
        "tag": "MONOGRAPH",
        "lang": "REPORT",
        "date": "2026-10-22",
        "status": "PUBLISHED",
        "summary": "12-section Zend patch diff, SAPI matrix & Docker lab",
        "tone": "rust",
    },
    {
        "title": "Php2shell-Scanner",
        "repo": "Php2shell-Scanner",
        "tag": "DEFENSE TOOL",
        "lang": "PYTHON",
        "date": "2026-10-22",
        "status": "RELEASE v1.0",
        "summary": "Zero-exploit SOC/CERT exposure auditor & php.ini check",
        "tone": "teal",
    },
    {
        "title": "PoC-Pods-Unauthenticated-PrivEsc",
        "repo": "PoC-Pods-Unauthenticated-Privilege-Escalation",
        "tag": "CVE-2026-19598",
        "lang": "PYTHON",
        "date": "2026-08-25",
        "status": "VERIFIED POC",
        "summary": "Async aiohttp PoC for pods_error() check bypass",
        "tone": "copper",
    },
    {
        "title": "Elementor-Pro-Upload-to-RCE",
        "repo": "Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE",
        "tag": "CVE-2026-32475",
        "lang": "PYTHON",
        "date": "2026-08-21",
        "status": "VERIFIED POC",
        "summary": "Dual-loop UPLOAD_ERR_NO_FILE validation bypass PoC",
        "tone": "copper",
    },
    {
        "title": "jsPDF-Object-Injection",
        "repo": "jsPDF-Object-Injection",
        "tag": "CVE-2026-25755",
        "lang": "ADVISORY",
        "date": "2026-02-24",
        "status": "WRITE-UP",
        "summary": "Root-cause analysis of addJS() PDF object injection",
        "tone": "slate",
    },
    {
        "title": "FortiCloud-SSO-Auth-Bypass",
        "repo": "CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass",
        "tag": "CVE-2026-24858",
        "lang": "ADVISORY",
        "date": "2026-01-30",
        "status": "WRITE-UP",
        "summary": "SSO token bypass & FortiOS / FMG / FAZ build matrix",
        "tone": "slate",
    },
]


def _truncate(text: str, limit: int) -> str:
    clean = " ".join(text.split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 1].rstrip(" ,;:-") + "…"


def build_recent_ledger(items: List[Dict[str, str]] | None = None, updated_label: str = "SYNCED 2026-12-21") -> str:
    rows = (items or DEFAULT_RECENT)[:6]
    w, h = 1200, 444
    uid = "rec"
    defs = base_defs(uid, w, h)

    tone_map = {
        "teal": (TEAL, TEAL_WASH),
        "copper": (COPPER, COPPER_WASH),
        "rust": (RUST, RUST_WASH),
        "slate": (INK_SECONDARY, SLATE_WASH),
    }

    parts = [
        sheet_frame(uid, w, h, grid_opacity=0.38, corners=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        band_header(0, 0, w, "02", "LATEST REPOSITORIES & COMPLETED WORKS", f"AUTO-INDEXED FEED  ·  {updated_label}", COPPER),
        # Column header line
        f'    <rect x="0" y="34" width="{w}" height="26" fill="{BG_INSET}" opacity="0.65"/>',
        f'    <line x1="0" y1="60" x2="{w}" y2="60" stroke="{RULE}" stroke-width="1"/>',
        f'    <text x="32" y="51" font-family=\'{FONT_MONO}\' font-size="8.9" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">#</text>',
        f'    <text x="66" y="51" font-family=\'{FONT_MONO}\' font-size="8.9" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">REPOSITORY / ARTIFACT</text>',
        f'    <text x="394" y="51" font-family=\'{FONT_MONO}\' font-size="8.9" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">TECHNICAL SUMMARY</text>',
        f'    <text x="844" y="51" font-family=\'{FONT_MONO}\' font-size="8.9" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">CLASS</text>',
        f'    <text x="942" y="51" font-family=\'{FONT_MONO}\' font-size="8.9" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">UPDATED</text>',
        f'    <text x="1097" y="51" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.9" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">STATUS</text>',
    ]

    row_y = 60
    row_h = 50
    for idx, item in enumerate(rows):
        y = row_y + idx * row_h
        bg = BG_CARD if idx % 2 == 0 else "#F2EEE5"
        ink, wash = tone_map.get(item.get("tone", "slate"), (INK_SECONDARY, SLATE_WASH))
        title = _truncate(item.get("title", item.get("repo", "")), 34)
        tag = _truncate(item.get("tag", "RESEARCH"), 18)
        summary = _truncate(item.get("summary", ""), 66)
        lang = _truncate(item.get("lang", "DOCS").upper(), 10)
        date = item.get("date", "")
        status = _truncate(item.get("status", "PUBLISHED").upper(), 13)
        parts.extend(
            [
                f'    <rect x="0" y="{y}" width="{w}" height="{row_h}" fill="{bg}"/>',
                f'    <line x1="0" y1="{y+row_h}" x2="{w}" y2="{y+row_h}" stroke="{RULE_SOFT}" stroke-width="1"/>',
                f'    <line x1="0" y1="{y+11}" x2="0" y2="{y+row_h-11}" stroke="{ink}" stroke-width="3.5" opacity="0.82"/>',
                f'    <text x="32" y="{y+29}" font-family=\'{FONT_MONO}\' font-size="10.2" font-weight="700" fill="{ink}">0{idx+1}</text>',
                f'    <text x="66" y="{y+23}" font-family=\'{FONT_SANS}\' font-size="13.2" font-weight="700" fill="{INK_PRIMARY}">{esc(title)}</text>',
                f'    <text x="66" y="{y+39}" font-family=\'{FONT_MONO}\' font-size="8.9" letter-spacing="0.8" fill="{INK_MUTED}">{esc(tag)}</text>',
                f'    <text x="394" y="{y+29}" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">{esc(summary)}</text>',
                f'    <text x="844" y="{y+29}" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="600" fill="{INK_MUTED}">{esc(lang)}</text>',
                f'    <text x="942" y="{y+29}" font-family=\'{FONT_MONO}\' font-size="9.8" fill="{INK_SECONDARY}">{esc(date)}</text>',
                pill(1038, y + 14, 118, 22, status, ink, wash),
            ]
        )

    # Flush bottom band: Research Domains & Technical Focus Matrix
    fy = row_y + 6 * row_h  # 360
    parts.append(f'    <rect x="0" y="{fy}" width="{w}" height="84" fill="{BG_HEADER}"/>')
    parts.append(f'    <line x1="0" y1="{fy}" x2="{w}" y2="{fy}" stroke="{BORDER_OUTER}" stroke-width="1"/>')
    domains = [
        ("RUNTIMES & ENGINES", "PHP / Zend Internals · Apache Tomcat / JVM", "Node.js (Windows) · WordPress Core/Plugins", TEAL),
        ("PROTOCOLS & BOUNDARIES", "HTTP/2 · RFC 1867 Multipart · TLS 1.3", "SAML Assertions · OpenWire · PDF Objects", COPPER),
        ("ENGINEERING TOOLCHAIN", "Python 3 · AST / YAML Rules · aiohttp", "Pillow / piexif · ElementTree · Docker Labs", RUST),
    ]
    dw = w // 3
    for i, (head, d1, d2, col) in enumerate(domains):
        dx = i * dw
        if i > 0:
            parts.append(f'    <line x1="{dx}" y1="{fy+14}" x2="{dx}" y2="{fy+70}" stroke="{RULE}" stroke-width="1"/>')
        parts.extend(
            [
                f'    <circle cx="{dx+30}" cy="{fy+26}" r="3" fill="{col}"/>',
                f'    <text x="{dx+41}" y="{fy+30}" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.4" fill="{col}">{esc(head)}</text>',
                f'    <text x="{dx+30}" y="{fy+50}" font-family=\'{FONT_SANS}\' font-size="11.8" font-weight="600" fill="{INK_PRIMARY}">{esc(d1)}</text>',
                f'    <text x="{dx+30}" y="{fy+67}" font-family=\'{FONT_SANS}\' font-size="11" fill="{INK_MUTED}">{esc(d2)}</text>',
            ]
        )

    parts.append("  </g>")
    return svg_wrap(
        w,
        h,
        "Latest Repositories, Completed Works & Research Domains",
        "Auto-updated ledger showing the six most recently updated original repositories by Abdualhadi Khalifa alongside core runtimes, protocols, and tooling domains.",
        defs,
        "\n".join(parts),
    )


# ---------------------------------------------------------------------------
# BOARD 03: Unified 2×2 Research Monograph Spread (1200 x 654)
# ---------------------------------------------------------------------------
def build_board_03_research() -> str:
    w, h = 1200, 654
    uid = "b03"
    defs = base_defs(uid, w, h) + f'''
    <marker id="{uid}-arr-r" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
      <path d="M 0 0 L 6 3 L 0 6 Z" fill="{RUST}"/>
    </marker>
    <marker id="{uid}-arr-c" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
      <path d="M 0 0 L 6 3 L 0 6 Z" fill="{COPPER}"/>
    </marker>'''

    parts = [
        sheet_frame(uid, w, h, grid_opacity=0.35, corners=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        band_header(0, 0, w, "03", "SELECTED RESEARCH & ENGINEERING", "FLAGSHIP MONOGRAPHS · POCS · TOOLS", RUST),
        # Central hairline cross splitting 2x2 spread cleanly
        f'    <line x1="600" y1="34" x2="600" y2="{h}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <line x1="0" y1="350" x2="{w}" y2="350" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        # ---- TOP-LEFT: PHP2Shell Dual Release ----
        f'    <rect x="0" y="34" width="600" height="316" fill="{BG_CARD}"/>',
        f'    <text x="28" y="60" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.4" fill="{RUST}">CASE 01  ·  DUAL RELEASE (OCT 2026)</text>',
        pill(450, 44, 124, 21, "REPORT + SCANNER", TEAL, TEAL_WASH),
        f'    <text x="28" y="88" font-family=\'{FONT_SANS}\' font-size="22" font-weight="700" fill="{INK_PRIMARY}">PHP2Shell Engine Analysis</text>',
        f'    <text x="28" y="106" font-family=\'{FONT_MONO}\' font-size="9.8" fill="{RUST}">CVE-2026-109618 · CVE-2026-109619 · Zend / rfc1867</text>',
        f'    <text x="28" y="128" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">OOM longjmp() bailouts leave shutdown state uninitialized or</text>',
        f'    <text x="28" y="145" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">persist stale global pointers across reused PHP workers —</text>',
        f'    <text x="28" y="162" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">paired with a non-destructive SOC/CERT exposure auditor.</text>',
        # Mini Zend cutaway
        f'    <rect x="28" y="178" width="544" height="148" rx="6" fill="{BG_INSET}" stroke="{BORDER_OUTER}" stroke-width="0.9"/>',
        f'    <text x="42" y="196" font-family=\'{FONT_MONO}\' font-size="8.6" letter-spacing="1.3" fill="{INK_MUTED}">FIG 1.1 — WORKER REQUEST LIFECYCLE &amp; STALE POINTER PATH</text>',
        # Req N boxes
        f'    <rect x="42" y="208" width="84" height="36" rx="4" fill="{BG_CARD}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <text x="84" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.4" font-weight="700" fill="{INK_PRIMARY}">RINIT</text>',
        f'    <rect x="150" y="208" width="114" height="36" rx="4" fill="{COPPER_WASH}" stroke="{COPPER}" stroke-width="1.1"/>',
        f'    <text x="207" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9" font-weight="700" fill="{COPPER}">rfc1867 / sess</text>',
        f'    <rect x="288" y="208" width="122" height="36" rx="4" fill="{RUST_WASH}" stroke="{RUST}" stroke-width="1.2"/>',
        f'    <text x="349" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.1" font-weight="700" fill="{RUST}">zend_bailout()</text>',
        f'    <rect x="434" y="208" width="122" height="36" rx="4" fill="{BG_CARD}" stroke="{RUST}" stroke-width="1"/>',
        f'    <text x="495" y="225" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9" font-weight="700" fill="{INK_PRIMARY}">RSHUTDOWN</text>',
        f'    <text x="495" y="237" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="7.6" fill="{RUST}">109618</text>',
        f'    <line x1="126" y1="226" x2="146" y2="226" stroke="{COPPER}" stroke-width="1.3" marker-end="url(#{uid}-arr-c)"/>',
        f'    <line x1="264" y1="226" x2="284" y2="226" stroke="{RUST}" stroke-width="1.3" marker-end="url(#{uid}-arr-r)"/>',
        f'    <line x1="410" y1="226" x2="430" y2="226" stroke="{RUST}" stroke-width="1.3" marker-end="url(#{uid}-arr-r)"/>',
        f'    <circle r="3" fill="{RUST}"><animateMotion dur="4s" repeatCount="indefinite" path="M 84 226 L 495 226"/></circle>',
        # Dangling pointer return arc
        f'    <path d="M 349 244 L 349 266 L 112 266 L 112 280" fill="none" stroke="{RUST}" stroke-width="1.4" stroke-dasharray="5 3" marker-end="url(#{uid}-arr-r)">',
        f'      <animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.4s" repeatCount="indefinite"/>',
        f'    </path>',
        f'    <rect x="172" y="257" width="136" height="17" rx="3" fill="{RUST_WASH}" stroke="{RUST}" stroke-width="0.8"/>',
        f'    <text x="240" y="268.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="7.9" font-weight="700" fill="{RUST}">STALE EG / PS PTR</text>',
        f'    <rect x="42" y="284" width="150" height="30" rx="4" fill="{RUST_WASH}" stroke="{RUST}" stroke-width="1"/>',
        f'    <text x="117" y="302.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" font-weight="700" fill="{RUST}">REQ N+1 · UAF (109619)</text>',
        # SAPI mini bar
        f'    <rect x="210" y="282" width="346" height="34" rx="4" fill="{BG_CARD}" stroke="{TEAL}" stroke-opacity="0.45" stroke-width="0.9"/>',
        f'    <text x="222" y="297" font-family=\'{FONT_MONO}\' font-size="8.3" fill="{INK_SECONDARY}">mod_php / FrankenPHP</text>',
        f'    <rect x="352" y="290" width="136" height="6" rx="2" fill="{BG_INSET}"/>',
        f'    <rect x="352" y="290" width="128" height="6" rx="2" fill="{RUST}"/>',
        f'    <text x="496" y="297" font-family=\'{FONT_MONO}\' font-size="7.8" font-weight="700" fill="{RUST}">CRIT</text>',
        f'    <text x="222" y="311" font-family=\'{FONT_MONO}\' font-size="8.1" font-weight="600" fill="{TEAL}">✓ Zero-exploit scanner · --local-audit · JSON/CSV/MD</text>',
        # ---- TOP-RIGHT: ZeroHuntAI ----
        f'    <rect x="600" y="34" width="600" height="316" fill="#F5F2EB"/>',
        f'    <text x="628" y="60" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.4" fill="{COPPER}">CASE 02  ·  SOURCE SECURITY SCANNER</text>',
        pill(1042, 44, 130, 21, "ACTIVE PROTOTYPE", COPPER, COPPER_WASH),
        f'    <text x="628" y="88" font-family=\'{FONT_SANS}\' font-size="22" font-weight="700" fill="{INK_PRIMARY}">ZeroHuntAI</text>',
        f'    <text x="628" y="106" font-family=\'{FONT_MONO}\' font-size="9.8" fill="{TEAL}">Python · AST · YAML Rules · Dataflow · Flask / CLI</text>',
        f'    <text x="628" y="128" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">Scans local folders or GitHub repos to trace risky sinks,</text>',
        f'    <text x="628" y="145" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">config secrets, and data paths with call-graph reporting.</text>',
        f'    <text x="628" y="162" font-family=\'{FONT_MONO}\' font-size="9.4" fill="{COPPER}">*Note: ai_model.py is a rule-based placeholder awaiting LLM wiring.</text>',
        # Taint flow graph inset
        f'    <rect x="628" y="178" width="544" height="148" rx="6" fill="{BG_INSET}" stroke="{BORDER_OUTER}" stroke-width="0.9"/>',
        f'    <text x="642" y="196" font-family=\'{FONT_MONO}\' font-size="8.6" letter-spacing="1.3" fill="{INK_MUTED}">FIG 2.1 — SOURCE-TO-SINK AST &amp; TAINT PROPAGATION GRAPH</text>',
        # Edges
        f'    <line x1="686" y1="248" x2="790" y2="226" stroke="{TEAL}" stroke-width="1.4"/>',
        f'    <line x1="686" y1="248" x2="790" y2="288" stroke="{COPPER}" stroke-width="1.4"/>',
        f'    <line x1="790" y1="226" x2="904" y2="246" stroke="{INK_SECONDARY}" stroke-width="1.3"/>',
        f'    <line x1="790" y1="288" x2="904" y2="246" stroke="{COPPER}" stroke-width="1.3"/>',
        f'    <line x1="904" y1="246" x2="1018" y2="226" stroke="{RUST}" stroke-width="1.5"/>',
        f'    <line x1="904" y1="246" x2="1018" y2="288" stroke="{COPPER}" stroke-width="1.3" stroke-dasharray="4 3"/>',
        f'    <line x1="1018" y1="226" x2="1116" y2="256" stroke="{RUST}" stroke-width="1.4"/>',
        f'    <line x1="1018" y1="288" x2="1116" y2="256" stroke="{TEAL}" stroke-width="1.4"/>',
        f'    <circle r="3.6" fill="{RUST}"><animateMotion dur="4.2s" repeatCount="indefinite" path="M 686 248 L 790 226 L 904 246 L 1018 226 L 1116 256"/></circle>',
        f'    <circle r="3" fill="{COPPER}"><animateMotion dur="5.2s" begin="1.1s" repeatCount="indefinite" path="M 686 248 L 790 288 L 904 246 L 1018 288 L 1116 256"/></circle>',
    ]

    z_nodes = [
        (686, 248, "SOURCE", TEAL, TEAL_WASH, 25),
        (790, 226, "AST", INK_SECONDARY, BG_CARD, 19),
        (790, 288, "YAML", COPPER, COPPER_WASH, 19),
        (904, 246, "FLOW", COPPER, COPPER_WASH, 20),
        (1018, 226, "SINK", RUST, RUST_WASH, 20),
        (1018, 288, "RULE*", INK_MUTED, SLATE_WASH, 19),
        (1116, 256, "OUT", TEAL, TEAL_WASH, 20),
    ]
    for nx, ny, lbl, col, bgc, r in z_nodes:
        fs = 7.4 if len(lbl) >= 6 else 7.8
        parts.append(f'    <circle cx="{nx}" cy="{ny}" r="{r}" fill="{bgc}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'    <text x="{nx}" y="{ny+2.8}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="{fs}" font-weight="700" fill="{col}">{lbl}</text>')

    # ---- BOTTOM-LEFT: Apache Tomcat Research Pair ----
    parts.extend(
        [
            f'    <rect x="0" y="350" width="600" height="304" fill="#F5F2EB"/>',
            f'    <text x="28" y="378" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.4" fill="{COPPER}">CASE 03  ·  APACHE TOMCAT PAIR (MAR–APR 2025)</text>',
            pill(460, 362, 114, 21, "POC + DETECTOR", COPPER, COPPER_WASH),
            # 24813 block
            f'    <rect x="28" y="396" width="544" height="108" rx="6" fill="{BG_CARD}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
            f'    <text x="44" y="418" font-family=\'{FONT_MONO}\' font-size="9.4" font-weight="700" fill="{RUST}">CVE-2025-24813  ·  SESSION DESERIALIZATION POC</text>',
            f'    <text x="44" y="436" font-family=\'{FONT_SANS}\' font-size="11.8" fill="{INK_SECONDARY}">Tests HTTP PUT writability, uploads serialized payload, triggers GET deserialization.</text>',
            f'    <rect x="44" y="450" width="114" height="36" rx="4" fill="{COPPER_WASH}" stroke="{COPPER}" stroke-width="1.1"/>',
            f'    <text x="101" y="471" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.2" font-weight="700" fill="{COPPER}">PUT payload.ser</text>',
            f'    <rect x="210" y="450" width="150" height="36" rx="4" fill="{BG_INSET}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
            f'    <text x="285" y="471" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9" fill="{INK_PRIMARY}">/sessions/*.session</text>',
            f'    <rect x="412" y="450" width="142" height="36" rx="4" fill="{RUST_WASH}" stroke="{RUST}" stroke-width="1.1"/>',
            f'    <text x="483" y="471" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.1" font-weight="700" fill="{RUST}">GET · DESERIALIZE</text>',
            f'    <line x1="158" y1="468" x2="206" y2="468" stroke="{COPPER}" stroke-width="1.4" marker-end="url(#{uid}-arr-c)"/>',
            f'    <line x1="360" y1="468" x2="408" y2="468" stroke="{RUST}" stroke-width="1.4" marker-end="url(#{uid}-arr-r)"/>',
            f'    <circle r="3" fill="{COPPER}"><animateMotion dur="3.4s" repeatCount="indefinite" path="M 158 468 L 408 468"/></circle>',
            # 31650 block
            f'    <rect x="28" y="518" width="544" height="108" rx="6" fill="{BG_CARD}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
            f'    <text x="44" y="540" font-family=\'{FONT_MONO}\' font-size="9.4" font-weight="700" fill="{COPPER}">CVE-2025-31650  ·  TOMCATKILLER (HTTP/2 DETECTOR)</text>',
            f'    <text x="44" y="558" font-family=\'{FONT_SANS}\' font-size="11.8" fill="{INK_SECONDARY}">Detects invalid HTTP/2 priority-header memory leak DoS in Tomcat 10.1.10–10.1.39.</text>',
            f'    <rect x="44" y="576" width="56" height="24" rx="3" fill="{COPPER_WASH}" stroke="{COPPER}" stroke-width="1"/>',
            f'    <text x="72" y="591.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" font-weight="700" fill="{COPPER}">PRI #1</text>',
            f'    <rect x="108" y="576" width="56" height="24" rx="3" fill="{COPPER_WASH}" stroke="{COPPER}" stroke-width="1"/>',
            f'    <text x="136" y="591.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" font-weight="700" fill="{COPPER}">PRI #2</text>',
            f'    <rect x="172" y="576" width="56" height="24" rx="3" fill="{RUST_WASH}" stroke="{RUST}" stroke-width="1"/>',
            f'    <text x="200" y="591.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" font-weight="700" fill="{RUST}">PRI #N</text>',
            f'    <line x1="236" y1="588" x2="278" y2="588" stroke="{RUST}" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#{uid}-arr-r)"/>',
            f'    <text x="290" y="578" font-family=\'{FONT_MONO}\' font-size="8.2" font-weight="700" fill="{INK_MUTED}">JVM HEAP PRESSURE → OOM</text>',
            f'    <rect x="290" y="584" width="264" height="16" rx="4" fill="{BG_INSET}" stroke="{BORDER_OUTER}" stroke-width="0.9"/>',
            f'    <rect x="292" y="586" width="160" height="12" rx="3" fill="{COPPER}">',
            f'      <animate attributeName="width" values="60;196;252;196;60" dur="6s" repeatCount="indefinite"/>',
            f'      <animate attributeName="fill" values="{COPPER};{COPPER};{RUST};{COPPER};{COPPER}" dur="6s" repeatCount="indefinite"/>',
            f'    </rect>',
            # ---- BOTTOM-RIGHT: Web & Tooling 2x2 Sub-grid ----
            f'    <rect x="600" y="350" width="600" height="304" fill="{BG_CARD}"/>',
            f'    <text x="628" y="378" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.4" fill="{TEAL}">CASE 04  ·  WEB EXPLOIT POCS &amp; PYTHON UTILITIES</text>',
            pill(1056, 362, 116, 21, "4 MODULES", TEAL, TEAL_WASH),
        ]
    )

    quads = [
        (628, 396, "CVE-2026-32475", "Elementor Pro", "Dual-loop UPLOAD_ERR_NO_FILE", "bypass writes .php payload.", "Credit: Tin Pham / Patchstack", RUST),
        (908, 396, "CVE-2026-19598", "Pods WordPress", "Async aiohttp PoC testing", "non-terminating pods_error().", "Credit: Wordfence Threat Intel", RUST),
        (628, 518, "PYTHON · SEP 2024", "MetaInjector", "Injects encoded test payloads", "into JPEG / PNG / SVG EXIF.", "Pillow · piexif · ElementTree", COPPER),
        (908, 518, "PYTHON · MAY 2024", "403Ruaad", "403 bypass probing via path,", "verbs, headers & response diff.", "Encoding · Verbs · Splitting", TEAL),
    ]
    for qx, qy, meta, qtitle, l1, l2, foot, col in quads:
        parts.extend(
            [
                f'    <rect x="{qx}" y="{qy}" width="264" height="108" rx="6" fill="#F5F2EB" stroke="{BORDER_OUTER}" stroke-width="1"/>',
                f'    <line x1="{qx+14}" y1="{qy}" x2="{qx+250}" y2="{qy}" stroke="{col}" stroke-width="2"/>',
                f'    <text x="{qx+16}" y="{qy+22}" font-family=\'{FONT_MONO}\' font-size="8.8" font-weight="700" letter-spacing="1" fill="{col}">{esc(meta)}</text>',
                f'    <text x="{qx+16}" y="{qy+44}" font-family=\'{FONT_SANS}\' font-size="16" font-weight="700" fill="{INK_PRIMARY}">{esc(qtitle)}</text>',
                f'    <text x="{qx+16}" y="{qy+64}" font-family=\'{FONT_SANS}\' font-size="11.2" fill="{INK_SECONDARY}">{esc(l1)}</text>',
                f'    <text x="{qx+16}" y="{qy+79}" font-family=\'{FONT_SANS}\' font-size="11.2" fill="{INK_SECONDARY}">{esc(l2)}</text>',
                f'    <text x="{qx+16}" y="{qy+96}" font-family=\'{FONT_MONO}\' font-size="8.2" fill="{INK_MUTED}">{esc(foot)}</text>',
            ]
        )

    parts.append("  </g>")
    return svg_wrap(
        w,
        h,
        "Selected Research & Engineering Monograph Spread",
        "Unified 2x2 architectural showcase covering PHP2Shell CVE-2026-109618 and CVE-2026-109619, ZeroHuntAI, Apache Tomcat CVE-2025-24813 and CVE-2025-31650, Elementor Pro, Pods, MetaInjector, and 403Ruaad.",
        defs,
        "\n".join(parts),
    )


# ---------------------------------------------------------------------------
# BOARD 04: Seamless Services Charter + Direct Contact Channel (1200 x 478)
# ---------------------------------------------------------------------------
def build_board_04_services_channel() -> str:
    w, h = 1200, 478
    uid = "b04"
    defs = base_defs(uid, w, h)

    services = [
        ("S-01", "Vulnerability Research", "Root-cause dissection, patch diffing,", "invariant tracing & technical reports.", "PHP2Shell · jsPDF · mod_ssl", RUST),
        ("S-02", "Web App Security Assessment", "Upload pipelines, auth/session flaws,", "access controls & WAF bypass testing.", "Elementor · Pods · 403Ruaad", COPPER),
        ("S-03", "Exploit & PoC Development", "Isolated lab reproductions validating", "real impact inside scoped targets.", "Tomcat · Ivanti · Node.js", RUST),
        ("S-04", "Python Security Tooling", "Multi-threaded CLI auditors, probes,", "and JSON / CSV / Markdown exports.", "Php2shell-Scanner · MetaInjector", TEAL),
        ("S-05", "Automation & Code Auditing", "AST & YAML rule scans, local binary", "and INI checks, triage helpers.", "ZeroHuntAI · --local-audit", TEAL),
        ("S-06", "Technical Advisory & Labs", "Exposure matrices, Docker test labs,", "and prioritized remediation plans.", "12-section report · DFIR guide", COPPER),
    ]

    wave_d = "M 706 404 " + " ".join(
        f"L {706 + i*14} {404 + math.sin(i*0.65)*13*(1 - abs(i-15)/18):.1f}"
        for i in range(32)
    )

    parts = [
        sheet_frame(uid, w, h, grid_opacity=0.35, corners=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        band_header(0, 0, w, "04", "ENGAGEMENTS & SERVICES", "AUTHORIZED SCOPE ONLY · GROUNDED IN PUBLIC WORK", TEAL),
    ]

    # Seamless hairline 3x2 grid (NO floating gaps!)
    cw, ch = 400, 148
    for idx, (code, title, l1, l2, ref, col) in enumerate(services):
        r, c = idx // 3, idx % 3
        x, y = c * cw, 34 + r * ch
        bg = BG_CARD if (r + c) % 2 == 0 else "#F4F0E7"
        parts.extend(
            [
                f'    <rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{bg}"/>',
                f'    <line x1="{x}" y1="{y+ch}" x2="{x+cw}" y2="{y+ch}" stroke="{RULE}" stroke-width="1"/>',
                f'    <line x1="{x}" y1="{y}" x2="{x}" y2="{y+ch}" stroke="{RULE}" stroke-width="1"/>' if c > 0 else "",
                f'    <line x1="{x+24}" y1="{y}" x2="{x+86}" y2="{y}" stroke="{col}" stroke-width="2.2"/>',
                f'    <text x="{x+26}" y="{y+26}" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.6" fill="{col}">{code}</text>',
                f'    <circle cx="{x+cw-24}" cy="{y+22}" r="2.8" fill="{col}"/>',
                f'    <text x="{x+26}" y="{y+53}" font-family=\'{FONT_SANS}\' font-size="16" font-weight="700" fill="{INK_PRIMARY}">{esc(title)}</text>',
                f'    <text x="{x+26}" y="{y+78}" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">{esc(l1)}</text>',
                f'    <text x="{x+26}" y="{y+95}" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">{esc(l2)}</text>',
                f'    <line x1="{x+26}" y1="{y+112}" x2="{x+cw-26}" y2="{y+112}" stroke="{RULE_SOFT}" stroke-width="0.9"/>',
                f'    <text x="{x+26}" y="{y+130}" font-family=\'{FONT_MONO}\' font-size="8.9" fill="{INK_MUTED}">EVIDENCE · {esc(ref)}</text>',
            ]
        )

    # Flush Band 2: Direct Channel Sign-off
    parts.append(band_header(0, 330, w, "05", "OPEN CHANNEL", "DIRECT CORRESPONDENCE · AUTHORIZED WORK", COPPER))
    parts.extend(
        [
            f'    <rect x="0" y="364" width="{w}" height="114" fill="{BG_CARD}"/>',
            f'    <ellipse cx="928" cy="414" rx="220" ry="50" fill="url(#{uid}-teal-halo)"/>',
            ak_crest(36, 386, 1.24),
            f'    <text x="116" y="405" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1.8" fill="{TEAL}">EMAIL  //  RESEARCH &amp; SECURITY INQUIRIES</text>',
            f'    <text x="116" y="432" font-family=\'{FONT_SANS}\' font-size="22.5" font-weight="700" letter-spacing="0.6" fill="{INK_PRIMARY}">abdualhadi.khalifa96@gmail.com</text>',
            f'    <text x="116" y="453" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1.2" fill="{INK_MUTED}">ABDUALHADI KHALIFA  ·  @ABSHOLI7LY  ·  LIBYA</text>',
            f'    <line x1="706" y1="404" x2="1156" y2="404" stroke="{RULE}" stroke-width="1"/>',
            f'    <path d="{wave_d}" fill="none" stroke="{TEAL}" stroke-width="1.6"/>',
            f'    <circle r="3.2" fill="{COPPER}"><animateMotion dur="5s" repeatCount="indefinite" path="{wave_d}"/></circle>',
            f'    <text x="1156" y="452" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9" letter-spacing="1.2" fill="{INK_MUTED}">AUTHORIZED RESEARCH · INDEPENDENT LAB</text>',
            "  </g>",
        ]
    )
    return svg_wrap(
        w,
        h,
        "Services Capability Charter & Direct Channel",
        "Seamless 3x2 capability grid detailing six authorized cybersecurity services paired with direct contact information and animated signal waveform.",
        defs,
        "\n".join(p for p in parts if p),
    )


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    LINKS_DIR.mkdir(parents=True, exist_ok=True)

    # Load cached recent data if present
    cache_path = DATA_DIR / "recent_repos.json"
    recent_items = DEFAULT_RECENT
    updated_label = "SYNCED 2026-12-21"
    if cache_path.exists():
        data = json.loads(cache_path.read_text(encoding="utf-8"))
        recent_items = data.get("items", DEFAULT_RECENT)
        updated_label = data.get("updated_label", updated_label)

    outputs = {
        ASSETS / "board-01-identity.svg": build_board_01(),
        ASSETS / "recent-ledger.svg": build_recent_ledger(recent_items, updated_label),
        ASSETS / "board-03-research.svg": build_board_03_research(),
        ASSETS / "board-04-services-channel.svg": build_board_04_services_channel(),
        ASSETS / "nav-01-observatory.svg": build_nav_key("01", "PROTOCOL", COPPER, "n1"),
        ASSETS / "nav-02-research.svg": build_nav_key("02", "RECENT", TEAL, "n2"),
        ASSETS / "nav-03-services.svg": build_nav_key("03", "RESEARCH", RUST, "n3"),
        ASSETS / "nav-04-archive.svg": build_nav_key("04", "SERVICES", TEAL, "n4"),
        ASSETS / "nav-05-contact.svg": build_nav_key("05", "ARCHIVE", INK_SECONDARY, "n5"),
        ASSETS / "header-archive.svg": build_subpage_header("04", "DOSSIER ARCHIVE", "CURATED REPOSITORIES · 2024–2026", INK_SECONDARY, "ha"),
        ASSETS / "header-services.svg": build_subpage_header("03", "ENGAGEMENTS & SERVICES", "AUTHORIZED CAPABILITIES", TEAL, "hs"),
        ASSETS / "header-protocol.svg": build_subpage_header("01", "RESEARCH METHODOLOGY", "PROTOCOL & ATTRIBUTION", COPPER, "hp"),
        LINKS_DIR / "email.svg": build_channel_chip("EMAIL", COPPER, "ce"),
        LINKS_DIR / "x.svg": build_channel_chip("X / TWITTER", INK_SECONDARY, "cx"),
        LINKS_DIR / "linkedin.svg": build_channel_chip("LINKEDIN", TEAL, "cl"),
        LINKS_DIR / "medium.svg": build_channel_chip("MEDIUM", INK_SECONDARY, "cm"),
        LINKS_DIR / "stackoverflow.svg": build_channel_chip("STACK OVERFLOW", COPPER, "cs"),
        LINKS_DIR / "instagram.svg": build_channel_chip("INSTAGRAM", INK_SECONDARY, "ci"),
        LINKS_DIR / "facebook.svg": build_channel_chip("FACEBOOK", INK_MUTED, "cf"),
    }

    total = 0
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        sz = len(content.encode("utf-8"))
        total += sz
        print(f"wrote {path.relative_to(ROOT)} ({sz:,} B)")
    print(f"Total: {len(outputs)} SVGs, {total:,} bytes")


if __name__ == "__main__":
    main()
