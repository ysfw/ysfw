"""Generate all Cyberpunk 2077 in-game HUD SVGs for ysfw/ysfw (Yellow + Crimson v10)."""

from pathlib import Path
from cyber_icons import render_cyber_icon, render_project_icon
from cp_theme import (
    BORDER_GOLD,
    BORDER_GOLD_DIM,
    BORDER_QUIET,
    BORDER_RED,
    BORDER_SUBTLE,
    CYAN,
    EASE_OUT_CUBIC,
    RED,
    RED_BARCODE,
    RED_DARK,
    SILVER,
    SURFACE,
    SURFACE_DEEP,
    SURFACE_SLOT,
    TEXT_BODY,
    TEXT_DARK,
    TEXT_DARK_SUB,
    TEXT_DIM,
    TEXT_MAIN,
    TEXT_MUTED,
    YELLOW,
    YELLOW_DARK,
    YELLOW_DIM,
    YELLOW_SOFT,
    barcode_svg,
    card_enter_css,
    chamfer,
    esc,
    hazard_stripes,
    scanline_defs,
    svg_wrap,
    tabbed_panel_path,
)

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)


def write_svg(name: str, content: str) -> None:
    (ASSETS_DIR / name).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. Hero + Bio Dossier (880 x 236) — Yellow Slab + Crimson Tactical Accents
