#!/usr/bin/env python3
"""
Generate custom SVG plates, animated technical diagrams, navigation keys,
and channel badges for the absholi7ly GitHub Profile ("FAULT//LINE").

Pure Python standard library — zero external dependencies.
All generated SVGs rely strictly on GitHub-safe SVG 1.1/2.0 features + SMIL
animations (<animate>, <animateTransform>, <animateMotion>). No <script>,
no <foreignObject>, no external font/image URLs.
"""

from __future__ import annotations

import math
import os
from pathlib import Path
from typing import List, Tuple
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
LINKS_DIR = ASSETS / "links"

# ---------------------------------------------------------------------------
# Design Tokens — FAULT//LINE Optical Research Observatory
# ---------------------------------------------------------------------------
BG_DEEP = "#06080B"
BG_PLATE = "#0B0F15"
BG_PANEL = "#10161F"
BG_PANEL_ALT = "#0D121A"
BORDER_OUTER = "#263140"
BORDER_INNER = "#1C2532"
RULE = "#1F2937"
RULE_SOFT = "#161E29"

INK_PRIMARY = "#EFEBE2"      # Warm bone-white (16.5:1 on BG_PLATE)
INK_SECONDARY = "#B5BFC9"    # High-legibility silver-bone
INK_MUTED = "#8593A4"        # Secondary readable metadata (~5.9:1 on BG_PLATE)
INK_LABEL = "#6F7F92"        # Subtle axis/metadata text (~4.6:1 on BG_PLATE)
INK_DECOR = "#334154"        # Decorative grid ticks / hairlines only

AMBER = "#E5A93C"            # Primary precision accent (9.1:1 on BG_PLATE)
AMBER_SOFT = "#B88428"
AMBER_DIM = "#3A2D16"
TEAL = "#45C4B0"             # Defensive / verified / active signal (8.9:1)
TEAL_DIM = "#143531"
CRIMSON = "#DC5A4E"          # Fault-boundary / broken invariant marker (5.0:1)
CRIMSON_DIM = "#3B1B19"

FONT_SANS = '"Segoe UI", "Helvetica Neue", -apple-system, BlinkMacSystemFont, "DejaVu Sans", Arial, sans-serif'
FONT_MONO = '"SFMono-Regular", ui-monospace, Menlo, Consolas, "DejaVu Sans Mono", monospace'


