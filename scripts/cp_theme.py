"""Yellow + Relic Crimson Cyberpunk 2077 in-game HUD tokens & primitives for ysfw/ysfw.

Color Architecture (Impeccable Colorize + Quieter):
- Matte obsidian (#101015) and charcoal (#17171f) carry ~85% of the visual weight.
- Cyber Yellow (#fcee0a) leads primary structure: Hero Merc ID plate, welded section tabs,
  active OS deck, and primary card rails.
- Relic Crimson (#f43f5e) provides sharp tactical counter-accents: tab markers, top-right
  L-brackets, launch arrows, slot indices, RAM overdrive blocks, contact rails, and footer barcode.
- Kiroshi Cyan (#18d8e8) stays restrained inside custom icons and semantic telemetry.
"""

from __future__ import annotations

from html import escape

# Matte Obsidian & Charcoal Surfaces
SURFACE_DEEP = "#0a0a0e"
SURFACE = "#101015"
SURFACE_ALT = "#16161d"
SURFACE_SLOT = "#17171f"

# Quiet Graphite Borders + Warm Gold & Crimson Structural Hairlines
BORDER_QUIET = "#272733"
BORDER_SUBTLE = "#1f1f29"
BORDER_GOLD = "#665f16"
BORDER_GOLD_DIM = "#3b3714"
BORDER_RED = "#5c1b2c"       # Restrained structural crimson hairline

# Primary Cyber Yellow + Gold Hierarchy
YELLOW = "#fcee0a"
YELLOW_SOFT = "#e3d622"
YELLOW_DIM = "#a89f20"
YELLOW_DARK = "#17160d"

# Secondary Relic Crimson Accents (WCAG AA verified on #101015 and #17171f)
RED = "#f43f5e"              # 5.17:1 on SURFACE, 4.86:1 on SURFACE_SLOT
RED_DARK = "#240d15"
RED_BARCODE = "#c82342"      # Rich crimson for right-hand footer barcode

# Restrained Kiroshi Cyan (icons & semantic metrics)
CYAN = "#18d8e8"
CYAN_DARK = "#0b1a22"

# High-Contrast Neutral Typography
TEXT_DARK = "#0a0a0e"
TEXT_DARK_SUB = "#242108"
TEXT_MAIN = "#f2f3f7"
TEXT_BODY = "#c2c7d4"
TEXT_MUTED = "#8c92a6"
TEXT_DIM = "#757b8f"
SILVER = "#a1a8bc"

# 5-Step Breach Protocol Thermal Ramp (Dark Obsidian -> Crimson -> Cyber Yellow)
CONTRIB_LEVELS = (
    "#181821",  # 0 (idle)
    "#3d1422",  # 1
    "#7f1830",  # 2
    "#e02448",  # 3
    "#fcee0a",  # 4 (peak)
)

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

EASE_OUT_QUINT = "cubic-bezier(0.23, 1, 0.32, 1)"
# Smoother ease-out (easings.net easeOutCubic) so card entrances settle visibly
EASE_OUT_CUBIC = "cubic-bezier(0.33, 1, 0.68, 1)"


def esc(val: object) -> str:
    return escape(str(val), quote=True)


def chamfer(
    x: float,
    y: float,
    w: float,
    h: float,
    cut: float = 12,
    corners: tuple[str, ...] = ("br",),
) -> str:
    """Clean vector polygon with 45-degree chamfered corners."""
    tl = cut if "tl" in corners else 0
    tr = cut if "tr" in corners else 0
    br = cut if "br" in corners else 0
    bl = cut if "bl" in corners else 0
    pts = [
        (x + tl, y),
        (x + w - tr, y),
        (x + w, y + tr),
        (x + w, y + h - br),
        (x + w - br, y + h),
        (x + bl, y + h),
        (x, y + h - bl),
        (x, y + tl),
    ]
    dedup = [pts[0]]
    for pt in pts[1:]:
        if pt != dedup[-1]:
            dedup.append(pt)
    if dedup[-1] == dedup[0]:
        dedup.pop()
    return "M " + " L ".join(f"{px:g} {py:g}" for px, py in dedup) + " Z"