# ---------------------------------------------------------------------------
def build_hero() -> str:
    w, h = 880, 248

    ysfw_path = (
        "M 0 0 L 14 0 L 25 22 L 36 0 L 50 0 L 31 33 L 31 54 L 19 54 L 19 33 Z "
        "M 68 0 L 112 0 L 108 11 L 73 11 L 73 21.5 L 105 21.5 L 112 28.5 L 112 47 "
        "L 105 54 L 60 54 L 64 43 L 100 43 L 100 32.5 L 68 32.5 L 61 25.5 L 61 7 Z "
        "M 131 0 L 173 0 L 167 11 L 137 11 L 137 22 L 163 22 L 157 33 "
        "L 137 33 L 137 54 L 125 54 L 125 6 Z "
        "M 184 0 L 197 0 L 205 36 L 214 13 L 225 13 L 234 36 L 242 0 L 255 0 "
        "L 241 54 L 229 54 L 219.5 30 L 210 54 L 198 54 Z"
    )

    bio_rows = [
        ("EDU", YELLOW, "Junior CSE undergrad", "always chasing the next upgrade"),
        ("FILM", YELLOW_SOFT, "Cinephile", "scanning for the next great film or series"),
        ("OS", CYAN, "Ubuntu daily driver", "terminal-first, penguins run the grid"),
        ("DEV", RED, "Full-Stack loadout", "leveling up web, APIs & systems"),
    ]
    bio_svg = []
    for idx, (tag, col, lead, detail) in enumerate(bio_rows):
        ry = 64 + idx * 34
        bio_svg.append(
            f'<g class="bio-row bio-r{idx}">'
            f'<path d="{chamfer(362, ry - 14, 44, 20, cut=4, corners=("br",))}" '
            f'fill="{SURFACE_SLOT}" stroke="{BORDER_QUIET}" stroke-width="1"/>'
            f'<rect x="362" y="{ry - 14}" width="2.5" height="20" fill="{col}"/>'
            f'<text x="385" y="{ry - 0.5}" text-anchor="middle" class="mono" font-size="9.5" '
            f'font-weight="700" letter-spacing="0.8" fill="{col}">{tag}</text>'
            f'<text x="418" y="{ry - 0.5}" class="mono" font-size="11.2" letter-spacing="0.15">'
            f'<tspan font-weight="700" fill="{TEXT_MAIN}">{esc(lead)}</tspan>'
            f'<tspan fill="{RED}"> // </tspan>'
            f'<tspan fill="{TEXT_BODY}">{esc(detail)}</tspan>'
            f"</text>"
            f"</g>"
        )

    # Cyber Yellow RAM blocks + 2 Relic Crimson overdrive blocks (11/14 active)
    ram_blocks = []
    ram_delays = []
    for i in range(14):
        rx = 362 + i * 16
        fill = YELLOW if i < 9 else (RED if i < 11 else SURFACE_SLOT)
        cls_attr = f' class="ram-in ram-{i}"' if i < 11 else ""
        ram_blocks.append(
            f'<polygon{cls_attr} points="{rx + 3},213 {rx + 14},213 {rx + 11},221 {rx},221" fill="{fill}"/>'
        )
        if i < 11:
            ram_delays.append(f".ram-{i} {{ animation-delay: {0.64 + i * 0.05:.2f}s; }}")

    defs = f"""
    {scanline_defs("heroScan", 0.024)}
    <clipPath id="rightClip">
      <path d="{tabbed_panel_path(340, 2, 538, 244, tab_w=172, tab_h=22, cut=16)}"/>
    </clipPath>
    """

    style = f"""
    {card_enter_css(".hero-plate", delay_s=0.0, duration_ms=650, offset_y=6)}
    .hero-right {{ animation-delay: 0.14s; }}

    .id-row {{
      animation: rowEnter 560ms {EASE_OUT_CUBIC} both;
    }}
    .id-r0 {{ animation-delay: 0.18s; }}
    .id-r1 {{ animation-delay: 0.30s; }}
    .id-r2 {{ animation-delay: 0.42s; }}
    .id-r3 {{ animation-delay: 0.54s; }}
    .id-r4 {{ animation-delay: 0.66s; }}

    .bio-row {{
      animation: rowEnter 560ms {EASE_OUT_CUBIC} both;
    }}
    .bio-r0 {{ animation-delay: 0.26s; }}
    .bio-r1 {{ animation-delay: 0.38s; }}
    .bio-r2 {{ animation-delay: 0.50s; }}
    .bio-r3 {{ animation-delay: 0.62s; }}
    @keyframes rowEnter {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    .ram-in {{
      animation: ramBoot 380ms {EASE_OUT_CUBIC} both;
    }}
    @keyframes ramBoot {{
      from {{ opacity: 0; transform: translateX(-6px); }}
      to {{ opacity: 1; transform: translateX(0); }}
    }}
    {chr(10).join(ram_delays)}

    .pulse {{ animation: netPulse 3.6s ease-in-out infinite; }}
    @keyframes netPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}

    .glitch-edge {{ animation: edgeShift 9s steps(2, start) infinite; }}
    @keyframes edgeShift {{
      0%, 93%, 100% {{ transform: translate(2.5px, 1.5px); opacity: 0.4; }}
      94.5% {{ transform: translate(5.5px, -1px); opacity: 0.9; }}
      96% {{ transform: translate(-2px, 1.5px); opacity: 0.65; }}
      97.5% {{ transform: translate(2.5px, 1.5px); opacity: 0.4; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .id-row, .bio-row, .ram-in {{ animation: cardEnterFade 260ms ease both; transform: none; }}
      .pulse {{ animation: none !important; opacity: 1 !important; }}
      .glitch-edge {{ animation: none !important; transform: translate(2.5px, 1.5px) !important; opacity: 0.4 !important; }}
    }}
    """

    body = f"""
  <!-- LEFT PLATE: Solid Cyber Yellow Identity Slab -->
  <g class="hero-plate">
  <path d="{chamfer(2, 2, 326, 244, cut=24, corners=('br',))}" fill="{YELLOW}"/>
  <rect x="20" y="18" width="8" height="8" fill="{RED}"/>
  <text x="34" y="25.5" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{TEXT_DARK}">
    MERC_ID // NC-ALEX-2023
  </text>
  <line x1="20" y1="34" x2="308" y2="34" stroke="{TEXT_DARK}" stroke-width="1" opacity="0.25"/>

  <!-- Slanted YSFW Logotype + Rare Cyan Glitch Edge (outer group keeps SVG skew/translate intact) -->
  <g class="id-row id-r0">
    <g transform="translate(24, 52) skewX(-8)">
      <path class="glitch-edge" d="{ysfw_path}" fill="{CYAN}"/>
      <path d="{ysfw_path}" fill="{TEXT_DARK}"/>
    </g>
  </g>

  <g class="id-row id-r1">
    <rect x="20" y="124" width="28" height="4" fill="{RED}"/>
    <text x="56" y="131" class="sans" font-size="16" font-weight="800" letter-spacing="2" fill="{TEXT_DARK}">
      YOUSEF WALID
    </text>
  </g>
  <g class="id-row id-r2">
    <text x="20" y="151" class="mono" font-size="10.5" font-weight="700" letter-spacing="0.4" fill="{TEXT_DARK_SUB}">
      CSE STUDENT @ FOE · ALEXANDRIA
    </text>
  </g>

  <!-- Official ECPC Finalist Rank Stamp -->
  <g class="id-row id-r3">
    <path d="{chamfer(20, 161, 134, 22, cut=6, corners=('br',))}" fill="{TEXT_DARK}"/>
    <rect x="20" y="161" width="3.5" height="22" fill="{RED}"/>
    <polygon points="33,168.5 36.5,172 33,175.5 29.5,172" fill="{YELLOW}"/>
    <text x="43" y="175.5" class="mono" font-size="9.5" font-weight="800" letter-spacing="1.2" fill="{YELLOW}">
      ECPC FINALIST
    </text>
  </g>

  <g class="id-row id-r4">
    <line x1="20" y1="193" x2="300" y2="193" stroke="{TEXT_DARK}" stroke-width="1" opacity="0.25"/>
    {barcode_svg(20, 201, 22, color=TEXT_DARK, seed="YSFW")}
    <text x="20" y="235" class="mono" font-size="8.5" font-weight="700" letter-spacing="1.2" fill="{TEXT_DARK_SUB}">
      VER 20.77 // FULL-STACK · SYSTEMS
    </text>
    <text x="288" y="218" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{TEXT_DARK}">@ysfw</text>
  </g>
  </g>

  <!-- RIGHT PLATE: Matte Obsidian Bio Dossier + Yellow Tab + Crimson Tactical Accents -->
  <g class="hero-plate hero-right">
  <path d="{tabbed_panel_path(340, 2, 538, 244, tab_w=172, tab_h=22, cut=16)}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <g clip-path="url(#rightClip)">
    <rect x="340" y="2" width="538" height="244" fill="url(#heroScan)"/>
    <polygon points="340,2 512,2 534,24 340,24" fill="{YELLOW}"/>
    <!-- Crisp crimson trailing diagonal accent along tab edge -->
    <polygon points="509,2 514,2 536,24 531,24" fill="{RED}"/>
    <line x1="340" y1="24" x2="878" y2="24" stroke="{BORDER_RED}" stroke-width="1"/>
  </g>
  <rect x="352" y="9" width="5" height="9" fill="{RED}"/>
  <text x="364" y="17" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.4" fill="{TEXT_DARK}">
    DOSSIER // BIO
  </text>
  <circle class="pulse" cx="764" cy="13" r="3.5" fill="{RED}"/>
  <text x="774" y="16.5" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{YELLOW_SOFT}">
    NET // ONLINE
  </text>
  <path d="M 862 24 L 878 24 L 878 38" fill="none" stroke="{RED}" stroke-width="1.6"/>

  {''.join(bio_svg)}

  <line x1="362" y1="200" x2="854" y2="200" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  {''.join(ram_blocks)}
  <text x="854" y="220" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.1" fill="{TEXT_MUTED}">
    RAM <tspan fill="{RED}" font-weight="700">11/14</tspan> · ALEXANDRIA, EG
  </text>
  </g>
    """
    return svg_wrap(w, h, body, "YSFW // Yousef Walid Cyberpunk 2077 Merc Dossier", defs=defs, style=style)