# ---------------------------------------------------------------------------
# Shared SVG Helpers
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
    role: str = "img",
) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="{role}" aria-labelledby="t desc">
  <title id="t">{esc(title)}</title>
  <desc id="desc">{esc(desc)}</desc>
  <defs>
{defs}
  </defs>
{body}
</svg>
'''


def common_defs(uid: str, width: int, height: int) -> str:
    return f'''    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D1219"/>
      <stop offset="52%" stop-color="{BG_PLATE}"/>
      <stop offset="100%" stop-color="{BG_DEEP}"/>
    </linearGradient>
    <radialGradient id="{uid}-amber-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="{AMBER}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{uid}-teal-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{TEAL}" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="{TEAL}" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="{TEAL}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{uid}-red-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.28"/>
      <stop offset="60%" stop-color="{CRIMSON}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-amber-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{AMBER}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{AMBER}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-teal-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{TEAL}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{TEAL}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{TEAL}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="{uid}-grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#18212D" stroke-width="0.6" opacity="0.55"/>
      <path d="M 38 0 L 42 0 M 0 38 L 0 42" fill="none" stroke="#283546" stroke-width="0.8" opacity="0.7"/>
    </pattern>
    <clipPath id="{uid}-clip">
      <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12"/>
    </clipPath>'''


def plate_frame(
    uid: str, width: int, height: int, grid_opacity: float = 0.48, ticks: bool = True
) -> str:
    parts = [
        f'  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="12" fill="url(#{uid}-bg)" stroke="{BORDER_OUTER}" stroke-width="1.2"/>',
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <rect x="0" y="0" width="{width}" height="{height}" fill="url(#{uid}-grid)" opacity="{grid_opacity:.2f}"/>',
        f'    <rect x="14" y="14" width="{width - 28}" height="{height - 28}" rx="8" fill="none" stroke="{BORDER_INNER}" stroke-width="0.8" opacity="0.7"/>',
    ]
    # Precision corner brackets
    b = 14
    m = 14
    corners = [
        f"M {m} {m+b} L {m} {m} L {m+b} {m}",
        f"M {width-m-b} {m} L {width-m} {m} L {width-m} {m+b}",
        f"M {m} {height-m-b} L {m} {height-m} L {m+b} {height-m}",
        f"M {width-m-b} {height-m} L {width-m} {height-m} L {width-m} {height-m-b}",
    ]
    for d in corners:
        parts.append(
            f'    <path d="{d}" fill="none" stroke="{AMBER}" stroke-width="1.4" opacity="0.78"/>'
        )
    if ticks:
        tick_lines = []
        for x in range(60, width - 50, 20):
            h = 7 if (x - 60) % 100 == 0 else 3.5
            tick_lines.append(f"M {x} 14 L {x} {14 + h}")
            tick_lines.append(f"M {x} {height - 14} L {x} {height - 14 - h}")
        parts.append(
            f'    <path d="{" ".join(tick_lines)}" stroke="{INK_DECOR}" stroke-width="0.8" opacity="0.85"/>'
        )
    parts.append("  </g>")
    return "\n".join(parts)


def ak_monogram(x: float, y: float, scale: float = 1.0, uid: str = "ak") -> str:
    """Bespoke geometric caliper + fault-line AK crest emblem (48x48 nominal)."""
    return f'''  <g transform="translate({x:.1f},{y:.1f}) scale({scale:.3f})">
    <polygon points="24,1 46,13 46,35 24,47 2,35 2,13" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1.4"/>
    <polygon points="24,5 42,15 42,33 24,43 6,33 6,15" fill="none" stroke="{INK_DECOR}" stroke-width="0.8"/>
    <!-- Left glyph: geometric A -->
    <path d="M 11 33 L 19 14 L 24 27 M 14.5 26 L 21.5 26" fill="none" stroke="{INK_PRIMARY}" stroke-width="2.1" stroke-linecap="square" stroke-linejoin="miter"/>
    <!-- Right glyph: geometric K -->
    <path d="M 27.5 14 L 27.5 33 M 36.5 15 L 28.5 23.5 L 37 33" fill="none" stroke="{INK_SECONDARY}" stroke-width="2.0" stroke-linecap="square" stroke-linejoin="miter"/>
    <!-- Surgical fault line bisecting crest -->
    <line x1="7" y1="36" x2="41" y2="11" stroke="{AMBER}" stroke-width="1.3" opacity="0.9">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="4.2s" repeatCount="indefinite"/>
    </line>
    <circle cx="24" cy="23.5" r="2.2" fill="{AMBER}"/>
  </g>'''


def polar(cx: float, cy: float, r: float, deg: float) -> Tuple[float, float]:
    rad = math.radians(deg - 90.0)
    return cx + r * math.cos(rad), cy + r * math.sin(rad)


def arc_path(cx: float, cy: float, r: float, start_deg: float, end_deg: float) -> str:
    x1, y1 = polar(cx, cy, r, start_deg)
    x2, y2 = polar(cx, cy, r, end_deg)
    sweep = (end_deg - start_deg) % 360
    large = 1 if sweep > 180 else 0
    return f"M {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 {large} 1 {x2:.2f} {y2:.2f}"


def sector_path(cx: float, cy: float, r: float, start_deg: float, end_deg: float) -> str:
    x1, y1 = polar(cx, cy, r, start_deg)
    x2, y2 = polar(cx, cy, r, end_deg)
    return (
        f"M {cx:.2f} {cy:.2f} L {x1:.2f} {y1:.2f} "
        f"A {r:.2f} {r:.2f} 0 0 1 {x2:.2f} {y2:.2f} Z"
    )


def tag_pill(
    x: float, y: float, w: float, text: str, color: str = AMBER, bg: str = BG_PANEL
) -> str:
    return f'''    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="22" rx="4" fill="{bg}" stroke="{color}" stroke-opacity="0.45" stroke-width="0.9"/>
    <text x="{x + w/2:.1f}" y="{y + 14.5:.1f}" text-anchor="middle" font-family='{FONT_MONO}' font-size="10.2" letter-spacing="1.2" fill="{color}">{esc(text)}</text>'''


# ---------------------------------------------------------------------------
# 1. HERO OBSERVATORY PLATE (1200 x 490)
# ---------------------------------------------------------------------------
def build_hero() -> str:
    w, h = 1200, 490
    uid = "hero"
    cx, cy = 928, 248

    defs = common_defs(uid, w, h) + f'''
    <linearGradient id="{uid}-sweep" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0.01"/>
    </linearGradient>
    <radialGradient id="{uid}-aperture" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#131B27"/>
      <stop offset="72%" stop-color="#0A0E14"/>
      <stop offset="100%" stop-color="#070A0F"/>
    </radialGradient>
    <linearGradient id="{uid}-scanbeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{AMBER}" stop-opacity="0"/>
      <stop offset="45%" stop-color="{AMBER}" stop-opacity="0.9"/>
      <stop offset="55%" stop-color="{INK_PRIMARY}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="{uid}-core-clip">
      <circle cx="{cx}" cy="{cy}" r="94"/>
    </clipPath>'''

    # Degree ticks around reticle
    tick_paths_minor: List[str] = []
    tick_paths_major: List[str] = []
    for deg in range(0, 360, 5):
        r_in = 152 if deg % 30 == 0 else (157 if deg % 15 == 0 else 160)
        r_out = 165
        x1, y1 = polar(cx, cy, r_in, deg)
        x2, y2 = polar(cx, cy, r_out, deg)
        seg = f"M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}"
        if deg % 30 == 0:
            tick_paths_major.append(seg)
        else:
            tick_paths_minor.append(seg)

    # Subtle radial coordinate hairlines
    cardinal_labels = [
        (0, "000°"),
        (90, "090°"),
        (180, "180°"),
        (270, "270°"),
    ]
    lbl_svg = []
    for deg, txt in cardinal_labels:
        lx, ly = polar(cx, cy, 178, deg)
        lbl_svg.append(
            f'    <text x="{lx:.1f}" y="{ly + 3.5:.1f}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1" fill="{INK_LABEL}">{txt}</text>'
        )

    # Fault-node trace inside optical core
    fx, fy = cx + 18, cy - 12

    # Divider vertical hairline between identity & reticle
    body = [
        plate_frame(uid, w, h, grid_opacity=0.52, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        # Ambient subtle lighting orbs
        f'    <ellipse cx="{cx}" cy="{cy}" rx="280" ry="240" fill="url(#{uid}-amber-glow)" opacity="0.65"/>',
        f'    <ellipse cx="260" cy="180" rx="340" ry="200" fill="url(#{uid}-teal-glow)" opacity="0.22"/>',
        # Vertical hairline divider
        f'    <line x1="686" y1="68" x2="686" y2="432" stroke="{RULE}" stroke-width="1" stroke-dasharray="3 5"/>',
        # Top telemetry bar inside bezel
        f'    <text x="58" y="42" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="2" fill="{INK_LABEL}">FAULT//LINE  ·  INDEPENDENT RESEARCH OBSERVATORY</text>',
        f'    <circle cx="526" cy="38.5" r="3.2" fill="{TEAL}">'
        f'<animate attributeName="opacity" values="0.35;1;0.35" dur="2.8s" repeatCount="indefinite"/></circle>',
        f'    <text x="537" y="42" font-family=\'{FONT_MONO}\' font-size="10" letter-spacing="1.6" fill="{TEAL}">SIGNAL NOMINAL</text>',
        f'    <text x="1144" y="42" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="10" letter-spacing="1.8" fill="{INK_LABEL}">EDITION // 2026.12</text>',
        f'    <line x1="56" y1="56" x2="1144" y2="56" stroke="{RULE}" stroke-width="0.9"/>',
        # Left Identity Composition
        ak_monogram(58, 86, 1.05, uid),
        f'    <text x="122" y="106" font-family=\'{FONT_MONO}\' font-size="11.2" letter-spacing="2.4" fill="{AMBER}">SPECIMEN 01  //  @ABSHOLI7LY</text>',
        f'    <text x="122" y="126" font-family=\'{FONT_MONO}\' font-size="10.5" letter-spacing="1.8" fill="{INK_MUTED}">LIBYA  ·  VULNERABILITY DISSECTION</text>',
        # Monumental Display Wordmark
        f'    <text x="58" y="210" font-family=\'{FONT_SANS}\' font-size="60" font-weight="700" letter-spacing="3.5" fill="{INK_PRIMARY}">ABDUALHADI</text>',
        f'    <text x="60" y="268" font-family=\'{FONT_SANS}\' font-size="56" font-weight="300" letter-spacing="11" fill="{INK_SECONDARY}">KHALIFA</text>',
        # Razor datum line + animated amber sweep pulse
        f'    <line x1="58" y1="291" x2="646" y2="291" stroke="{RULE}" stroke-width="1.2"/>',
        f'    <rect x="58" y="289.8" width="120" height="2.4" fill="url(#{uid}-scanbeam)">',
        f'      <animate attributeName="x" values="58;526;58" dur="8.5s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>',
        f'    </rect>',
        # Fault notch glyph on datum
        f'    <polygon points="444,291 450,285 456,291 450,297" fill="{BG_PLATE}" stroke="{AMBER}" stroke-width="1.3"/>',
        # Role line
        f'    <text x="58" y="324" font-family=\'{FONT_MONO}\' font-size="12.2" font-weight="600" letter-spacing="1.9" fill="{AMBER}">CYBERSECURITY RESEARCHER  ·  EXPLOIT ANALYSIS</text>',
        # Concise authentic positioning
        f'    <text x="58" y="354" font-family=\'{FONT_SANS}\' font-size="15.2" fill="{INK_SECONDARY}">Tracing invariant failures from engine internals and HTTP</text>',
        f'    <text x="58" y="376" font-family=\'{FONT_SANS}\' font-size="15.2" fill="{INK_SECONDARY}">parsers to reproducible PoCs and defensive Python tooling.</text>',
        # Dry authentic epigraph from actual GitHub bio
        f'    <line x1="58" y1="402" x2="58" y2="424" stroke="{TEAL}" stroke-width="2" opacity="0.8"/>',
        f'    <text x="72" y="417" font-family=\'{FONT_MONO}\' font-size="12" font-style="italic" fill="{INK_MUTED}">“My account is not always useful to you.”</text>',
        # Bottom qualitative metadata bar (NO stats/counters!)
        f'    <line x1="56" y1="444" x2="1144" y2="444" stroke="{RULE}" stroke-width="0.9"/>',
        f'    <text x="58" y="465" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="1.6" fill="{INK_LABEL}">MODE</text>',
        f'    <text x="108" y="465" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="1.2" fill="{INK_SECONDARY}">RESEARCH + DEFENSIVE AUDITING</text>',
        f'    <text x="394" y="465" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="1.6" fill="{INK_LABEL}">CORE</text>',
        f'    <text x="444" y="465" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="1.2" fill="{INK_SECONDARY}">PYTHON · PHP · C · HTTP/TLS</text>',
        f'    <circle cx="718" cy="461.5" r="3" fill="{AMBER}">'
        f'<animate attributeName="opacity" values="0.45;1;0.45" dur="3.6s" repeatCount="indefinite"/></circle>',
        f'    <text x="730" y="465" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="1.4" fill="{AMBER}">OPEN FOR AUTHORIZED SECURITY ENGAGEMENTS</text>',
        # Right Signature Optical Reticle Chamber
        f'    <path d="M 728 96 L 728 80 L 744 80 M 1112 80 L 1128 80 L 1128 96 M 728 400 L 728 416 L 744 416 M 1112 416 L 1128 416 L 1128 400" fill="none" stroke="{INK_DECOR}" stroke-width="1.3"/>',
        # Background crosshairs
        f'    <line x1="{cx - 172}" y1="{cy}" x2="{cx + 172}" y2="{cy}" stroke="{INK_DECOR}" stroke-width="0.7" opacity="0.55"/>',
        f'    <line x1="{cx}" y1="{cy - 168}" x2="{cx}" y2="{cy + 168}" stroke="{INK_DECOR}" stroke-width="0.7" opacity="0.55"/>',
        # Outer dial ring + ticks
        f'    <circle cx="{cx}" cy="{cy}" r="165" fill="none" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <path d="{" ".join(tick_paths_minor)}" stroke="{INK_DECOR}" stroke-width="0.8"/>',
        f'    <path d="{" ".join(tick_paths_major)}" stroke="{INK_LABEL}" stroke-width="1.2"/>',
        *lbl_svg,
        # Slowly rotating outer vernier arcs (Engine / Runtime layer)
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="88s" repeatCount="indefinite"/>',
        f'      <path d="{arc_path(cx, cy, 144, 12, 82)}" fill="none" stroke="{AMBER}" stroke-width="2" opacity="0.75"/>',
        f'      <path d="{arc_path(cx, cy, 144, 125, 195)}" fill="none" stroke="{INK_LABEL}" stroke-width="1.2" opacity="0.6"/>',
        f'      <path d="{arc_path(cx, cy, 144, 228, 322)}" fill="none" stroke="{TEAL}" stroke-width="1.6" opacity="0.68"/>',
        f'      <circle cx="{polar(cx, cy, 144, 12)[0]:.1f}" cy="{polar(cx, cy, 144, 12)[1]:.1f}" r="2.8" fill="{AMBER}"/>',
        f'      <circle cx="{polar(cx, cy, 144, 322)[0]:.1f}" cy="{polar(cx, cy, 144, 322)[1]:.1f}" r="2.5" fill="{TEAL}"/>',
        f'    </g>',
        # Counter-rotating mid ring (Protocol / Parser layer)
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="54s" repeatCount="indefinite"/>',
        f'      <circle cx="{cx}" cy="{cy}" r="122" fill="none" stroke="{BORDER_OUTER}" stroke-width="1" stroke-dasharray="10 6 2 6"/>',
        f'      <path d="{arc_path(cx, cy, 122, 40, 118)}" fill="none" stroke="{INK_SECONDARY}" stroke-width="1.6" opacity="0.65"/>',
        f'      <path d="{arc_path(cx, cy, 122, 210, 275)}" fill="none" stroke="{CRIMSON}" stroke-width="1.6" opacity="0.78"/>',
        f'    </g>',
        # Fast inner ring (Invariant boundary)
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="32s" repeatCount="indefinite"/>',
        f'      <circle cx="{cx}" cy="{cy}" r="103" fill="none" stroke="{INK_DECOR}" stroke-width="1" stroke-dasharray="3 9"/>',
        f'    </g>',
        # Rotating optical sweep sector
        f'    <g>',
        f'      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="14s" repeatCount="indefinite"/>',
        f'      <path d="{sector_path(cx, cy, 140, -38, 0)}" fill="url(#{uid}-sweep)" opacity="0.85"/>',
        f'      <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 140}" stroke="{AMBER}" stroke-width="1.2" opacity="0.8"/>',
        f'    </g>',
        # Core dark aperture with animated fault-trace waveform
        f'    <circle cx="{cx}" cy="{cy}" r="94" fill="url(#{uid}-aperture)" stroke="{BORDER_OUTER}" stroke-width="1.4"/>',
        f'    <g clip-path="url(#{uid}-core-clip)">',
        f'      <path d="M {cx-92} {cy-44} H {cx+92} M {cx-92} {cy-22} H {cx+92} M {cx-92} {cy+22} H {cx+92} M {cx-92} {cy+44} H {cx+92}" stroke="#182230" stroke-width="0.7"/>',
        f'      <path d="M {cx-44} {cy-92} V {cy+92} M {cx+44} {cy-92} V {cy+92}" stroke="#182230" stroke-width="0.7"/>',
        # Nominal execution trace (teal)
        f'      <path d="M {cx-96} {cy+16} L {cx-58} {cy+16} L {cx-44} {cy+3} L {cx-20} {cy+3} L {cx-6} {cy+16} L {cx+96} {cy+16}" fill="none" stroke="{TEAL}" stroke-width="1.6" opacity="0.8"/>',
        # Divergent fault trace (amber -> crimson)
        f'      <path d="M {cx-96} {cy-12} L {cx-36} {cy-12} L {cx-20} {cy-29} L {cx-4} {cy-12} L {fx} {fy} L {cx+32} {cy-44} L {cx+50} {cy-44} L {cx+64} {cy-12} L {cx+96} {cy-12}" fill="none" stroke="{AMBER}" stroke-width="1.8" opacity="0.92"/>',
        f'      <path d="M {fx} {fy} L {cx+32} {cy-44} L {cx+50} {cy-44} L {cx+64} {cy-12}" fill="none" stroke="{CRIMSON}" stroke-width="2.2">',
        f'        <animate attributeName="opacity" values="0.45;1;0.45" dur="2.4s" repeatCount="indefinite"/>',
        f'      </path>',
        # Signal packet running along nominal line
        f'      <circle r="2.6" fill="{TEAL}">',
        f'        <animateMotion dur="5.2s" repeatCount="indefinite" path="M {cx-96} {cy+16} L {cx-58} {cy+16} L {cx-44} {cy+3} L {cx-20} {cy+3} L {cx-6} {cy+16} L {cx+96} {cy+16}"/>',
        f'      </circle>',
        # Fault sonar rings expanding from fracture node
        f'      <circle cx="{fx}" cy="{fy}" r="4" fill="none" stroke="{CRIMSON}" stroke-width="1.3">',
        f'        <animate attributeName="r" values="4;32;40" dur="3.6s" repeatCount="indefinite"/>',
        f'        <animate attributeName="opacity" values="0.9;0.18;0" dur="3.6s" repeatCount="indefinite"/>',
        f'      </circle>',
        f'      <circle cx="{fx}" cy="{fy}" r="4" fill="none" stroke="{AMBER}" stroke-width="1.1">',
        f'        <animate attributeName="r" values="4;26;36" dur="3.6s" begin="1.8s" repeatCount="indefinite"/>',
        f'        <animate attributeName="opacity" values="0.8;0.15;0" dur="3.6s" begin="1.8s" repeatCount="indefinite"/>',
        f'      </circle>',
        # Fracture diamond marker
        f'      <polygon points="{fx},{fy-6} {fx+6},{fy} {fx},{fy+6} {fx-6},{fy}" fill="{BG_DEEP}" stroke="{CRIMSON}" stroke-width="1.8"/>',
        f'      <circle cx="{fx}" cy="{fy}" r="2.2" fill="{AMBER}"/>',
        # Engraved internal labels
        f'      <text x="{cx}" y="{cy+48}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.8" letter-spacing="1.2" fill="{TEAL}">RINIT · PARSE · SHUTDOWN</text>',
        f'      <text x="{cx-30}" y="{cy-52}" font-family=\'{FONT_MONO}\' font-size="9" letter-spacing="1.2" fill="{CRIMSON}">Δ FAULT</text>',
        f'    </g>',
        # Balanced corner callout tags flanking the reticle (zero overlap with degree labels!)
        f'    <text x="738" y="106" font-family=\'{FONT_MONO}\' font-size="9.2" letter-spacing="1.3" fill="{INK_LABEL}">SYS // TRACE</text>',
        f'    <text x="738" y="120" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1" fill="{AMBER}">INVARIANT</text>',
        f'    <text x="1116" y="106" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9.2" letter-spacing="1.3" fill="{INK_LABEL}">LAYER 03</text>',
        f'    <text x="1116" y="120" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1" fill="{TEAL}">AUDITING</text>',
        f'    <text x="738" y="394" font-family=\'{FONT_MONO}\' font-size="9" letter-spacing="1.2" fill="{INK_LABEL}">FIG 0.1</text>',
        f'    <text x="738" y="407" font-family=\'{FONT_MONO}\' font-size="9" letter-spacing="1" fill="{INK_MUTED}">RETICLE</text>',
        f'    <text x="1116" y="394" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9" letter-spacing="1.2" fill="{INK_LABEL}">ROTATION</text>',
        f'    <text x="1116" y="407" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9" letter-spacing="1" fill="{INK_MUTED}">14S SWEEP</text>',
        f'  </g>',
    ]
    return svg_wrap(
        w,
        h,
        "Abdualhadi Khalifa — FAULT//LINE Research Observatory",
        "Darkroom precision optical instrument hero plate for cybersecurity researcher Abdualhadi Khalifa (@absholi7ly), featuring an animated concentric fault-line reticle and execution trace.",
        defs,
        "\n".join(body),
    )


# ---------------------------------------------------------------------------
# 2. COMPACT NAVIGATION KEY PLATES (228 x 46 each)
# ---------------------------------------------------------------------------
def build_nav_key(num: str, label: str, accent: str, uid: str) -> str:
    w, h = 228, 46
    defs = f'''    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#121822"/>
      <stop offset="100%" stop-color="#0B0F15"/>
    </linearGradient>'''
    body = f'''  <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="7" fill="url(#{uid}-bg)" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <rect x="0.8" y="12" width="3" height="22" rx="1.5" fill="{accent}" opacity="0.9"/>
  <text x="18" y="27.5" font-family='{FONT_MONO}' font-size="11.2" font-weight="600" letter-spacing="1.3" fill="{accent}">{esc(num)}</text>
  <line x1="46" y1="14" x2="46" y2="32" stroke="{RULE}" stroke-width="1"/>
  <text x="59" y="27.5" font-family='{FONT_MONO}' font-size="11.5" font-weight="600" letter-spacing="1.8" fill="{INK_PRIMARY}">{esc(label)}</text>
  <path d="M 204 19 L 210 23 L 204 27" fill="none" stroke="{INK_LABEL}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'''
    return svg_wrap(w, h, f"{num} {label}", f"Navigate to {label}", defs, body)