def tabbed_panel_path(
    x: float,
    y: float,
    w: float,
    h: float,
    tab_w: float = 210,
    tab_h: float = 22,
    cut: float = 14,
) -> str:
    """Cyberpunk 2077 integrated folder-tab panel outline."""
    return (
        f"M {x:g} {y:g} "
        f"L {x + tab_w:g} {y:g} "
        f"L {x + tab_w + tab_h:g} {y + tab_h:g} "
        f"L {x + w:g} {y + tab_h:g} "
        f"L {x + w:g} {y + h - cut:g} "
        f"L {x + w - cut:g} {y + h:g} "
        f"L {x:g} {y + h:g} Z"
    )


def barcode_svg(x: float, y: float, h: float, color: str = TEXT_DARK, seed: str = "YSFW2077") -> str:
    """Crisp deterministic technical barcode decoration."""
    widths = [2, 1, 3, 1, 1, 2, 1, 3, 2, 1, 1, 2, 3, 1, 2, 1, 1, 3, 1, 2]
    gaps =   [1, 2, 1, 2, 1, 1, 2, 1, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 1, 1]
    rects = []
    cx = x
    for i, bw in enumerate(widths):
        rects.append(f'<rect x="{cx:g}" y="{y:g}" width="{bw}" height="{h:g}" fill="{color}" shape-rendering="crispEdges"/>')
        cx += bw + gaps[(i + len(seed)) % len(gaps)]
    return "".join(rects)


def hazard_stripes(x: float, y: float, count: int = 6, h: float = 6, color: str = YELLOW_DIM) -> str:
    """Crisp 45-degree slanted vector warning bars."""
    parts = []
    for i in range(count):
        sx = x + i * 8
        parts.append(f'<polygon points="{sx + 3},{y} {sx + 7},{y} {sx + 4},{y + h} {sx},{y + h}" fill="{color}"/>')
    return "".join(parts)


def scanline_defs(pattern_id: str = "hudScan", opacity: float = 0.025) -> str:
    return (
        f'<pattern id="{pattern_id}" width="4" height="4" patternUnits="userSpaceOnUse">'
        f'<rect width="4" height="1" fill="#ffffff" opacity="{opacity}"/>'
        f"</pattern>"
    )


def card_enter_css(
    selector: str = ".card-enter",
    delay_s: float = 0.0,
    duration_ms: int = 650,
    offset_y: float = 6,
    start_scale: float = 0.985,
    keyframe_name: str = "cardEnter",
    easing: str = EASE_OUT_CUBIC,
) -> str:
    """Shared entrance animation CSS for SVG cards with reduced-motion fade fallback."""
    return (
        f"{selector} {{\n"
        f"  transform-box: fill-box;\n"
        f"  transform-origin: center;\n"
        f"  animation: {keyframe_name} {duration_ms}ms {easing} {delay_s:.2f}s both;\n"
        f"}}\n"
        f"@keyframes {keyframe_name} {{\n"
        f"  from {{ opacity: 0; transform: translateY({offset_y:g}px) scale({start_scale:g}); }}\n"
        f"  to {{ opacity: 1; transform: translateY(0) scale(1); }}\n"
        f"}}\n"
        f"@keyframes {keyframe_name}Fade {{\n"
        f"  from {{ opacity: 0; }}\n"
        f"  to {{ opacity: 1; }}\n"
        f"}}\n"
        f"@media (prefers-reduced-motion: reduce) {{\n"
        f"  {selector} {{ animation: {keyframe_name}Fade 260ms ease both; transform: none; }}\n"
        f"}}"
    )


def svg_wrap(
    width: int,
    height: int,
    body: str,
    title: str,
    defs: str = "",
    style: str = "",
) -> str:
    base_css = (
        f".sans {{ font-family: {FONT_SANS}; }}\n"
        f".mono {{ font-family: {FONT_MONO}; }}\n"
        f".num {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}"
    )
    style_block = f"<style><![CDATA[\n{base_css}\n{style}\n]]></style>"
    defs_block = f"<defs>\n{defs}\n</defs>" if defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"  {style_block}\n"
        f"  {defs_block}\n"
        f"  {body}\n"
        f"</svg>\n"
    )