# ---------------------------------------------------------------------------
# 2. Cyberware Schematic (880 x 286) — Yellow Rails + Crimson Indices & Signals
# ---------------------------------------------------------------------------
def build_cyberware() -> str:
    w, h = 880, 286

    langs = ["C", "C++", "Python", "Java", "TypeScript", "JavaScript", "HTML", "CSS", "R"]
    lang_slots = []
    col_w = 182
    gap_x = 13
    slot_h = 35
    gap_y = 9
    for idx, name in enumerate(langs):
        r, c = divmod(idx, 3)
        sx = 286 + c * (col_w + gap_x)
        sy = 58 + r * (slot_h + gap_y)
        lang_slots.append(
            f'<g class="slot-in" style="animation-delay: {0.20 + idx * 0.055:.3f}s;">'
            f'<path d="{chamfer(sx, sy, col_w, slot_h, cut=6, corners=("br",))}" '
            f'fill="{SURFACE_SLOT}" stroke="{BORDER_QUIET}" stroke-width="1"/>'
            f'<rect x="{sx}" y="{sy + 6}" width="2.5" height="{slot_h - 12}" fill="{YELLOW}"/>'
            f'<path d="{chamfer(sx + 8, sy + 4.5, 26, 26, cut=4, corners=("tl", "br"))}" '
            f'fill="{SURFACE_DEEP}" stroke="{BORDER_SUBTLE}" stroke-width="0.9"/>'
            + render_cyber_icon(name, sx + 11, sy + 7.5, size=20)
            + f'<text x="{sx + 42}" y="{sy + 21.5}" class="mono" font-size="11.5" font-weight="600" fill="{TEXT_MAIN}">{esc(name)}</text>'
            + f'<text x="{sx + col_w - 10}" y="{sy + 21}" text-anchor="end" class="mono" font-size="8.5" font-weight="700" fill="{RED}">0{idx + 1}</text>'
            + "</g>"
        )

    frameworks = ["Angular", "Spring", "Git", "Postman", "Figma"]
    fw_slots = []
    fw_w = 106
    fw_gap = 10.5
    fw_h = 58
    for idx, name in enumerate(frameworks):
        sx = 286 + idx * (fw_w + fw_gap)
        sy = 212
        fw_slots.append(
            f'<g class="slot-in" style="animation-delay: {0.54 + idx * 0.065:.3f}s;">'
            f'<path d="{chamfer(sx, sy, fw_w, fw_h, cut=7, corners=("br",))}" '
            f'fill="{SURFACE_SLOT}" stroke="{BORDER_QUIET}" stroke-width="1"/>'
            f'<rect x="{sx:g}" y="{sy}" width="28" height="2" fill="{YELLOW}"/>'
            f'<text x="{sx + fw_w - 7:g}" y="{sy + 12}" text-anchor="end" class="mono" font-size="7.5" font-weight="700" fill="{RED}">F0{idx + 1}</text>'
            f'<path d="{chamfer(sx + 38, sy + 8, 30, 30, cut=4, corners=("tl", "br"))}" '
            f'fill="{SURFACE_DEEP}" stroke="{BORDER_SUBTLE}" stroke-width="0.9"/>'
            + render_cyber_icon(name, sx + 41.5, sy + 11.5, size=23)
            + f'<text x="{sx + fw_w / 2:g}" y="{sy + 52}" text-anchor="middle" class="mono" font-size="10.5" font-weight="600" fill="{TEXT_MAIN}">{esc(name)}</text>'
            + "</g>"
        )

    dbs = [
        ("PostgreSQL", "SQL"),
        ("MySQL", "SQL"),
        ("SQLite", "EMBED"),
    ]
    db_slots = []
    for idx, (name, tag) in enumerate(dbs):
        dy = 164 + idx * 37
        db_slots.append(
            f'<g class="slot-in" style="animation-delay: {0.28 + idx * 0.08:.3f}s;">'
            f'<path d="{chamfer(22, dy, 236, 31, cut=5, corners=("br",))}" fill="{SURFACE_SLOT}" stroke="{BORDER_QUIET}" stroke-width="1"/>'
            f'<rect x="22" y="{dy + 6}" width="2.5" height="19" fill="{YELLOW}"/>'
            f'<path d="{chamfer(30, dy + 3.5, 24, 24, cut=3.5, corners=("tl", "br"))}" fill="{SURFACE_DEEP}" stroke="{BORDER_SUBTLE}" stroke-width="0.9"/>'
            + render_cyber_icon(name, 32.5, dy + 6, size=19)
            + f'<text x="63" y="{dy + 19.5}" class="mono" font-size="11.2" font-weight="600" fill="{TEXT_MAIN}">{esc(name)}</text>'
            + f'<text x="246" y="{dy + 19}" text-anchor="end" class="mono" font-size="8.5" font-weight="700" fill="{RED}">{tag}</text>'
            + "</g>"
        )

    style = (
        card_enter_css(".card-enter", delay_s=0.08, duration_ms=650, offset_y=6)
        + "\n"
        + card_enter_css(
            ".slot-in",
            delay_s=0.20,
            duration_ms=520,
            offset_y=6,
            start_scale=0.97,
            keyframe_name="slotEnter",
        )
    )

    body = f"""
  <g class="card-enter">
  <path d="{tabbed_panel_path(2, 2, w - 4, h - 4, tab_w=204, tab_h=22, cut=16)}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <polygon points="2,2 206,2 228,24 2,24" fill="{YELLOW}"/>
  <polygon points="203,2 208,2 230,24 225,24" fill="{RED}"/>
  <line x1="2" y1="24" x2="{w - 2}" y2="24" stroke="{BORDER_RED}" stroke-width="1"/>
  <rect x="14" y="9" width="5" height="9" fill="{RED}"/>
  <text x="26" y="17" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.4" fill="{TEXT_DARK}">
    01 // CYBERWARE
  </text>
  <text x="862" y="16.5" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.2" fill="{TEXT_MUTED}">
    TECH ARSENAL · <tspan fill="{YELLOW_SOFT}">18 CUSTOM MODULES</tspan>
  </text>
  <path d="M 862 24 L 878 24 L 878 38" fill="none" stroke="{RED}" stroke-width="1.6"/>

  <!-- LEFT COLUMN: Warm-Gold Active Ubuntu Cyberdeck + Crimson Core Signal -->
  <text x="22" y="48" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{YELLOW_SOFT}">
    OPERATING SYSTEM // DECK
  </text>
  <path d="{chamfer(22, 58, 236, 76, cut=10, corners=('br',))}"
        fill="{YELLOW_DARK}" stroke="{BORDER_GOLD}" stroke-width="1.15"/>
  <rect x="22" y="58" width="3" height="76" fill="{YELLOW}"/>
  <path d="{chamfer(33, 72, 48, 48, cut=7, corners=('tl', 'br'))}"
        fill="{SURFACE_DEEP}" stroke="{BORDER_GOLD}" stroke-width="1"/>
  {render_cyber_icon("Ubuntu", 38, 77, size=38)}
  <text x="92" y="88" class="sans" font-size="15" font-weight="700" fill="{TEXT_MAIN}">Ubuntu Linux</text>
  <text x="92" y="105" class="mono" font-size="9.2" letter-spacing="0.5" fill="{TEXT_BODY}">DAILY DRIVER · BASH / APT</text>
  <rect x="92" y="114" width="6" height="6" fill="{RED}"/>
  <text x="103" y="120.5" class="mono" font-size="8.5" letter-spacing="0.9" fill="{YELLOW_SOFT}">CORE // ACTIVE</text>

  <text x="22" y="154" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{YELLOW_SOFT}">
    DATABASES // STORAGE
  </text>
  {''.join(db_slots)}

  <!-- Vertical Schematic Divider with Crimson Bus Node -->
  <line x1="272" y1="42" x2="272" y2="270" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="271" y="96" width="2.5" height="14" fill="{RED}"/>

  <!-- RIGHT COLUMN: Languages + Frameworks & Tools -->
  <text x="286" y="48" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{YELLOW_SOFT}">
    PROGRAMMING LANGUAGES
  </text>
  {''.join(lang_slots)}

  <text x="286" y="201" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{YELLOW_SOFT}">
    FRAMEWORKS &amp; TOOLS
  </text>
  {''.join(fw_slots)}
  </g>
    """
    return svg_wrap(w, h, body, "Cyberware — 18 Custom Cyberpunk Tech Modules", style=style)