# ---------------------------------------------------------------------------
# 3. SECTION HEADER PLATES (1200 x 64)
# ---------------------------------------------------------------------------
def build_section_header(index: str, title: str, subtitle: str, accent: str, uid: str) -> str:
    w, h = 1200, 66
    defs = common_defs(uid, w, h)
    body = f'''  <rect x="0.8" y="4" width="{w-1.6}" height="{h-8}" rx="8" fill="url(#{uid}-bg)" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <rect x="0.8" y="16" width="3.2" height="{h-32}" rx="1.6" fill="{accent}" opacity="0.95"/>
  <line x1="22" y1="54" x2="1178" y2="54" stroke="{RULE_SOFT}" stroke-width="0.9"/>
  <line x1="22" y1="54" x2="250" y2="54" stroke="{accent}" stroke-width="1.6" opacity="0.85"/>
  <polygon points="24,33 31,26 38,33 31,40" fill="none" stroke="{accent}" stroke-width="1.4"/>
  <circle cx="31" cy="33" r="2.1" fill="{accent}"/>
  <text x="50" y="37" font-family='{FONT_MONO}' font-size="12" font-weight="700" letter-spacing="2.4" fill="{accent}">{esc(index)}</text>
  <line x1="94" y1="22" x2="94" y2="43" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <text x="110" y="39" font-family='{FONT_SANS}' font-size="20.5" font-weight="600" letter-spacing="3" fill="{INK_PRIMARY}">{esc(title)}</text>
  <text x="1174" y="37" text-anchor="end" font-family='{FONT_MONO}' font-size="10.8" letter-spacing="1.4" fill="{INK_MUTED}">{esc(subtitle)}</text>'''
    return svg_wrap(w, h, f"{index} {title}", subtitle, defs, body)