# ---------------------------------------------------------------------------
# 2B. Featured Projects — 02 // GIGS (Yellow Rails + Crimson Brackets & Arrows)
# ---------------------------------------------------------------------------
PROJECTS = [
    {
        "file": "p-jaryn.svg",
        "repo": "Jaryn",
        "code": "GIG-01",
        "title": "Jaryn",
        "line1": "Full-stack web email application built to",
        "line2": "simulate core mail workflows &amp; design patterns.",
        "lang": "Java",
        "icon": "Jaryn",
        "tags": ["SPRING BOOT", "OOP"],
        "delay": 0.08,
    },
    {
        "file": "p-edos.svg",
        "repo": "EDOS",
        "code": "GIG-02",
        "title": "EDOS",
        "line1": "Real-time emergency dispatch optimization",
        "line2": "platform with a live admin map dashboard.",
        "lang": "TypeScript",
        "icon": "EDOS",
        "tags": ["FULL-STACK", "LIVE MAPS"],
        "delay": 0.16,
    },
    {
        "file": "p-agarly.svg",
        "repo": "Agarly",
        "code": "GIG-03",
        "title": "Agarly",
        "line1": "Local community asset-rental platform built",
        "line2": "around interactive map-based discovery.",
        "lang": "TypeScript",
        "icon": "Agarly",
        "tags": ["PLATFORM", "GEO-MAP"],
        "delay": 0.24,
    },
    {
        "file": "p-db-suite.svg",
        "repo": "DB-Suite",
        "code": "GIG-04",
        "title": "DB-Suite",
        "line1": "Flask toolkit for ER diagram generation,",
        "line2": "ER-to-relational mapping &amp; relational algebra.",
        "lang": "Python",
        "icon": "DB-Suite",
        "tags": ["FLASK", "DATABASES"],
        "delay": 0.32,
    },
    {
        "file": "p-handy.svg",
        "repo": "Handy",
        "code": "GIG-05",
        "title": "Handy",
        "line1": "Trust-first home-services marketplace with live",
        "line2": "worker bids &amp; completion-based payment flow.",
        "lang": "Angular / Flask",
        "icon": "Handy",
        "tags": ["FULL-STACK", "MARKETPLACE"],
        "delay": 0.40,
    },
    {
        "file": "p-huffman.svg",
        "repo": "DSA",
        "slug": "ysfw/DSA/Huffman",
        "code": "GIG-06",
        "title": "Huffman",
        "line1": "Canonical n-byte Huffman compression CLI with",
        "line2": "custom bitstream I/O, benchmarked against 7-Zip.",
        "lang": "Java",
        "icon": "Huffman",
        "tags": ["COMPRESSION", "CANONICAL"],
        "delay": 0.48,
    },
    {
        "file": "p-hide-and-seek.svg",
        "repo": "Hide-and-Seek",
        "code": "GIG-07",
        "title": "Hide & Seek",
        "line1": "Hide-and-seek game where AI picks optimal moves",
        "line2": "via probability, game theory &amp; linear programming.",
        "lang": "Java",
        "icon": "Hide-and-Seek",
        "tags": ["GAME THEORY", "LP"],
        "delay": 0.56,
    },
    {
        "file": "p-dsa.svg",
        "repo": "DSA",
        "code": "GIG-08",
        "title": "DSA",
        "line1": "Data structures &amp; algorithms lab suite covering",
        "line2": "trees, graphs, complexity &amp; core implementations.",
        "lang": "Jupyter / Python",
        "icon": "DSA",
        "tags": ["ALGORITHMS", "STRUCTURES"],
        "delay": 0.64,
    },
    {
        "file": "p-numerical-solver.svg",
        "repo": "Numerical-Methods-Solver",
        "code": "GIG-09",
        "title": "Numerical Solver",
        "line1": "Linear systems (Gauss, LU, Jacobi, Seidel) &amp;",
        "line2": "root-finding toolkit with step traces &amp; plots.",
        "lang": "Python",
        "icon": "Numerical-Methods-Solver",
        "tags": ["NUMERICAL", "PLOTTING"],
        "delay": 0.72,
    },
    {
        "file": "p-pintos.svg",
        "repo": "PintOS",
        "code": "GIG-10",
        "title": "PintOS",
        "line1": "Operating system kernel implementation for",
        "line2": "CSEx61 — threads, scheduling &amp; systems.",
        "lang": "C / OS",
        "icon": "PintOS",
        "tags": ["KERNEL", "CSEX61"],
        "delay": 0.80,
    },
    {
        "file": "p-csed-vault.svg",
        "repo": "CSED_Vault",
        "code": "GIG-11",
        "title": "CSED_Vault",
        "line1": "Department resource hub for student links, notes",
        "line2": "&amp; advice organized by subject &amp; chapter.",
        "lang": "TypeScript",
        "icon": "CSED_Vault",
        "tags": ["ANGULAR", "SUPABASE"],
        "delay": 0.88,
    },
    {
        "file": "p-sorto.svg",
        "repo": "SortO",
        "code": "GIG-12",
        "title": "SortO",
        "line1": "Interactive JavaFX sorting algorithm visualizer",
        "line2": "engineered for hands-on DSA exploration.",
        "lang": "Java",
        "icon": "SortO",
        "tags": ["JAVAFX", "VISUALIZER"],
        "delay": 0.96,
    },
    {
        "file": "p-chessy.svg",
        "repo": "Chessy",
        "code": "GIG-13",
        "title": "Chessy",
        "line1": "CLI chess engine &amp; interface featuring move",
        "line2": "validation, game-state checks &amp; FEN save/load.",
        "lang": "C++",
        "icon": "Chessy",
        "tags": ["ENGINE", "CLI · FEN"],
        "delay": 1.04,
    },
    {
        "file": "p-sfg.svg",
        "repo": "SFG",
        "code": "GIG-14",
        "title": "SFG",
        "line1": "JavaFX Signal Flow Graph solver &amp; visualizer",
        "line2": "computing transfer gain via Mason's Formula.",
        "lang": "Java",
        "icon": "SFG",
        "tags": ["MASON GAIN", "GRAPHS"],
        "delay": 1.12,
    },
    {
        "file": "p-saul.svg",
        "repo": "Saul",
        "code": "GIG-15",
        "title": "Saul",
        "line1": "Smart Study Advisor built across multiple",
        "line2": "paradigms with Prolog, React Native &amp; Gemini.",
        "lang": "Prolog / RN",
        "icon": "Saul",
        "tags": ["AI ADVISOR", "MULTI-PARADIGM"],
        "delay": 1.20,
    },
    {
        "file": "p-connect-4.svg",
        "repo": "Connect-4",
        "code": "GIG-16",
        "title": "Connect-4",
        "line1": "3D Connect 4 AI using K-ply Alpha-Beta Minimax",
        "line2": "with a live search-tree inspector &amp; Three.js board.",
        "lang": "Python / JS",
        "icon": "Connect-4",
        "tags": ["MINIMAX", "THREE.JS"],
        "delay": 1.28,
    },
]


def build_gigs_header() -> str:
    w, h = 880, 28
    style = card_enter_css(".card-enter", delay_s=0.10, duration_ms=620, offset_y=2)
    body = f"""
  <g class="card-enter">
  <polygon points="2,2 192,2 214,24 2,24" fill="{YELLOW}"/>
  <polygon points="189,2 194,2 216,24 211,24" fill="{RED}"/>
  <path d="M 2 24 L 2 2 L 192 2 L 214 24 L 878 24" fill="none" stroke="{BORDER_RED}" stroke-width="1.2"/>
  <rect x="14" y="9" width="5" height="9" fill="{RED}"/>
  <text x="26" y="17" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.4" fill="{TEXT_DARK}">
    02 // GIGS
  </text>
  <text x="862" y="16.5" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.2" fill="{TEXT_MUTED}">
    DEPLOYED PROJECTS · <tspan fill="{YELLOW_SOFT}">16 PUBLIC</tspan> · <tspan fill="{RED}">02 REDACTED</tspan>
  </text>
  <rect x="862" y="23" width="16" height="2" fill="{RED}"/>
  </g>
    """
    return svg_wrap(w, h, body, "02 // Gigs — Featured Projects", style=style)


def build_project_card(proj: dict) -> str:
    """Clickable Cyberpunk 2077 Fixer Gig card (434 x 136). Yellow rail + Crimson tactical ticks."""
    w, h = 434, 136
    delay = proj["delay"]

    tag_svg = []
    rx = 416.0
    for tag in reversed(proj["tags"]):
        tw = max(58.0, len(tag) * 6.5 + 16.0)
        rx -= tw
        tag_svg.append(
            f'<path d="{chamfer(rx, 102, tw, 20, cut=4, corners=("br",))}" '
            f'fill="{SURFACE_SLOT}" stroke="{BORDER_GOLD_DIM}" stroke-width="1"/>'
            f'<text x="{rx + tw / 2:g}" y="115" text-anchor="middle" class="mono" font-size="8.6" '
            f'font-weight="600" letter-spacing="0.8" fill="{YELLOW_DIM}">{esc(tag)}</text>'
        )
        rx -= 7.0

    style = card_enter_css(".gig-card", delay_s=delay, duration_ms=650, offset_y=5)

    body = f"""
  <g class="gig-card">
    <path d="{chamfer(2, 2, w - 4, h - 4, cut=14, corners=('br',))}"
          fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
    <!-- Yellow primary rail + Relic Crimson top-right bracket -->
    <rect x="2" y="2" width="3" height="38" fill="{YELLOW}"/>
    <path d="M {w - 14} 2 L {w - 2} 2 L {w - 2} 14" fill="none" stroke="{RED}" stroke-width="1.6"/>

    <!-- Bespoke 34x34 Project Emblem Socket -->
    <path d="{chamfer(16, 12, 34, 34, cut=5, corners=('tl', 'br'))}"
          fill="{SURFACE_DEEP}" stroke="{BORDER_QUIET}" stroke-width="1"/>
    {render_project_icon(proj["icon"], 20, 16, size=26)}

    <text x="60" y="24" class="mono" font-size="8.8" font-weight="700" letter-spacing="1.2" fill="{YELLOW_SOFT}">
      {esc(proj["code"])} <tspan fill="{RED}">//</tspan> <tspan fill="{SILVER}">{esc(proj["lang"]).upper()}</tspan>
    </text>
    <text x="60" y="43" class="sans" font-size="16" font-weight="700" letter-spacing="0.2" fill="{TEXT_MAIN}">
      {esc(proj["title"])}
    </text>

    <!-- Relic Crimson launch arrow -->
    <g transform="translate(402, 16)" fill="none" stroke="{RED}" stroke-width="1.6" stroke-linecap="square">
      <path d="M 2 11 L 11 2 M 4 2 L 11 2 L 11 9"/>
    </g>

    <line x1="16" y1="54" x2="416" y2="54" stroke="{BORDER_SUBTLE}" stroke-width="1"/>

    <text x="16" y="74" class="sans" font-size="12.2" fill="{TEXT_BODY}">{proj["line1"]}</text>
    <text x="16" y="92" class="sans" font-size="12.2" fill="{TEXT_BODY}">{proj["line2"]}</text>

    <rect x="16" y="109" width="5" height="5" fill="{RED}"/>
    <text x="27" y="115.5" class="mono" font-size="9" letter-spacing="0.8" fill="{TEXT_MUTED}">
      {esc(proj.get("slug", f"ysfw/{proj['repo']}"))}
    </text>
    {''.join(tag_svg)}
  </g>
    """
    return svg_wrap(w, h, body, f"Project: {proj['title']} — {proj['lang']}", style=style)