# ---------------------------------------------------------------------------
# 4. DISSECTION PIPELINE — Animated 5-Stage Research Flow (1200 x 268)
# ---------------------------------------------------------------------------
def build_pipeline() -> str:
    w, h = 1200, 268
    uid = "pipe"
    defs = common_defs(uid, w, h)

    stages = [
        ("01", "SURFACE", "Target Mapping", "Entrypoints, APIs,", "trust boundaries", TEAL),
        ("02", "ISOLATE", "Source & Patch Diff", "AST audit, binary/INI", "checks, commit deltas", INK_SECONDARY),
        ("03", "DISSECT", "Invariant Analysis", "Root cause, state", "corruption, auth logic", CRIMSON),
        ("04", "VERIFY", "Controlled PoC", "Reproducible local lab,", "minimal signal proof", AMBER),
        ("05", "ENGINEER", "Defensive Tooling", "Non-destructive scan,", "hardening guidance", TEAL),
    ]

    xs = [132, 366, 600, 834, 1068]
    bus_y = 104

    parts = [
        plate_frame(uid, w, h, grid_opacity=0.38, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <text x="54" y="42" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="2" fill="{INK_LABEL}">PROTOCOL  //  HOW AN INVESTIGATION MOVES FROM HYPOTHESIS TO MITIGATION</text>',
        f'    <text x="1146" y="42" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="10" letter-spacing="1.6" fill="{AMBER}">5-STAGE SIGNAL BUS</text>',
        f'    <line x1="54" y1="54" x2="1146" y2="54" stroke="{RULE}" stroke-width="0.9"/>',
        # Main precision bus line
        f'    <line x1="{xs[0]}" y1="{bus_y}" x2="{xs[-1]}" y2="{bus_y}" stroke="{BORDER_OUTER}" stroke-width="2"/>',
        f'    <line x1="{xs[0]}" y1="{bus_y}" x2="{xs[-1]}" y2="{bus_y}" stroke="{AMBER}" stroke-width="1" opacity="0.4" stroke-dasharray="6 8"/>',
        # Animated traveling signal packet (centered on Node 01 at t=0!)
        f'    <rect x="{xs[0]-26}" y="{bus_y-2}" width="52" height="4" rx="2" fill="url(#{uid}-amber-line)">',
        f'      <animateMotion dur="7.5s" repeatCount="indefinite" path="M 0 0 L {xs[-1]-xs[0]} 0"/>',
        f'    </rect>',
        f'    <circle cx="{xs[0]}" cy="{bus_y}" r="4.5" fill="{AMBER}">',
        f'      <animateMotion dur="7.5s" repeatCount="indefinite" path="M 0 0 L {xs[-1]-xs[0]} 0"/>',
        f'    </circle>',
    ]

    for i, (num, title, sub, l1, l2, col) in enumerate(stages):
        x = xs[i]
        delay = f"{i * 1.5:.1f}s"
        box_x = x - 98
        parts.append(
            f'    <rect x="{box_x}" y="138" width="196" height="100" rx="8" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>'
        )
        parts.append(
            f'    <line x1="{box_x+16}" y1="138" x2="{box_x+180}" y2="138" stroke="{col}" stroke-width="1.6" opacity="0.85"/>'
        )
        # Vertical stem connecting bus node to card
        parts.append(
            f'    <line x1="{x}" y1="{bus_y+18}" x2="{x}" y2="138" stroke="{BORDER_OUTER}" stroke-width="1.2"/>'
        )
        # Node diamond on bus
        parts.append(
            f'    <circle cx="{x}" cy="{bus_y}" r="22" fill="{BG_PLATE}" stroke="{BORDER_OUTER}" stroke-width="1.1"/>'
        )
        parts.append(
            f'    <circle cx="{x}" cy="{bus_y}" r="16" fill="{BG_PANEL}" stroke="{col}" stroke-width="1.4">'
            f'<animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="7.5s" begin="{delay}" repeatCount="indefinite"/></circle>'
        )
        parts.append(
            f'    <circle cx="{x}" cy="{bus_y}" r="16" fill="none" stroke="{col}" stroke-width="1.2" opacity="0">'
            f'<animate attributeName="r" values="16;28" dur="7.5s" begin="{delay}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;0.75;0;0" keyTimes="0;0.05;0.2;1" dur="7.5s" begin="{delay}" repeatCount="indefinite"/></circle>'
        )
        parts.append(
            f'    <text x="{x}" y="{bus_y+4.5}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="12" font-weight="700" fill="{col}">{num}</text>'
        )
        # Direction chevron between nodes
        if i < len(stages) - 1:
            mx = (xs[i] + xs[i + 1]) / 2
            parts.append(
                f'    <path d="M {mx-4} {bus_y-5} L {mx+4} {bus_y} L {mx-4} {bus_y+5}" fill="none" stroke="{INK_LABEL}" stroke-width="1.4"/>'
            )
        # Card text
        parts.append(
            f'    <text x="{x}" y="164" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="12.6" font-weight="700" letter-spacing="2" fill="{INK_PRIMARY}">{title}</text>'
        )
        parts.append(
            f'    <text x="{x}" y="184" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="10.2" letter-spacing="0.7" fill="{col}">{esc(sub)}</text>'
        )
        parts.append(
            f'    <line x1="{box_x+24}" y1="196" x2="{box_x+172}" y2="196" stroke="{RULE}" stroke-width="0.8"/>'
        )
        parts.append(
            f'    <text x="{x}" y="214" text-anchor="middle" font-family=\'{FONT_SANS}\' font-size="11.8" fill="{INK_MUTED}">{esc(l1)}</text>'
        )
        parts.append(
            f'    <text x="{x}" y="230" text-anchor="middle" font-family=\'{FONT_SANS}\' font-size="11.8" fill="{INK_MUTED}">{esc(l2)}</text>'
        )

    parts.append("  </g>")
    return svg_wrap(
        w,
        h,
        "Research Methodology — 5-Stage Signal Bus",
        "Animated five-stage vulnerability research pipeline moving from surface mapping and patch diffing through invariant analysis, controlled PoC verification, and defensive tooling.",
        defs,
        "\n".join(parts),
    )


# ---------------------------------------------------------------------------
# 5. FLAGSHIP CASE PLATE 01 — PHP2Shell Dual Artifact (1200 x 390)
# ---------------------------------------------------------------------------
def build_case_php2shell() -> str:
    w, h = 1200, 390
    uid = "p2s"
    defs = common_defs(uid, w, h) + f'''
    <marker id="{uid}-arr-red" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
      <path d="M 0 0 L 7 3.5 L 0 7 Z" fill="{CRIMSON}"/>
    </marker>
    <marker id="{uid}-arr-teal" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
      <path d="M 0 0 L 7 3.5 L 0 7 Z" fill="{TEAL}"/>
    </marker>
    <marker id="{uid}-arr-amber" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
      <path d="M 0 0 L 7 3.5 L 0 7 Z" fill="{AMBER}"/>
    </marker>'''

    body = [
        plate_frame(uid, w, h, grid_opacity=0.35, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <ellipse cx="930" cy="210" rx="220" ry="150" fill="url(#{uid}-teal-glow)" opacity="0.28"/>',
        f'    <ellipse cx="480" cy="195" rx="210" ry="120" fill="url(#{uid}-red-glow)" opacity="0.32"/>',
        # Header band
        f'    <text x="52" y="44" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="2" fill="{AMBER}">CASE 01  //  DUAL RELEASE — RESEARCH MONOGRAPH + DEFENSIVE AUDITOR</text>',
        tag_pill(978, 28, 170, "PUBLISHED · OCT 2026", TEAL, TEAL_DIM),
        f'    <line x1="52" y1="60" x2="1148" y2="60" stroke="{RULE}" stroke-width="0.9"/>',
        # Left title & summary column (strictly within x=52..440!)
        f'    <text x="52" y="96" font-family=\'{FONT_SANS}\' font-size="30" font-weight="700" letter-spacing="1" fill="{INK_PRIMARY}">PHP2Shell</text>',
        f'    <text x="52" y="121" font-family=\'{FONT_SANS}\' font-size="19.5" font-weight="400" letter-spacing="1.4" fill="{INK_SECONDARY}">Engine Analysis &amp; Auditor</text>',
        f'    <text x="52" y="143" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="0.8" fill="{CRIMSON}">CVE-2026-109618 · CVE-2026-109619</text>',
        f'    <text x="52" y="167" font-family=\'{FONT_SANS}\' font-size="12.6" fill="{INK_SECONDARY}">How OOM longjmp() bailouts leave request memory</text>',
        f'    <text x="52" y="185" font-family=\'{FONT_SANS}\' font-size="12.6" fill="{INK_SECONDARY}">uninitialized or persist stale global pointers across</text>',
        f'    <text x="52" y="203" font-family=\'{FONT_SANS}\' font-size="12.6" fill="{INK_SECONDARY}">reused PHP workers — paired with a passive scanner.</text>',
        # Artifact A pill block
        f'    <rect x="52" y="222" width="388" height="62" rx="6" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <line x1="52" y1="234" x2="52" y2="272" stroke="{CRIMSON}" stroke-width="2.5"/>',
        f'    <text x="68" y="244" font-family=\'{FONT_MONO}\' font-size="11.2" font-weight="700" letter-spacing="1" fill="{INK_PRIMARY}">01 · Deep Technical Report</text>',
        f'    <text x="68" y="263" font-family=\'{FONT_SANS}\' font-size="12.1" fill="{INK_MUTED}">12-section monograph · Zend patch diff · SAPI risk matrix</text>',
        f'    <text x="68" y="278" font-family=\'{FONT_SANS}\' font-size="11.6" fill="{INK_LABEL}">Docker lab (8.4.26 vs 8.4.27) · DFIR &amp; mitigations</text>',
        # Artifact B pill block
        f'    <rect x="52" y="294" width="388" height="62" rx="6" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <line x1="52" y1="306" x2="52" y2="344" stroke="{TEAL}" stroke-width="2.5"/>',
        f'    <text x="68" y="316" font-family=\'{FONT_MONO}\' font-size="11.2" font-weight="700" letter-spacing="1" fill="{INK_PRIMARY}">02 · Php2shell-Scanner (Python v1.0.0)</text>',
        f'    <text x="68" y="335" font-family=\'{FONT_SANS}\' font-size="12.1" fill="{INK_MUTED}">SOC / CERT / DevOps passive exposure &amp; INI auditor</text>',
        f'    <text x="68" y="350" font-family=\'{FONT_SANS}\' font-size="11.6" fill="{INK_LABEL}">Benign multipart check · --local-audit · JSON/CSV/MD</text>',
        # Right Schematic Panel: Engine Fault Flow Cutaway
        f'    <rect x="468" y="78" width="680" height="278" rx="8" fill="#080C12" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <text x="486" y="100" font-family=\'{FONT_MONO}\' font-size="10" letter-spacing="1.8" fill="{INK_LABEL}">FIG 1.1 — PHP WORKER REQUEST LIFECYCLE &amp; STALE-STATE PATH</text>',
        f'    <line x1="486" y1="108" x2="1130" y2="108" stroke="{RULE}" stroke-width="0.8"/>',
        # Stage boxes — Request N
        f'    <text x="486" y="132" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.5" fill="{INK_MUTED}">REQUEST N</text>',
        # RINIT
        f'    <rect x="486" y="144" width="110" height="44" rx="5" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <text x="541" y="164" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="11" font-weight="700" fill="{INK_PRIMARY}">RINIT</text>',
        f'    <text x="541" y="179" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.8" fill="{INK_LABEL}">heap setup</text>',
        # rfc1867 / session
        f'    <rect x="626" y="144" width="144" height="44" rx="5" fill="{BG_PANEL}" stroke="{AMBER}" stroke-width="1.2"/>',
        f'    <text x="698" y="164" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="10.4" font-weight="700" fill="{AMBER}">rfc1867 / session</text>',
        f'    <text x="698" y="179" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.8" fill="{INK_MUTED}">partial init window</text>',
        # OOM bailout fault node
        f'    <rect x="802" y="144" width="136" height="44" rx="5" fill="{CRIMSON_DIM}" stroke="{CRIMSON}" stroke-width="1.4"/>',
        f'    <text x="870" y="163" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="10.5" font-weight="700" fill="{INK_PRIMARY}">zend_bailout()</text>',
        f'    <text x="870" y="179" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.8" fill="{CRIMSON}">OOM longjmp()</text>',
        # RSHUTDOWN
        f'    <rect x="970" y="144" width="154" height="44" rx="5" fill="{BG_PANEL}" stroke="{CRIMSON}" stroke-width="1.1"/>',
        f'    <text x="1047" y="163" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="10.4" font-weight="700" fill="{INK_PRIMARY}">RSHUTDOWN</text>',
        f'    <text x="1047" y="179" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.8" fill="{CRIMSON}">CVE-2026-109618</text>',
        # Connecting arrows Req N
        f'    <line x1="596" y1="166" x2="622" y2="166" stroke="{INK_LABEL}" stroke-width="1.3" marker-end="url(#{uid}-arr-amber)"/>',
        f'    <line x1="770" y1="166" x2="798" y2="166" stroke="{AMBER}" stroke-width="1.4" marker-end="url(#{uid}-arr-red)"/>',
        f'    <line x1="938" y1="166" x2="966" y2="166" stroke="{CRIMSON}" stroke-width="1.4" marker-end="url(#{uid}-arr-red)"/>',
        # Animated fault pulse traveling across Request N
        f'    <circle r="3.4" fill="{CRIMSON}">',
        f'      <animateMotion dur="4.2s" repeatCount="indefinite" path="M 541 166 L 1047 166"/>',
        f'      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.9;1" dur="4.2s" repeatCount="indefinite"/>',
        f'    </circle>',
        # Dangling Global Pointer persistence arc -> Request N+1
        f'    <path d="M 870 188 L 870 226 L 560 226 L 560 252" fill="none" stroke="{CRIMSON}" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#{uid}-arr-red)">',
        f'      <animate attributeName="stroke-dashoffset" from="20" to="0" dur="1.4s" repeatCount="indefinite"/>',
        f'    </path>',
        f'    <rect x="646" y="214" width="166" height="22" rx="4" fill="#1A0F10" stroke="{CRIMSON}" stroke-width="0.9"/>',
        f'    <text x="729" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.2" letter-spacing="0.8" fill="{CRIMSON}">STALE EG / PS POINTER</text>',
        # Request N+1 reused worker
        f'    <text x="486" y="274" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.5" fill="{INK_MUTED}">REQUEST N+1</text>',
        f'    <rect x="486" y="256" width="168" height="48" rx="5" fill="{CRIMSON_DIM}" stroke="{CRIMSON}" stroke-width="1.2" opacity="0.92"/>',
        f'    <text x="570" y="276" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="10" font-weight="700" fill="{INK_PRIMARY}">DEREF DANGLING PTR</text>',
        f'    <text x="570" y="293" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.9" fill="{CRIMSON}">CVE-2026-109619 · UAF</text>',
        # Right bottom: SAPI Risk + Defensive Auditor Panel
        f'    <rect x="688" y="256" width="436" height="84" rx="6" fill="{BG_PANEL}" stroke="{TEAL}" stroke-opacity="0.5" stroke-width="1"/>',
        f'    <text x="706" y="276" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1.4" fill="{TEAL}">SAPI EXPOSURE &amp; DEFENSIVE AUDIT</text>',
        # Compact SAPI bar rows
        f'    <text x="706" y="298" font-family=\'{FONT_MONO}\' font-size="9.6" fill="{INK_SECONDARY}">mod_php / FrankenPHP</text>',
        f'    <rect x="866" y="289" width="174" height="8" rx="3" fill="#171E28"/>',
        f'    <rect x="866" y="289" width="162" height="8" rx="3" fill="{CRIMSON}"/>',
        f'    <text x="1052" y="297" font-family=\'{FONT_MONO}\' font-size="9" fill="{CRIMSON}">CRITICAL</text>',
        f'    <text x="706" y="317" font-family=\'{FONT_MONO}\' font-size="9.6" fill="{INK_SECONDARY}">PHP-FPM / LSAPI</text>',
        f'    <rect x="866" y="308" width="174" height="8" rx="3" fill="#171E28"/>',
        f'    <rect x="866" y="308" width="118" height="8" rx="3" fill="{AMBER}"/>',
        f'    <text x="1052" y="316" font-family=\'{FONT_MONO}\' font-size="9" fill="{AMBER}">HIGH</text>',
        f'    <text x="706" y="334" font-family=\'{FONT_MONO}\' font-size="9.2" fill="{TEAL}">✓ Zero exploit payloads · Non-destructive check</text>',
        # Fix tiny overlap of REQUEST N+1 label by moving it cleanly below box
        f'  </g>',
    ]
    # Replace the REQUEST N+1 text position cleanly
    out = "\n".join(body).replace(
        f'y="274" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.5" fill="{INK_MUTED}">REQUEST N+1',
        f'y="324" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.5" fill="{INK_MUTED}">REQUEST N+1 (SAME WORKER)',
    )
    return svg_wrap(
        w,
        h,
        "Case 01 — PHP2Shell Analysis & Defensive Scanner",
        "Architectural diagram of CVE-2026-109618 and CVE-2026-109619 showing PHP OOM longjmp bailout leaving uninitialized shutdown memory and stale cross-request pointers, paired with the non-destructive Php2shell-Scanner.",
        defs,
        out,
    )


# ---------------------------------------------------------------------------
# 6. CASE PLATE 02 — ZeroHuntAI AST / Taint Engine (1200 x 308)
# ---------------------------------------------------------------------------
def build_case_zerohunt() -> str:
    w, h = 1200, 322
    uid = "zha"
    defs = common_defs(uid, w, h)

    # AST nodes shifted cleanly below FIG 2.1 label (y: 132..246)
    nodes = [
        (556, 152, "SOURCE", "input()", TEAL, 25),
        (680, 134, "AST", "parse()", INK_SECONDARY, 22),
        (680, 212, "RULE", "yaml match", AMBER, 22),
        (824, 156, "FLOW", "taint prop", AMBER, 22),
        (824, 240, "DEPS", "config/env", INK_LABEL, 22),
        (966, 156, "SINK", "exec / sql", CRIMSON, 22),
        (966, 240, "SCORE", "heuristic*", AMBER, 22),
        (1088, 196, "OUT", "html/json", TEAL, 23),
    ]
    edges = [
        (0, 1, TEAL),
        (0, 2, AMBER),
        (1, 3, INK_SECONDARY),
        (2, 3, AMBER),
        (2, 4, INK_LABEL),
        (3, 5, CRIMSON),
        (3, 6, AMBER),
        (4, 6, INK_LABEL),
        (5, 7, CRIMSON),
        (6, 7, TEAL),
    ]

    edge_svg = []
    for a, b, col in edges:
        x1, y1 = nodes[a][0], nodes[a][1]
        x2, y2 = nodes[b][0], nodes[b][1]
        dash = ' stroke-dasharray="4 4"' if col == INK_LABEL else ""
        edge_svg.append(
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.4" opacity="0.72"{dash}/>'
        )

    # Animated taint packet from SOURCE -> AST -> FLOW -> SINK -> OUT
    taint_path = "M 556 152 L 680 134 L 824 156 L 966 156 L 1088 196"
    rule_path = "M 556 152 L 680 212 L 824 156 L 966 240 L 1088 196"

    node_svg = []
    for cx, cy, tag, sub, col, rad in nodes:
        fs = 8.4 if len(tag) >= 6 else 9.0
        node_svg.append(
            f'    <circle cx="{cx}" cy="{cy}" r="{rad}" fill="{BG_PLATE}" stroke="{col}" stroke-width="1.4"/>'
        )
        node_svg.append(
            f'    <text x="{cx}" y="{cy+3.2}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="{fs}" font-weight="700" fill="{col}">{tag}</text>'
        )
        node_svg.append(
            f'    <text x="{cx}" y="{cy+rad+14}" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9" fill="{INK_MUTED}">{esc(sub)}</text>'
        )

    body = [
        plate_frame(uid, w, h, grid_opacity=0.35, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <ellipse cx="940" cy="175" rx="200" ry="125" fill="url(#{uid}-amber-glow)" opacity="0.28"/>',
        f'    <text x="52" y="44" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="2" fill="{AMBER}">CASE 02  //  STATIC &amp; MULTI-MODULE SOURCE SECURITY SCANNER</text>',
        tag_pill(950, 28, 198, "ACTIVE PROTOTYPE · PYTHON", AMBER, AMBER_DIM),
        f'    <line x1="52" y1="60" x2="1148" y2="60" stroke="{RULE}" stroke-width="0.9"/>',
        # Left description
        f'    <text x="52" y="102" font-family=\'{FONT_SANS}\' font-size="30" font-weight="700" letter-spacing="1" fill="{INK_PRIMARY}">ZeroHuntAI</text>',
        f'    <text x="52" y="128" font-family=\'{FONT_MONO}\' font-size="11.2" letter-spacing="0.9" fill="{TEAL}">AST PARSING · YAML RULES · DATAFLOW · FLASK / CLI</text>',
        f'    <text x="52" y="160" font-family=\'{FONT_SANS}\' font-size="13.2" fill="{INK_SECONDARY}">Modular scanner ingesting local directories or GitHub</text>',
        f'    <text x="52" y="180" font-family=\'{FONT_SANS}\' font-size="13.2" fill="{INK_SECONDARY}">URLs to trace risky sinks, secrets, and data paths with</text>',
        f'    <text x="52" y="200" font-family=\'{FONT_SANS}\' font-size="13.2" fill="{INK_SECONDARY}">interactive HTML call-graph and JSON report output.</text>',
        # Transparency note
        f'    <rect x="52" y="224" width="402" height="66" rx="6" fill="{BG_PANEL}" stroke="{AMBER}" stroke-opacity="0.45" stroke-width="0.9"/>',
        f'    <text x="68" y="246" font-family=\'{FONT_MONO}\' font-size="9.6" font-weight="700" letter-spacing="1" fill="{AMBER}">IMPLEMENTATION NOTE</text>',
        f'    <text x="68" y="264" font-family=\'{FONT_SANS}\' font-size="11.4" fill="{INK_MUTED}">Core scanner, AST, YAML rules &amp; reporting are implemented.</text>',
        f'    <text x="68" y="280" font-family=\'{FONT_SANS}\' font-size="11.4" fill="{INK_LABEL}">*ai_model.py uses a rule-based placeholder awaiting LLM wiring.</text>',
        # Right AST/Taint canvas
        f'    <rect x="478" y="76" width="670" height="218" rx="8" fill="#080C12" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <text x="496" y="96" font-family=\'{FONT_MONO}\' font-size="9.6" letter-spacing="1.6" fill="{INK_LABEL}">FIG 2.1 — SOURCE-TO-SINK TAINT PROPAGATION GRAPH</text>',
        f'    <line x1="496" y1="104" x2="1130" y2="104" stroke="{RULE_SOFT}" stroke-width="0.8"/>',
        *edge_svg,
        f'    <circle r="4" fill="{CRIMSON}"><animateMotion dur="4.4s" repeatCount="indefinite" path="{taint_path}"/></circle>',
        f'    <circle r="3.2" fill="{AMBER}"><animateMotion dur="5.6s" begin="1.1s" repeatCount="indefinite" path="{rule_path}"/></circle>',
        *node_svg,
        f'  </g>',
    ]
    return svg_wrap(
        w,
        h,
        "Case 02 — ZeroHuntAI Source Vulnerability Scanner",
        "AST and taint-flow visualization for ZeroHuntAI, noting honestly that its AI risk scorer is currently a rule-based placeholder awaiting LLM integration.",
        defs,
        "\n".join(body),
    )


# ---------------------------------------------------------------------------
# 7. CASE PLATE 03 — Apache Tomcat Research Pair (1200 x 308)
# ---------------------------------------------------------------------------
def build_case_tomcat() -> str:
    w, h = 1200, 308
    uid = "tct"
    defs = common_defs(uid, w, h) + f'''
    <marker id="{uid}-arr-a" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
      <path d="M 0 0 L 7 3.5 L 0 7 Z" fill="{AMBER}"/>
    </marker>
    <marker id="{uid}-arr-r" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
      <path d="M 0 0 L 7 3.5 L 0 7 Z" fill="{CRIMSON}"/>
    </marker>'''

    body = [
        plate_frame(uid, w, h, grid_opacity=0.34, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <text x="52" y="44" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="2" fill="{AMBER}">CASE 03  //  APACHE TOMCAT VULNERABILITY &amp; DETECTION PAIR</text>',
        tag_pill(972, 28, 176, "PUBLISHED · MAR–APR 25", INK_SECONDARY, BG_PANEL),
        f'    <line x1="52" y1="60" x2="1148" y2="60" stroke="{RULE}" stroke-width="0.9"/>',
        # Split divider
        f'    <line x1="600" y1="78" x2="600" y2="278" stroke="{RULE}" stroke-width="1" stroke-dasharray="3 5"/>',
        # Left Half — CVE-2025-24813
        f'    <text x="52" y="96" font-family=\'{FONT_MONO}\' font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{CRIMSON}">CVE-2025-24813  ·  AUTOMATED POC</text>',
        f'    <text x="52" y="124" font-family=\'{FONT_SANS}\' font-size="22" font-weight="700" fill="{INK_PRIMARY}">Tomcat Session Deserialization</text>',
        f'    <text x="52" y="148" font-family=\'{FONT_SANS}\' font-size="13.1" fill="{INK_MUTED}">Tests HTTP PUT writability, uploads a serialized session payload,</text>',
        f'    <text x="52" y="166" font-family=\'{FONT_SANS}\' font-size="13.1" fill="{INK_MUTED}">triggers deserialization via GET /index.jsp, and cleans up temp files.</text>',
        # Mini schematic A
        f'    <rect x="52" y="186" width="516" height="90" rx="7" fill="#080C12" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <rect x="70" y="210" width="118" height="42" rx="4" fill="{BG_PANEL}" stroke="{AMBER}" stroke-width="1.1"/>',
        f'    <text x="129" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="10.2" font-weight="700" fill="{AMBER}">HTTP PUT</text>',
        f'    <text x="129" y="244" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" fill="{INK_MUTED}">payload.ser</text>',
        f'    <rect x="242" y="210" width="146" height="42" rx="4" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <text x="315" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.6" fill="{INK_PRIMARY}">/sessions/*.session</text>',
        f'    <text x="315" y="244" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" fill="{INK_LABEL}">HTTP 409 / writable</text>',
        f'    <rect x="442" y="210" width="108" height="42" rx="4" fill="{CRIMSON_DIM}" stroke="{CRIMSON}" stroke-width="1.2"/>',
        f'    <text x="496" y="229" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="9.8" font-weight="700" fill="{INK_PRIMARY}">DESERIALIZE</text>',
        f'    <text x="496" y="244" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.6" fill="{CRIMSON}">GET trigger</text>',
        f'    <line x1="188" y1="231" x2="238" y2="231" stroke="{AMBER}" stroke-width="1.4" marker-end="url(#{uid}-arr-a)"/>',
        f'    <line x1="388" y1="231" x2="438" y2="231" stroke="{CRIMSON}" stroke-width="1.4" marker-end="url(#{uid}-arr-r)"/>',
        f'    <circle r="3.2" fill="{AMBER}"><animateMotion dur="3.6s" repeatCount="indefinite" path="M 188 231 L 438 231"/></circle>',
        # Right Half — CVE-2025-31650 TomcatKiller
        f'    <text x="632" y="96" font-family=\'{FONT_MONO}\' font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{AMBER}">CVE-2025-31650  ·  DETECTION TOOL</text>',
        f'    <text x="632" y="124" font-family=\'{FONT_SANS}\' font-size="22" font-weight="700" fill="{INK_PRIMARY}">TomcatKiller (HTTP/2 Leak)</text>',
        f'    <text x="632" y="148" font-family=\'{FONT_SANS}\' font-size="13.1" fill="{INK_MUTED}">Python detector targeting Apache Tomcat 10.1.10–10.1.39 for</text>',
        f'    <text x="632" y="166" font-family=\'{FONT_SANS}\' font-size="13.1" fill="{INK_MUTED}">invalid HTTP/2 priority-header memory leak DoS conditions.</text>',
        # Mini schematic B: Animated Heap Pressure Gauge
        f'    <rect x="632" y="186" width="516" height="90" rx="7" fill="#080C12" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <text x="652" y="210" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.2" fill="{INK_LABEL}">HTTP/2 INVALID PRIORITY FRAMES</text>',
        # Animated frames
        f'    <rect x="652" y="220" width="46" height="18" rx="3" fill="{AMBER_DIM}" stroke="{AMBER}" stroke-width="1"/>',
        f'    <text x="675" y="232.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.2" fill="{AMBER}">PRI#1</text>',
        f'    <rect x="706" y="220" width="46" height="18" rx="3" fill="{AMBER_DIM}" stroke="{AMBER}" stroke-width="1"/>',
        f'    <text x="729" y="232.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.2" fill="{AMBER}">PRI#2</text>',
        f'    <rect x="760" y="220" width="46" height="18" rx="3" fill="{CRIMSON_DIM}" stroke="{CRIMSON}" stroke-width="1"/>',
        f'    <text x="783" y="232.5" text-anchor="middle" font-family=\'{FONT_MONO}\' font-size="8.2" fill="{CRIMSON}">PRI#N</text>',
        f'    <line x1="814" y1="229" x2="862" y2="229" stroke="{CRIMSON}" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#{uid}-arr-r)"/>',
        # JVM heap meter
        f'    <text x="876" y="210" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.2" fill="{INK_SECONDARY}">JVM HEAP PRESSURE</text>',
        f'    <rect x="876" y="220" width="248" height="18" rx="4" fill="#131923" stroke="{BORDER_OUTER}" stroke-width="1"/>',
        f'    <rect x="878" y="222" width="140" height="14" rx="3" fill="{AMBER}">',
        f'      <animate attributeName="width" values="64;182;234;182;64" dur="6.2s" repeatCount="indefinite"/>',
        f'      <animate attributeName="fill" values="{AMBER};{AMBER};{CRIMSON};{AMBER};{AMBER}" dur="6.2s" repeatCount="indefinite"/>',
        f'    </rect>',
        f'    <text x="876" y="258" font-family=\'{FONT_MONO}\' font-size="9.2" fill="{CRIMSON}">→ OutOfMemoryError threshold</text>',
        f'  </g>',
    ]
    return svg_wrap(
        w,
        h,
        "Case 03 — Apache Tomcat Research Pair",
        "Split technical schematic showing CVE-2025-24813 session upload deserialization PoC and CVE-2025-31650 TomcatKiller HTTP/2 memory-leak detector.",
        defs,
        "\n".join(body),
    )


# ---------------------------------------------------------------------------
# 8. CASE PLATE 04 — 4-Quadrant Web & Utility Engineering Suite (1200 x 320)
# ---------------------------------------------------------------------------
def build_case_web_suite() -> str:
    w, h = 1200, 320
    uid = "wbs"
    defs = common_defs(uid, w, h)

    cards = [
        (
            "CVE-2026-32475 · POC",
            "Elementor Pro",
            "Upload Loop Desync",
            "Empty UPLOAD_ERR_NO_FILE part",
            "bypasses validation() while",
            "process_field() moves .php.",
            "Credit: Tin Pham / Patchstack",
            CRIMSON,
            "loop",
        ),
        (
            "CVE-2026-19598 · POC",
            "Pods WordPress",
            "Auth Check Continuation",
            "Async aiohttp PoC testing",
            "non-terminating pods_error()",
            "via admin-ajax.php (<= 3.3.9).",
            "Credit: Wordfence Threat Intel",
            CRIMSON,
            "gate",
        ),
        (
            "PYTHON TOOL · SEP 2024",
            "MetaInjector",
            "Metadata Payload Lab",
            "Injects Base64 / URL-encoded",
            "security test payloads into",
            "JPEG, PNG & SVG metadata.",
            "Pillow · piexif · ElementTree",
            AMBER,
            "meta",
        ),
        (
            "PYTHON TOOL · MAY 2024",
            "403Ruaad",
            "Access-Control Prober",
            "Evaluates 403 bypasses via",
            "path encoding, verb swaps,",
            "headers & response diffing.",
            "URL / Dot / Header / Method",
            TEAL,
            "lock",
        ),
    ]

    def glyph(kind: str, x: float, y: float, col: str) -> str:
        if kind == "loop":
            return f'''    <rect x="{x}" y="{y}" width="36" height="10" rx="2" fill="none" stroke="{TEAL}" stroke-width="1.2"/>
    <rect x="{x}" y="{y+16}" width="36" height="10" rx="2" fill="none" stroke="{col}" stroke-width="1.3"/>
    <path d="M {x+40} {y+5} L {x+46} {y+5} M {x+40} {y+21} L {x+52} {y+21}" stroke="{col}" stroke-width="1.4"/>
    <circle cx="{x+54}" cy="{y+21}" r="3" fill="{col}"/>'''
        if kind == "gate":
            return f'''    <rect x="{x}" y="{y+2}" width="18" height="22" rx="2" fill="none" stroke="{col}" stroke-width="1.3"/>
    <line x1="{x+9}" y1="{y+8}" x2="{x+9}" y2="{y+18}" stroke="{col}" stroke-width="1.4"/>
    <path d="M {x+20} {y+13} L {x+52} {y+13}" stroke="{col}" stroke-width="1.4" stroke-dasharray="4 3"/>
    <polygon points="{x+52},{y+9} {x+60},{y+13} {x+52},{y+17}" fill="{col}"/>'''
        if kind == "meta":
            return f'''    <rect x="{x}" y="{y+1}" width="34" height="24" rx="2" fill="none" stroke="{INK_SECONDARY}" stroke-width="1.2"/>
    <rect x="{x+6}" y="{y+7}" width="22" height="12" rx="1" fill="{AMBER_DIM}" stroke="{col}" stroke-width="1.1"/>
    <line x1="{x+38}" y1="{y+13}" x2="{x+56}" y2="{y+13}" stroke="{col}" stroke-width="1.3"/>
    <circle cx="{x+56}" cy="{y+13}" r="2.8" fill="{col}"/>'''
        return f'''    <rect x="{x}" y="{y+2}" width="24" height="22" rx="2" fill="none" stroke="{INK_SECONDARY}" stroke-width="1.2"/>
    <text x="{x+12}" y="{y+16.5}" text-anchor="middle" font-family='{FONT_MONO}' font-size="8.2" font-weight="700" fill="{CRIMSON}">403</text>
    <path d="M {x+26} {y+13} C {x+36} {y-2}, {x+44} {y+28}, {x+58} {y+13}" fill="none" stroke="{col}" stroke-width="1.4"/>
    <circle cx="{x+58}" cy="{y+13}" r="2.8" fill="{col}"/>'''

    body = [
        plate_frame(uid, w, h, grid_opacity=0.32, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <text x="52" y="44" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="2" fill="{AMBER}">CASE 04  //  WEB APPLICATION EXPLOIT RESEARCH &amp; SECURITY UTILITIES</text>',
        tag_pill(978, 28, 170, "4 SELECTED MODULES", TEAL, TEAL_DIM),
        f'    <line x1="52" y1="60" x2="1148" y2="60" stroke="{RULE}" stroke-width="0.9"/>',
    ]

    cw = 262
    gap = 16
    start_x = 52
    for i, (meta, title, sub, l1, l2, l3, foot, col, gkind) in enumerate(cards):
        cx = start_x + i * (cw + gap)
        body.extend(
            [
                f'    <rect x="{cx}" y="78" width="{cw}" height="214" rx="8" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
                f'    <line x1="{cx+16}" y1="78" x2="{cx+cw-16}" y2="78" stroke="{col}" stroke-width="2" opacity="0.88"/>',
                glyph(gkind, cx + 20, 98, col),
                f'    <text x="{cx+20}" y="148" font-family=\'{FONT_MONO}\' font-size="9.2" letter-spacing="1.2" fill="{col}">{esc(meta)}</text>',
                f'    <text x="{cx+20}" y="176" font-family=\'{FONT_SANS}\' font-size="21" font-weight="700" fill="{INK_PRIMARY}">{esc(title)}</text>',
                f'    <text x="{cx+20}" y="195" font-family=\'{FONT_MONO}\' font-size="10" fill="{INK_SECONDARY}">{esc(sub)}</text>',
                f'    <line x1="{cx+20}" y1="208" x2="{cx+cw-20}" y2="208" stroke="{RULE}" stroke-width="0.8"/>',
                f'    <text x="{cx+20}" y="227" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_MUTED}">{esc(l1)}</text>',
                f'    <text x="{cx+20}" y="244" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_MUTED}">{esc(l2)}</text>',
                f'    <text x="{cx+20}" y="261" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_MUTED}">{esc(l3)}</text>',
                f'    <text x="{cx+20}" y="281" font-family=\'{FONT_MONO}\' font-size="8.9" fill="{INK_LABEL}">{esc(foot)}</text>',
            ]
        )

    body.append("  </g>")
    return svg_wrap(
        w,
        h,
        "Case 04 — Web Application Research & Utility Suite",
        "Four-panel showcase of Elementor Pro CVE-2026-32475 PoC, Pods CVE-2026-19598 PoC, MetaInjector metadata testing tool, and 403Ruaad access-control bypass prober, with external discovery credits preserved.",
        defs,
        "\n".join(body),
    )


# ---------------------------------------------------------------------------
# 9. SERVICES CAPABILITY CHARTER MATRIX (1200 x 430)
# ---------------------------------------------------------------------------
def build_services_matrix() -> str:
    w, h = 1200, 456
    uid = "svc"
    defs = common_defs(uid, w, h)

    services = [
        (
            "S-01",
            "Vulnerability Research",
            "Root-cause dissection, patch diffing,",
            "engine & protocol invariant mapping,",
            "and reproducible technical reports.",
            "REF · PHP2Shell · jsPDF · mod_ssl",
            CRIMSON,
        ),
        (
            "S-02",
            "Web App Security Assessment",
            "Authorized review of file uploads,",
            "auth/session logic, access controls,",
            "and filter or WAF bypass vectors.",
            "REF · Elementor · Pods · 403Ruaad",
            AMBER,
        ),
        (
            "S-03",
            "Exploit & PoC Development",
            "Controlled lab reproductions and PoC",
            "engineering to validate real impact",
            "inside strictly scoped environments.",
            "REF · Tomcat · Ivanti · Node.js",
            CRIMSON,
        ),
        (
            "S-04",
            "Python Security Tooling",
            "Custom CLI scanners, multi-threaded",
            "exposure auditors, proxy-aware probes,",
            "and JSON / CSV / Markdown exports.",
            "REF · Php2shell-Scanner · MetaInjector",
            TEAL,
        ),
        (
            "S-05",
            "Automation & Code Auditing",
            "AST and YAML rule-based source scans,",
            "local binary & INI configuration",
            "checks, and triage automation helpers.",
            "REF · ZeroHuntAI · --local-audit",
            TEAL,
        ),
        (
            "S-06",
            "Technical Advisory & Labs",
            "Engineering briefings, SAPI exposure",
            "matrices, isolated Docker test labs,",
            "and prioritized remediation plans.",
            "REF · 12-section report · DFIR guide",
            AMBER,
        ),
    ]

    body = [
        plate_frame(uid, w, h, grid_opacity=0.35, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <text x="52" y="44" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="2" fill="{AMBER}">CAPABILITY CHARTER  //  SERVICES GROUNDED IN DEMONSTRATED WORK</text>',
        tag_pill(938, 28, 210, "AUTHORIZED SCOPE ONLY", TEAL, TEAL_DIM),
        f'    <line x1="52" y1="60" x2="1148" y2="60" stroke="{RULE}" stroke-width="0.9"/>',
    ]

    cw = 352
    ch = 162
    gx = 20
    gy = 20
    sx = 52
    sy = 80
    for idx, (code, title, l1, l2, l3, ev, col) in enumerate(services):
        r = idx // 3
        c = idx % 3
        x = sx + c * (cw + gx)
        y = sy + r * (ch + gy)
        body.extend(
            [
                f'    <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{BG_PANEL}" stroke="{BORDER_OUTER}" stroke-width="1"/>',
                f'    <line x1="{x}" y1="{y+18}" x2="{x}" y2="{y+ch-18}" stroke="{col}" stroke-width="2.2" opacity="0.88"/>',
                f'    <text x="{x+22}" y="{y+27}" font-family=\'{FONT_MONO}\' font-size="10.2" font-weight="700" letter-spacing="1.6" fill="{col}">{code}</text>',
                f'    <circle cx="{x+cw-22}" cy="{y+23}" r="3" fill="{col}" opacity="0.75"/>',
                f'    <text x="{x+22}" y="{y+53}" font-family=\'{FONT_SANS}\' font-size="15.8" font-weight="700" fill="{INK_PRIMARY}">{esc(title)}</text>',
                f'    <text x="{x+22}" y="{y+78}" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">{esc(l1)}</text>',
                f'    <text x="{x+22}" y="{y+96}" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">{esc(l2)}</text>',
                f'    <text x="{x+22}" y="{y+114}" font-family=\'{FONT_SANS}\' font-size="12.2" fill="{INK_SECONDARY}">{esc(l3)}</text>',
                f'    <line x1="{x+22}" y1="{y+129}" x2="{x+cw-22}" y2="{y+129}" stroke="{RULE}" stroke-width="0.8"/>',
                f'    <text x="{x+22}" y="{y+147}" font-family=\'{FONT_MONO}\' font-size="9.4" fill="{INK_LABEL}">{esc(ev)}</text>',
            ]
        )

    body.append("  </g>")
    return svg_wrap(
        w,
        h,
        "Services Capability Charter",
        "Six professional cybersecurity services grounded directly in Abdualhadi Khalifa's public research and Python tooling repositories.",
        defs,
        "\n".join(body),
    )


# ---------------------------------------------------------------------------
# 10. CHANNEL SIGN-OFF FOOTER PLATE (1200 x 198)
# ---------------------------------------------------------------------------
def build_footer() -> str:
    w, h = 1200, 198
    uid = "ftr"
    defs = common_defs(uid, w, h)

    # Subtle animated carrier waveform across right side
    wave_d = "M 690 98 " + " ".join(
        f"L {690 + i*14} {98 + math.sin(i*0.62)*14 * (1 - abs(i-15)/18):.1f}"
        for i in range(32)
    )
    body = [
        plate_frame(uid, w, h, grid_opacity=0.32, ticks=True),
        f'  <g clip-path="url(#{uid}-clip)">',
        f'    <ellipse cx="910" cy="98" rx="220" ry="70" fill="url(#{uid}-teal-glow)" opacity="0.25"/>',
        ak_monogram(56, 62, 1.38, uid),
        f'    <text x="148" y="84" font-family=\'{FONT_MONO}\' font-size="10.4" letter-spacing="2.2" fill="{TEAL}">DIRECT CHANNEL  //  RESEARCH &amp; AUTHORIZED ENGAGEMENTS</text>',
        f'    <text x="148" y="114" font-family=\'{FONT_SANS}\' font-size="24" font-weight="600" letter-spacing="1.2" fill="{INK_PRIMARY}">abdualhadi.khalifa96@gmail.com</text>',
        f'    <text x="148" y="138" font-family=\'{FONT_MONO}\' font-size="10.6" letter-spacing="1.2" fill="{INK_MUTED}">ABDUALHADI KHALIFA  ·  @ABSHOLI7LY  ·  LIBYA</text>',
        # Live waveform oscilloscope
        f'    <line x1="686" y1="98" x2="1144" y2="98" stroke="{RULE}" stroke-width="1"/>',
        f'    <path d="{wave_d}" fill="none" stroke="{TEAL}" stroke-width="1.5" opacity="0.8"/>',
        f'    <circle r="3.2" fill="{AMBER}">',
        f'      <animateMotion dur="5s" repeatCount="indefinite" path="{wave_d}"/>',
        f'    </circle>',
        f'    <text x="1144" y="68" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9.5" letter-spacing="1.6" fill="{INK_LABEL}">CHANNEL // OPEN</text>',
        f'    <text x="1144" y="138" text-anchor="end" font-family=\'{FONT_MONO}\' font-size="9.2" letter-spacing="1.2" fill="{INK_LABEL}">AUTHORIZED RESEARCH · INDEPENDENT LAB</text>',
        f'  </g>',
    ]
    return svg_wrap(
        w,
        h,
        "Direct Contact Channel — Abdualhadi Khalifa",
        "Sign-off plate showing direct email contact, AK monogram crest, and animated carrier waveform.",
        defs,
        "\n".join(body),
    )


# ---------------------------------------------------------------------------
# 11. MINIMAL MONOCHROME CHANNEL KEY CHIPS (158 x 38)
# ---------------------------------------------------------------------------
def build_channel_chip(label: str, accent: str, uid: str) -> str:
    w, h = 166, 38
    defs = f'''    <linearGradient id="{uid}-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#111722"/>
      <stop offset="100%" stop-color="#0B0F15"/>
    </linearGradient>'''
    fs = 9.5 if len(label) > 11 else 10.6
    ls = 0.8 if len(label) > 11 else 1.4
    body = f'''  <rect x="0.8" y="0.8" width="{w-1.6}" height="{h-1.6}" rx="6" fill="url(#{uid}-bg)" stroke="{BORDER_OUTER}" stroke-width="1"/>
  <circle cx="17" cy="19" r="2.8" fill="{accent}" opacity="0.9"/>
  <text x="29" y="22.8" font-family='{FONT_MONO}' font-size="{fs}" font-weight="600" letter-spacing="{ls}" fill="{INK_PRIMARY}">{esc(label)}</text>'''
    return svg_wrap(w, h, label, f"Open {label}", defs, body)


# ---------------------------------------------------------------------------
# Generate All Assets
# ---------------------------------------------------------------------------
def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    LINKS_DIR.mkdir(parents=True, exist_ok=True)

    outputs = {
        ASSETS / "hero-observatory.svg": build_hero(),
        ASSETS / "nav-01-observatory.svg": build_nav_key("01", "PROTOCOL", AMBER, "n1"),
        ASSETS / "nav-02-research.svg": build_nav_key("02", "RESEARCH", CRIMSON, "n2"),
        ASSETS / "nav-03-services.svg": build_nav_key("03", "SERVICES", TEAL, "n3"),
        ASSETS / "nav-04-archive.svg": build_nav_key("04", "ARCHIVE", INK_SECONDARY, "n4"),
        ASSETS / "nav-05-contact.svg": build_nav_key("05", "CHANNEL", AMBER, "n5"),
        ASSETS / "section-protocol.svg": build_section_header(
            "01", "FAULT//LINE PROTOCOL", "RESEARCH WORKFLOW & METHOD", AMBER, "sp"
        ),
        ASSETS / "section-research.svg": build_section_header(
            "02", "SELECTED RESEARCH", "MONOGRAPHS · POCS · TOOLS", CRIMSON, "sr"
        ),
        ASSETS / "section-services.svg": build_section_header(
            "03", "ENGAGEMENTS & SERVICES", "AUTHORIZED CAPABILITIES", TEAL, "ss"
        ),
        ASSETS / "section-archive.svg": build_section_header(
            "04", "DOSSIER VAULT", "EXPANDABLE INDEX · 2024–2026", INK_SECONDARY, "sa"
        ),
        ASSETS / "section-channel.svg": build_section_header(
            "05", "OPEN CHANNEL", "DIRECT CORRESPONDENCE", AMBER, "sc"
        ),
        ASSETS / "dissection-pipeline.svg": build_pipeline(),
        ASSETS / "case-php2shell.svg": build_case_php2shell(),
        ASSETS / "case-zerohunt.svg": build_case_zerohunt(),
        ASSETS / "case-tomcat.svg": build_case_tomcat(),
        ASSETS / "case-web-suite.svg": build_case_web_suite(),
        ASSETS / "services-matrix.svg": build_services_matrix(),
        ASSETS / "channel-footer.svg": build_footer(),
        LINKS_DIR / "email.svg": build_channel_chip("EMAIL", AMBER, "ce"),
        LINKS_DIR / "x.svg": build_channel_chip("X / TWITTER", INK_SECONDARY, "cx"),
        LINKS_DIR / "linkedin.svg": build_channel_chip("LINKEDIN", TEAL, "cl"),
        LINKS_DIR / "medium.svg": build_channel_chip("MEDIUM", INK_SECONDARY, "cm"),
        LINKS_DIR / "stackoverflow.svg": build_channel_chip("STACK OVERFLOW", AMBER, "cs"),
        LINKS_DIR / "instagram.svg": build_channel_chip("INSTAGRAM", INK_SECONDARY, "ci"),
        LINKS_DIR / "facebook.svg": build_channel_chip("FACEBOOK", INK_LABEL, "cf"),
    }

    total_bytes = 0
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        sz = len(content.encode("utf-8"))
        total_bytes += sz
        print(f"wrote {path.relative_to(ROOT)} ({sz:,} B)")
    print(f"Total: {len(outputs)} SVGs, {total_bytes:,} bytes")


if __name__ == "__main__":
    main()