REDACTED_PROJECTS = [
    {
        "file": "p-redacted-1.svg",
        "code": "GIG-17",
        "clearance": "CLEARANCE // LVL-05",
        "icon": "REDACTED_1",
        "line1_prefix": "Private build — ",
        "bar1_x": 106,
        "bar1_w": 174,
        "line1_suffix": " active.",
        "line2": "Repository encrypted pending public deployment.",
        "tags": ["CLASSIFIED", "IN DEV"],
        "delay": 1.36,
    },
    {
        "file": "p-redacted-2.svg",
        "code": "GIG-18",
        "clearance": "CLEARANCE // BLACKWALL",
        "icon": "REDACTED_2",
        "owner": "ACM-Alexandria",
        "slug_bar_x": 122,
        "line1_prefix": "Stealth system — ",
        "bar1_x": 120,
        "bar1_w": 158,
        "line1_suffix": " locked.",
        "line2": "Source code restricted until official release.",
        "tags": ["REDACTED", "PRIVATE"],
        "delay": 1.44,
    },
]


def build_redacted_card(item: dict) -> str:
    """Cyberpunk 2077 Classified / Redacted Gig card (434 x 136, non-clickable)."""
    w, h = 434, 136
    delay = item["delay"]

    tag_svg = []
    rx = 416.0
    for tag in reversed(item["tags"]):
        tw = max(58.0, len(tag) * 6.5 + 16.0)
        rx -= tw
        tag_svg.append(
            f'<path d="{chamfer(rx, 102, tw, 20, cut=4, corners=("br",))}" '
            f'fill="{RED_DARK}" stroke="{BORDER_RED}" stroke-width="1"/>'
            f'<text x="{rx + tw / 2:g}" y="115" text-anchor="middle" class="mono" font-size="8.6" '
            f'font-weight="700" letter-spacing="0.8" fill="{RED}">{esc(tag)}</text>'
        )
        rx -= 7.0

    # Subtle diagonal restricted-zone hatch texture
    defs = f"""
    <pattern id="redHatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="12" stroke="{RED}" stroke-width="1" opacity="0.06"/>
    </pattern>
    <clipPath id="redCardClip">
      <path d="{chamfer(2, 2, w - 4, h - 4, cut=14, corners=('br',))}"/>
    </clipPath>
    """

    style = card_enter_css(".gig-card", delay_s=delay, duration_ms=650, offset_y=5)

    bx = item["bar1_x"]
    bw = item["bar1_w"]

    body = f"""
  <g class="gig-card">
    <g clip-path="url(#redCardClip)">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="{SURFACE}"/>
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="url(#redHatch)"/>
    </g>
    <path d="{chamfer(2, 2, w - 4, h - 4, cut=14, corners=('br',))}"
          fill="none" stroke="{BORDER_RED}" stroke-width="1.2"/>
    <!-- Crimson restricted left rail + Yellow top-right alert bracket -->
    <rect x="2" y="2" width="3" height="38" fill="{RED}"/>
    <path d="M {w - 14} 2 L {w - 2} 2 L {w - 2} 14" fill="none" stroke="{RED}" stroke-width="1.6"/>

    <!-- Bespoke Redacted Emblem Socket -->
    <path d="{chamfer(16, 12, 34, 34, cut=5, corners=('tl', 'br'))}"
          fill="{SURFACE_DEEP}" stroke="{BORDER_RED}" stroke-width="1"/>
    {render_project_icon(item["icon"], 20, 16, size=26)}

    <text x="60" y="24" class="mono" font-size="8.8" font-weight="700" letter-spacing="1.2" fill="{RED}">
      {esc(item["code"])} <tspan fill="{TEXT_DIM}">//</tspan> <tspan fill="{YELLOW_SOFT}">{esc(item["clearance"])}</tspan>
    </text>

    <!-- Redacted Title Bar + Clean [REDACTED] Stamp -->
    <rect x="60" y="30" width="112" height="14" fill="#1e1520" stroke="{BORDER_RED}" stroke-width="0.9"/>
    <rect x="60" y="30" width="4" height="14" fill="{RED}"/>
    <text x="118" y="40.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.6" fill="{TEXT_MAIN}">
      REDACTED
    </text>
    <rect x="178" y="34" width="38" height="6" fill="{BORDER_QUIET}"/>

    <!-- Top-right mini padlock glyph (signals non-public/locked repo) -->
    <g transform="translate(402, 16)" fill="none" stroke="{RED}" stroke-width="1.4" stroke-linecap="square">
      <path d="M 3 6 V 4 C 3 2.5 8 2.5 8 4 V 6"/>
      <rect x="1.5" y="6" width="8" height="6.5" fill="{RED_DARK}"/>
    </g>

    <line x1="16" y1="54" x2="416" y2="54" stroke="{BORDER_SUBTLE}" stroke-width="1"/>

    <!-- Description Line 1 with crisp inline redaction bar -->
    <text x="16" y="74" class="sans" font-size="12.2" fill="{TEXT_BODY}">{esc(item["line1_prefix"])}</text>
    <rect x="{bx}" y="64" width="{bw}" height="12" fill="#1e1520" stroke="{BORDER_RED}" stroke-width="0.8"/>
    <rect x="{bx}" y="64" width="3" height="12" fill="{YELLOW}"/>
    <text x="{bx + bw / 2:g}" y="73" text-anchor="middle" class="mono" font-size="8" letter-spacing="1.4" fill="{TEXT_MUTED}">DATA ENCRYPTED</text>
    <text x="{bx + bw + 5}" y="74" class="sans" font-size="12.2" fill="{TEXT_BODY}">{esc(item["line1_suffix"])}</text>

    <!-- Description Line 2 -->
    <text x="16" y="92" class="sans" font-size="12.2" fill="{TEXT_MUTED}">{esc(item["line2"])}</text>

    <!-- Footer Slug Redacted + Tags -->
    <rect x="16" y="109" width="5" height="5" fill="{RED}"/>
    <text x="27" y="115.5" class="mono" font-size="9" letter-spacing="0.8" fill="{TEXT_MUTED}">{esc(item.get("owner", "ysfw"))}/</text>
    <rect x="{item.get('slug_bar_x', 59)}" y="108" width="56" height="8" fill="{BORDER_QUIET}"/>
    {''.join(tag_svg)}
  </g>
    """
    return svg_wrap(w, h, body, f"{item['code']} — Redacted Private Project", defs=defs, style=style)


# ---------------------------------------------------------------------------
# 3. Contact Strips (285 x 54) — Crimson Rail + Yellow Icon + Crimson Arrow
# ---------------------------------------------------------------------------
CONTACTS = [
    (
        "linkedin.svg", "LINKEDIN", "/in/yousefwalid", 0.24,
        '<rect x="2" y="2" width="14" height="14" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<circle cx="6.2" cy="6.2" r="1" fill="currentColor"/>'
        '<line x1="6.2" y1="8.8" x2="6.2" y2="13" stroke="currentColor" stroke-width="1.6"/>'
        '<path d="M 9.4 13 L 9.4 9.8 C 9.4 8.6 12.2 8.5 12.2 10 L 12.2 13" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    ),
    (
        "discord.svg", "DISCORD", "ysfw", 0.36,
        '<path d="M 3.8 5.5 C 6 4.2 12 4.2 14.2 5.5 L 15.8 12.5 C 13.8 14 11.8 14 11.2 13.1 L 10.5 12 C 9.6 12.3 8.4 12.3 7.5 12 L 6.8 13.1 C 6.2 14 4.2 14 2.2 12.5 Z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/>'
        '<circle cx="6.8" cy="9.2" r="1.1" fill="currentColor"/>'
        '<circle cx="11.2" cy="9.2" r="1.1" fill="currentColor"/>',
    ),
    (
        "email.svg", "EMAIL", "yousefwalid772@gmail.com", 0.48,
        '<rect x="1.8" y="3.5" width="14.4" height="11" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M 2.2 4.4 L 9 9.8 L 15.8 4.4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
    ),
]


def build_contact(label: str, sub: str, icon: str, delay_s: float = 0.0) -> str:
    w, h = 285, 54
    style = card_enter_css(".card-enter", delay_s=delay_s, duration_ms=620, offset_y=2)
    body = f"""
  <g class="card-enter">
  <path d="{chamfer(2, 2, w - 4, h - 4, cut=10, corners=('br',))}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <rect x="2" y="2" width="3" height="24" fill="{RED}"/>
  <path d="{chamfer(16, 11, 32, 32, cut=5, corners=('br',))}" fill="{SURFACE_DEEP}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <g transform="translate(23, 18)" color="{YELLOW}">{icon}</g>
  <text x="58" y="24" class="mono" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="{TEXT_MAIN}">{esc(label)}</text>
  <text x="58" y="40" class="mono" font-size="9.5" fill="{TEXT_MUTED}">{esc(sub)}</text>
  <g transform="translate(256, 20)" fill="none" stroke="{RED}" stroke-width="1.5" stroke-linecap="square">
    <path d="M 2 10 L 10 2 M 4 2 L 10 2 L 10 8"/>
  </g>
  </g>
    """
    return svg_wrap(w, h, body, f"Connect — {label}", style=style)


# ---------------------------------------------------------------------------
# 4. Razor-Thin EOF // 2077 Footer Strip (880 x 64) — v8 Copy + Red Barcode!
# ---------------------------------------------------------------------------
def build_footer() -> str:
    w, h = 880, 64
    style = (
        card_enter_css(".card-enter", delay_s=0.40, duration_ms=650, offset_y=2)
        + """
    .eof-cur { animation: curBlink 1.4s steps(2, start) infinite; }
    @keyframes curBlink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0.12; } }
    @media (prefers-reduced-motion: reduce) {
      .eof-cur { animation: none !important; opacity: 1 !important; }
    }
    """
    )
    body = f"""
  <g class="card-enter">
  <path d="{chamfer(2, 2, w - 4, h - 4, cut=12, corners=('br',))}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <path d="M {w - 14} 2 L {w - 2} 2 L {w - 2} 14" fill="none" stroke="{RED}" stroke-width="1.6"/>

  <polygon points="2,2 132,2 118,62 2,62" fill="{YELLOW}"/>
  <text x="16" y="36" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.2" fill="{TEXT_DARK}">EOF // 2077</text>
  <rect class="eof-cur" x="103" y="27" width="5" height="9" fill="{RED}"/>

  <text x="452" y="29" text-anchor="middle" class="sans" font-size="13.5" font-weight="600"
        font-style="italic" letter-spacing="0.4" fill="{TEXT_MAIN}">
    "A thing of beauty, I know, will never fade away."
  </text>
  <text x="452" y="48" text-anchor="middle" class="mono" font-size="9.5" letter-spacing="1.4" fill="{TEXT_MUTED}">
    YSFW <tspan fill="{RED}">//</tspan> END OF TRANSMISSION
  </text>

  <!-- Crisp Relic Crimson Footer Barcode + Yellow Hazard Trim -->
  {barcode_svg(764, 18, 22, color=RED_BARCODE, seed="EOF77")}
  {hazard_stripes(764, 45, count=8, h=5, color=YELLOW_DIM)}
  </g>
    """
    return svg_wrap(w, h, body, "A thing of beauty, I know, will never fade away — YSFW", style=style)


def main() -> None:
    write_svg("hero.svg", build_hero())
    write_svg("cyberware.svg", build_cyberware())
    write_svg("h-gigs.svg", build_gigs_header())
    for proj in PROJECTS:
        write_svg(proj["file"], build_project_card(proj))
    for item in REDACTED_PROJECTS:
        write_svg(item["file"], build_redacted_card(item))
    for fname, lbl, sub, delay_s, ico in CONTACTS:
        write_svg(fname, build_contact(lbl, sub, ico, delay_s=delay_s))
    write_svg("footer.svg", build_footer())
    print("Generated all v10 Yellow + Crimson Cyberpunk 2077 SVGs.")


if __name__ == "__main__":
    main()
