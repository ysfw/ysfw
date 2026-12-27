"""18 Cyberpunk 2077 tech icons (including MySQL) + 16 project emblems on a 24x24 grid.

Strictly uses the 3-color Cyberpunk 2077 triad: Yellow, Crimson, Cyan + neutral monochrome.
"""

from __future__ import annotations

from cp_theme import (
    CYAN,
    CYAN_DARK,
    RED,
    RED_DARK,
    SILVER,
    SURFACE_DEEP,
    TEXT_DARK,
    TEXT_MAIN,
    YELLOW,
    YELLOW_DARK,
)

# ---------------------------------------------------------------------------
# 18 Custom Cyberpunk Tech Icons
# ---------------------------------------------------------------------------
CYBER_ICONS: dict[str, str] = {
    # 1. Ubuntu Linux — Segmented hexagonal circuit ring + 3 diamond nodes
    "Ubuntu": (
        f'<polygon class="deck-ring" points="12,2.5 20.2,7.2 20.2,16.8 12,21.5 3.8,16.8 3.8,7.2" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.35" stroke-dasharray="11 4.5" stroke-dashoffset="2"/>'
        f'<polygon points="12,7 16.3,9.5 16.3,14.5 12,17 7.7,14.5 7.7,9.5" '
        f'fill="none" stroke="{CYAN}" stroke-width="1.2" opacity="0.65"/>'
        f'<circle cx="12" cy="12" r="1.8" fill="{CYAN}"/>'
        f'<polygon points="19.8,9.4 22.4,12 19.8,14.6 17.2,12" fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.9"/>'
        f'<polygon points="7.5,3.5 10.1,6.1 7.5,8.7 4.9,6.1" fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.9"/>'
        f'<polygon points="7.5,15.3 10.1,17.9 7.5,20.5 4.9,17.9" fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.9"/>'
    ),

    # 2. PostgreSQL — Angular cyber-elephant crest with yellow tusk & optic
    "PostgreSQL": (
        f'<path d="M 3.5 8.5 L 7.5 4 L 16.5 4 L 20 7.5 L 20 13.5 L 16.5 15.5 L 16.5 20.5 L 13.5 20.5 L 13.5 14.5 L 9.5 14.5 L 6.5 16.5 L 3.5 13 Z" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.4" stroke-linejoin="miter"/>'
        f'<path d="M 7.5 4 L 9.5 9 L 6.5 13.5" fill="none" stroke="{CYAN}" stroke-width="1.1" opacity="0.75"/>'
        f'<polygon points="13.5,14.8 19.5,16.8 18.8,18.6 13.5,17" fill="{YELLOW}"/>'
        f'<rect x="14.5" y="7.8" width="2.6" height="2.2" fill="{YELLOW}"/>'
    ),

    # 3. MySQL — Faceted Cyberpunk Dolphin crest (Sakila) in Kiroshi Cyan + Cyber Yellow
    "MySQL": (
        # Sleek angular leaping dolphin silhouette
        f'<path d="M 3.5 17.8 L 7.2 14.2 L 7.8 9.2 L 11.8 4.2 L 16.2 4.2 L 19.8 7.5 L 21.5 9.8 L 17.8 10.4 L 16.2 12.6 L 12.6 13.4 L 9.8 16.6 L 11.8 19.6 L 7.6 18.8 L 4.6 20.8 Z" '
        f'fill="{CYAN_DARK}" stroke="{YELLOW}" stroke-width="1.4" stroke-linejoin="miter"/>'
        # Dorsal cyber fin highlight
        f'<polygon points="11.2,4.6 13.2,2.2 15.2,4.6" fill="{CYAN}"/>'
        # Glowing cybernetic eye + hydro circuit line
        f'<rect x="15.8" y="6.8" width="2.2" height="2" fill="{CYAN}"/>'
        f'<path d="M 9.6 11.4 L 13.5 9.5" stroke="{CYAN}" stroke-width="1.1" opacity="0.8"/>'
    ),

    # 4. SQLite — Chamfered data shard pierced by glowing angular quill
    "SQLite": (
        f'<path d="M 3.5 4.5 L 15.5 3 L 15.5 18.5 L 3.5 20.5 Z" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.3" stroke-linejoin="miter"/>'
        f'<line x1="6.2" y1="8.5" x2="12.5" y2="7.8" stroke="{CYAN}" stroke-width="1" opacity="0.55"/>'
        f'<line x1="6.2" y1="12" x2="11" y2="11.5" stroke="{CYAN}" stroke-width="1" opacity="0.55"/>'
        f'<path d="M 8 21 L 12 14 L 19.5 3.5 L 21.2 5.2 L 17.5 11.2 L 19.2 11.8 L 13.5 16.5 L 15.2 17 L 9.5 21 Z" '
        f'fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.6"/>'
        f'<line x1="8.8" y1="20.2" x2="19.5" y2="5.2" stroke="{RED}" stroke-width="1"/>'
    ),

    # 5. C — Angular hexagonal C circuit ring
    "C": (
        f'<path d="M 18.5 7.5 L 15.2 4.2 L 8.5 4.2 L 4.5 8.2 L 4.5 15.8 L 8.5 19.8 L 15.2 19.8 L 18.5 16.5" '
        f'fill="none" stroke="{SILVER}" stroke-width="3" stroke-linecap="square" stroke-linejoin="miter"/>'
        f'<path d="M 15.2 4.2 L 8.5 4.2 L 4.5 8.2 L 4.5 15.8" fill="none" stroke="{CYAN}" stroke-width="1" opacity="0.85"/>'
        f'<rect x="17.2" y="6.2" width="2.8" height="2.8" fill="{YELLOW}"/>'
        f'<rect x="17.2" y="15" width="2.8" height="2.8" fill="{YELLOW}"/>'
    ),

    # 6. C++ — Angular hex C + dual tactical ++ crosshairs
    "C++": (
        f'<path d="M 12.2 7.5 L 9.8 5 L 6 5 L 3.2 7.8 L 3.2 16.2 L 6 19 L 9.8 19 L 12.2 16.5" '
        f'fill="none" stroke="{RED}" stroke-width="2.6" stroke-linecap="square" stroke-linejoin="miter"/>'
        f'<path d="M 12 12 H 16.6 M 14.3 9.7 V 14.3" stroke="{YELLOW}" stroke-width="1.9" stroke-linecap="square"/>'
        f'<path d="M 17.4 12 H 22 M 19.7 9.7 V 14.3" stroke="{CYAN}" stroke-width="1.9" stroke-linecap="square"/>'
    ),

    # 7. Python — Interlocking angular twin cyber-serpents (Cyan + Cyber Yellow)
    "Python": (
        f'<path d="M 5.5 10.5 L 5.5 6 L 8.5 3 L 15.5 3 L 17.5 5 L 17.5 10.5 L 15.5 12 L 8.5 12 L 6.5 14 L 6.5 16 L 3.5 16 L 3.5 11.5 Z" '
        f'fill="{CYAN}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="8.8" y="5.4" width="2.2" height="2.2" fill="{SURFACE_DEEP}"/>'
        f'<path d="M 18.5 13.5 L 18.5 18 L 15.5 21 L 8.5 21 L 6.5 19 L 6.5 13.5 L 8.5 12 L 15.5 12 L 17.5 10 L 17.5 8 L 20.5 8 L 20.5 12.5 Z" '
        f'fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="13" y="16.4" width="2.2" height="2.2" fill="{SURFACE_DEEP}"/>'
    ),

    # 8. Java — Angular crimson cyber-cup + yellow/cyan lightning steam
    "Java": (
        f'<path d="M 4.5 11.5 L 16.5 11.5 L 15.2 18.5 L 13.2 20.5 L 7.8 20.5 L 5.8 18.5 Z" '
        f'fill="{RED_DARK}" stroke="{RED}" stroke-width="1.5" stroke-linejoin="miter"/>'
        f'<path d="M 16.5 13 L 20.2 13 L 20.2 16.8 L 15.8 17.4" fill="none" stroke="{RED}" stroke-width="1.5"/>'
        f'<rect x="5" y="21.2" width="11" height="1.6" fill="{YELLOW}"/>'
        f'<path d="M 7.8 9.5 L 10.2 6.8 L 8.4 6.8 L 10.8 3.2" fill="none" stroke="{YELLOW}" stroke-width="1.5" stroke-linecap="square"/>'
        f'<path d="M 12.6 9.5 L 15 6.8 L 13.2 6.8 L 15.6 3.2" fill="none" stroke="{CYAN}" stroke-width="1.5" stroke-linecap="square"/>'
    ),

    # 9. TypeScript — Chamfered Kiroshi Cyan chip with custom vector TS
    "TypeScript": (
        f'<path d="M 3 3 L 21 3 L 21 17 L 17 21 L 3 21 Z" fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.4"/>'
        f'<rect x="3" y="3" width="18" height="2.4" fill="{CYAN}"/>'
        f'<path d="M 5.5 9.2 H 11.5 M 8.5 9.2 V 17.5" fill="none" stroke="{TEXT_MAIN}" stroke-width="2" stroke-linecap="square"/>'
        f'<path d="M 18.2 9.4 H 14 L 13.5 10 V 12.5 L 14 13 H 17.8 L 18.4 13.6 V 16.6 L 17.6 17.4 H 13.4" '
        f'fill="none" stroke="{CYAN}" stroke-width="1.9" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),

    # 10. JavaScript — Solid Cyber Yellow chamfered slab with dark vector JS
    "JavaScript": (
        f'<path d="M 3 3 L 21 3 L 21 17 L 17 21 L 3 21 Z" fill="{YELLOW}"/>'
        f'<polygon points="3,3 8.5,3 3,8.5" fill="{RED}"/>'
        f'<path d="M 10.5 8.5 V 16.2 L 9.2 17.4 H 6.6 L 5.8 16.2" fill="none" stroke="{TEXT_DARK}" stroke-width="2.1" stroke-linecap="square"/>'
        f'<path d="M 18.2 9.2 H 14.2 L 13.6 9.9 V 12.4 L 14.2 13 H 17.8 L 18.4 13.6 V 16.5 L 17.6 17.4 H 13.4" '
        f'fill="none" stroke="{TEXT_DARK}" stroke-width="2.1" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),

    # 11. HTML — Faceted crimson shield with angular yellow 5
    "HTML": (
        f'<polygon points="4,3 20,3 18.4,18.2 12,21.5 5.6,18.2" fill="{RED_DARK}" stroke="{RED}" stroke-width="1.5"/>'
        f'<path d="M 16.2 7.2 H 8.2 L 8.6 11.5 H 15.6 L 15 16.2 L 12 17.6 L 9 16.2 L 8.8 14.3" '
        f'fill="none" stroke="{YELLOW}" stroke-width="1.9" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),

    # 12. CSS — Faceted cyan shield with angular white/cyan 3
    "CSS": (
        f'<polygon points="4,3 20,3 18.4,18.2 12,21.5 5.6,18.2" fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.5"/>'
        f'<path d="M 8 7.2 H 16 L 15.5 11.5 H 10 M 15.5 11.5 L 15 16.2 L 12 17.6 L 9 16.2 L 8.8 14.3" '
        f'fill="none" stroke="{TEXT_MAIN}" stroke-width="1.9" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),

    # 13. R — Angular orbital silver halo + crisp geometric Cyan R
    "R": (
        f'<polygon points="2.5,12 6,7.2 15.5,7.2 18.2,10.5 15.5,14.8 6,14.8" '
        f'fill="none" stroke="{SILVER}" stroke-width="1.4"/>'
        f'<path d="M 9.5 19.5 V 5 H 16 L 18.5 7.5 V 10.5 L 16 13 H 9.5 M 14 13 L 19 19.5" '
        f'fill="none" stroke="{CYAN}" stroke-width="2.2" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),

    # 14. Angular — Iconic crimson shield crest with razor-sharp Cyber Yellow A
    "Angular": (
        f'<polygon points="12,2.2 20.8,5.6 19.2,17.4 12,21.8 4.8,17.4 3.2,5.6" fill="{RED_DARK}" stroke="{RED}" stroke-width="1.5"/>'
        f'<polygon points="12,2.2 20.8,5.6 19.2,17.4 12,21.8" fill="{RED}" opacity="0.24"/>'
        f'<path d="M 12 6 L 7.4 16.6 M 12 6 L 16.6 16.6 M 9.2 13.4 H 14.8" '
        f'fill="none" stroke="{YELLOW}" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),

    # 15. Spring — Hexagonal Kiroshi Cyan cyberware pod + faceted circuit leaf
    "Spring": (
        f'<polygon points="12,2.4 20.4,7.2 20.4,16.8 12,21.6 3.6,16.8 3.6,7.2" fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.4"/>'
        f'<path d="M 7.2 16.5 L 7.2 10.2 L 11.8 6.5 L 16.8 6.5 L 16.8 12.8 L 12.2 16.5 Z" '
        f'fill="{CYAN}" opacity="0.22" stroke="{CYAN}" stroke-width="1.3"/>'
        f'<path d="M 7.5 16.2 L 16.2 7.2" stroke="{YELLOW}" stroke-width="1.6" stroke-linecap="square"/>'
        f'<rect x="14.6" y="6.8" width="2.4" height="2.4" fill="{YELLOW}"/>'
    ),

    # 16. Git — Rotated crimson diamond node with yellow/cyan branches
    "Git": (
        f'<polygon points="12,2.2 21.8,12 12,21.8 2.2,12" fill="{RED_DARK}" stroke="{RED}" stroke-width="1.5"/>'
        f'<path d="M 11.5 6.8 V 16.5 M 11.5 9.8 L 15.8 12.2" fill="none" stroke="{YELLOW}" stroke-width="1.6"/>'
        f'<rect x="9.7" y="5.6" width="3.6" height="3.6" fill="{YELLOW}"/>'
        f'<rect x="9.7" y="14.8" width="3.6" height="3.6" fill="{CYAN}"/>'
        f'<rect x="14.2" y="10.4" width="3.6" height="3.6" fill="{RED}"/>'
    ),

    # 17. Postman — Tactical Cyber Yellow radar ring + crimson rocket dart
    "Postman": (
        f'<polygon points="12,2.5 19.5,5.5 21.5,12 19.5,18.5 12,21.5 4.5,18.5 2.5,12 4.5,5.5" '
        f'fill="{YELLOW_DARK}" stroke="{YELLOW}" stroke-width="1.35" stroke-dasharray="10 3"/>'
        f'<polygon points="17.8,6.2 13.8,15.5 11.6,12.4 8.5,10.2" fill="{RED}" stroke="{YELLOW}" stroke-width="0.9"/>'
        f'<line x1="6.2" y1="17.8" x2="10.4" y2="13.6" stroke="{CYAN}" stroke-width="1.8" stroke-linecap="square"/>'
    ),

    # 18. Figma — 5-module chamfered grid strictly in Triad (Red, Yellow, Cyan, Silver)
    "Figma": (
        f'<polygon points="7.5,3 12,3 12,8.5 6,8.5 6,4.5" fill="{RED}"/>'
        f'<polygon points="12,3 16.5,3 18,4.5 18,8.5 12,8.5" fill="{TEXT_MAIN}"/>'
        f'<polygon points="6,9 12,9 12,14.5 7.5,14.5 6,13" fill="{YELLOW}"/>'
        f'<polygon points="15,8.8 18.2,11.8 15,14.8 11.8,11.8" fill="{CYAN}"/>'
        f'<polygon points="6,15 12,15 12,19.5 10.5,21 7.5,21 6,19.5" fill="{RED}" opacity="0.75"/>'
    ),
}

# ---------------------------------------------------------------------------
# 16 Bespoke Cyberpunk 2077 Project Emblems (Strict Triad)
# ---------------------------------------------------------------------------
PROJECT_ICONS: dict[str, str] = {
    "EDOS": (
        f'<polygon points="8,2.5 16,2.5 21.5,8 21.5,16 16,21.5 8,21.5 2.5,16 2.5,8" '
        f'fill="{RED_DARK}" stroke="{CYAN}" stroke-width="1.2" stroke-dasharray="9 3.5"/>'
        f'<polygon points="9.8,5.8 14.2,5.8 14.2,9.8 18.2,9.8 18.2,14.2 14.2,14.2 14.2,18.2 9.8,18.2 9.8,14.2 5.8,14.2 5.8,9.8 9.8,9.8" '
        f'fill="{RED}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="10.7" y="10.7" width="2.6" height="2.6" fill="{YELLOW}"/>'
        f'<path d="M 3 6 V 3 H 6 M 18 3 H 21 V 6 M 21 18 V 21 H 18 M 6 21 H 3 V 18" '
        f'fill="none" stroke="{YELLOW}" stroke-width="1.2"/>'
    ),
    "Agarly": (
        f'<polygon points="5,19.5 12,17.5 19,19.5 12,21.8" fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1"/>'
        f'<polygon points="12,2.2 19,6.5 19,12 12,19.5 5,12 5,6.5" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.5" stroke-linejoin="miter"/>'
        f'<polygon points="12,6.4 15.6,10 12,13.6 8.4,10" fill="{YELLOW}"/>'
        f'<rect x="11" y="9" width="2" height="2" fill="{SURFACE_DEEP}"/>'
    ),
    "PintOS": (
        f'<path d="M 8 2.2 V 5.5 M 12 2.2 V 5.5 M 16 2.2 V 5.5 '
        f'M 8 18.5 V 21.8 M 12 18.5 V 21.8 M 16 18.5 V 21.8 '
        f'M 2.2 8 H 5.5 M 2.2 12 H 5.5 M 2.2 16 H 5.5 '
        f'M 18.5 8 H 21.8 M 18.5 12 H 21.8 M 18.5 16 H 21.8" '
        f'stroke="{YELLOW}" stroke-width="1.4" stroke-linecap="square"/>'
        f'<polygon points="6.5,5.5 18.5,5.5 18.5,17.5 17.5,18.5 5.5,18.5 5.5,6.5" '
        f'fill="{RED_DARK}" stroke="{RED}" stroke-width="1.5"/>'
        f'<polygon points="9.2,8.5 15.5,8.5 15.5,14.8 14.8,15.5 8.5,15.5 8.5,9.2" '
        f'fill="{RED}" opacity="0.35" stroke="{CYAN}" stroke-width="1.2"/>'
        f'<rect x="10.8" y="10.8" width="2.4" height="2.4" fill="{YELLOW}"/>'
    ),
    "DB-Suite": (
        f'<path d="M 7.5 8.5 V 13.5 H 12 M 16.5 11.5 V 16.5 H 12" fill="none" stroke="{CYAN}" stroke-width="1.3"/>'
        f'<rect x="3" y="3.5" width="9.5" height="5.5" fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.3"/>'
        f'<line x1="5" y1="6.2" x2="10.5" y2="6.2" stroke="{YELLOW}" stroke-width="1.2"/>'
        f'<polygon points="16.5,5.2 21.5,9.5 16.5,13.8 11.5,9.5" fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="15.5" y="8.5" width="2" height="2" fill="{SURFACE_DEEP}"/>'
        f'<polygon points="4.5,15.2 15.5,15.2 15.5,19.8 14,21.2 4.5,21.2" fill="{RED_DARK}" stroke="{RED}" stroke-width="1.3"/>'
        f'<line x1="6.8" y1="18.2" x2="13.2" y2="18.2" stroke="{TEXT_MAIN}" stroke-width="1.2"/>'
    ),
    "SortO": (
        f'<rect x="2.8" y="16.2" width="2.8" height="5" fill="{RED}"/>'
        f'<rect x="6.8" y="13.2" width="2.8" height="8" fill="{RED}" opacity="0.72"/>'
        f'<rect x="10.8" y="10.2" width="2.8" height="11" fill="{YELLOW}"/>'
        f'<rect x="14.8" y="7.2" width="2.8" height="14" fill="{CYAN}" opacity="0.78"/>'
        f'<rect x="18.8" y="4.2" width="2.8" height="17" fill="{CYAN}"/>'
        f'<path d="M 4.2 11.8 V 6.2 H 11.5 L 9.8 4.4 M 11.5 6.2 L 9.8 8" '
        f'fill="none" stroke="{YELLOW}" stroke-width="1.4" stroke-linecap="square" stroke-linejoin="miter"/>'
    ),
    "Chessy": (
        f'<polygon points="6.2,18.2 7.2,12.5 5.2,9.8 7.5,5.5 10.5,3 11.8,5.2 15.2,5.6 19.2,9.2 17.8,12.4 13.8,11.6 15.8,18.2" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.45" stroke-linejoin="miter"/>'
        f'<path d="M 7.8 7.2 L 9.4 10.5 L 8.2 15.5" fill="none" stroke="{TEXT_MAIN}" stroke-width="1.1" opacity="0.7"/>'
        f'<polygon points="12.2,7.6 15.2,7.6 14.4,9.2 11.8,9.2" fill="{YELLOW}"/>'
        f'<polygon points="4.5,19 19.5,19 18.2,21.5 5.8,21.5" fill="{CYAN}"/>'
    ),
    "SFG": (
        f'<path d="M 19 11.5 L 19 6 L 5 6 L 5 11.5" fill="none" stroke="{RED}" stroke-width="1.4" stroke-linejoin="miter"/>'
        f'<polygon points="10.2,6 13.6,3.8 13.6,8.2" fill="{RED}"/>'
        f'<line x1="5" y1="14.2" x2="19" y2="14.2" stroke="{CYAN}" stroke-width="1.5"/>'
        f'<polygon points="9.6,14.2 7.2,12.4 7.2,16" fill="{YELLOW}"/>'
        f'<polygon points="16.6,14.2 14.2,12.4 14.2,16" fill="{YELLOW}"/>'
        f'<path d="M 12 15.5 L 12 19.8 L 19 19.8 L 19 15.5" fill="none" stroke="{YELLOW}" stroke-width="1.2" opacity="0.85"/>'
        f'<rect x="3" y="12.2" width="4" height="4" fill="{YELLOW}"/>'
        f'<rect x="10" y="12.2" width="4" height="4" fill="{CYAN}"/>'
        f'<rect x="17" y="12.2" width="4" height="4" fill="{YELLOW}"/>'
    ),
    "DSA": (
        f'<path d="M 12 6.5 L 6.5 12.2 M 12 6.5 L 17.5 12.2 M 6.5 12.2 L 4.2 18.5 M 6.5 12.2 L 9.5 18.5 M 17.5 12.2 L 19.8 18.5" '
        f'fill="none" stroke="{CYAN}" stroke-width="1.35" stroke-linejoin="miter"/>'
        f'<polygon points="12,2.5 15.4,5.8 12,9.1 8.6,5.8" fill="{YELLOW}"/>'
        f'<rect x="4.5" y="10.4" width="4" height="4" fill="{CYAN}" stroke="{SURFACE_DEEP}" stroke-width="0.6"/>'
        f'<rect x="15.5" y="10.4" width="4" height="4" fill="{RED}" stroke="{SURFACE_DEEP}" stroke-width="0.6"/>'
        f'<rect x="2.6" y="17.2" width="3.4" height="3.4" fill="{TEXT_MAIN}"/>'
        f'<rect x="7.8" y="17.2" width="3.4" height="3.4" fill="{CYAN}"/>'
        f'<rect x="18" y="17.2" width="3.4" height="3.4" fill="{YELLOW}"/>'
    ),

    "Jaryn": (
        # Chamfered mail envelope with angular yellow flap + crimson alert node
        f'<polygon points="3,5.5 21,5.5 21,17.2 18.2,20 3,20" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.4" stroke-linejoin="miter"/>'
        f'<path d="M 3.5 6.2 L 12 13 L 20.5 6.2" fill="none" stroke="{YELLOW}" stroke-width="1.6" stroke-linejoin="miter"/>'
        f'<line x1="3.8" y1="19" x2="9.2" y2="12.8" stroke="{CYAN}" stroke-width="1.1" opacity="0.65"/>'
        f'<line x1="20" y1="18.2" x2="14.8" y2="12.8" stroke="{CYAN}" stroke-width="1.1" opacity="0.65"/>'
        f'<polygon points="18.8,2.6 21.8,5.6 18.8,8.6 15.8,5.6" fill="{RED}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
    ),
    "Hide-and-Seek": (
        # Stealth reticle + diagonal radar sweep wedge + locked target diamond
        f'<polygon points="8,2.5 16,2.5 21.5,8 21.5,16 16,21.5 8,21.5 2.5,16 2.5,8" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.25" stroke-dasharray="7 3"/>'
        f'<polygon points="12,12 18.5,5.5 20.5,10" fill="{YELLOW}" opacity="0.35"/>'
        f'<line x1="12" y1="12" x2="18.6" y2="5.4" stroke="{YELLOW}" stroke-width="1.4" stroke-linecap="square"/>'
        f'<path d="M 12 2.2 V 6 M 12 18 V 21.8 M 2.2 12 H 6 M 18 12 H 21.8" stroke="{RED}" stroke-width="1.4" stroke-linecap="square"/>'
        f'<polygon points="12,9 15,12 12,15 9,12" fill="{RED}" stroke="{YELLOW}" stroke-width="0.8"/>'
    ),
    "Connect-4": (
        # Chamfered game grid with glowing diagonal 4-in-a-row win vector
        f'<polygon points="2.5,4 21.5,4 21.5,18.2 19.2,20.5 2.5,20.5" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.35" stroke-linejoin="miter"/>'
        f'<circle cx="6.2" cy="16.4" r="1.75" fill="{YELLOW}"/>'
        f'<circle cx="10.1" cy="13.2" r="1.75" fill="{YELLOW}"/>'
        f'<circle cx="14" cy="10" r="1.75" fill="{YELLOW}"/>'
        f'<circle cx="17.9" cy="6.8" r="1.75" fill="{YELLOW}"/>'
        f'<circle cx="10.1" cy="16.4" r="1.6" fill="{RED}"/>'
        f'<circle cx="14" cy="13.2" r="1.6" fill="{RED}"/>'
        f'<circle cx="14" cy="16.4" r="1.6" fill="{SURFACE_DEEP}" stroke="{CYAN}" stroke-width="0.8" opacity="0.7"/>'
        f'<circle cx="17.9" cy="16.4" r="1.6" fill="{RED}"/>'
        f'<circle cx="6.2" cy="10" r="1.5" fill="{SURFACE_DEEP}" stroke="{CYAN}" stroke-width="0.7" opacity="0.55"/>'
        f'<circle cx="10.1" cy="6.8" r="1.5" fill="{SURFACE_DEEP}" stroke="{CYAN}" stroke-width="0.7" opacity="0.55"/>'
        f'<line x1="6.2" y1="16.4" x2="17.9" y2="6.8" stroke="{YELLOW}" stroke-width="1.1" opacity="0.85"/>'
    ),
    "Handy": (
        # Angular house chevron framing a slanted cyber-wrench + crimson verification bar
        f'<path d="M 3 10.5 L 12 3 L 21 10.5" fill="none" stroke="{CYAN}" stroke-width="1.8" stroke-linecap="square" stroke-linejoin="miter"/>'
        f'<polygon points="5.5,11 18.5,11 18.5,19 16.5,21 5.5,21" '
        f'fill="{RED_DARK}" stroke="{RED}" stroke-width="1.25" stroke-linejoin="miter"/>'
        f'<path d="M 9.2 18.8 L 13.8 14.2 M 13.2 12.6 L 15.6 12.6 L 16.2 13.8 L 14.8 15.2 L 13.6 14.6 Z" '
        f'fill="{YELLOW}" stroke="{YELLOW}" stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter"/>'
        f'<rect x="7.4" y="17.2" width="2.4" height="2.4" fill="{YELLOW}"/>'
        f'<rect x="10.8" y="2.2" width="2.4" height="2.4" fill="{RED}"/>'
    ),
    "Numerical-Methods-Solver": (
        # Coordinate axes + nonlinear root-finding curve + crimson root marker
        f'<polygon points="3,3 21,3 21,18.5 18.5,21 3,21" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.25" stroke-linejoin="miter"/>'
        f'<line x1="5.5" y1="12.5" x2="18.8" y2="12.5" stroke="{CYAN}" stroke-width="1" opacity="0.65"/>'
        f'<line x1="7.5" y1="5.2" x2="7.5" y2="18.8" stroke="{CYAN}" stroke-width="1" opacity="0.65"/>'
        f'<path d="M 5.2 18.2 L 9.5 15.8 L 12.8 12.5 L 15.2 7.5 L 18.8 5.8" '
        f'fill="none" stroke="{YELLOW}" stroke-width="1.75" stroke-linecap="square" stroke-linejoin="miter"/>'
        f'<polygon points="12.8,9.8 15.5,12.5 12.8,15.2 10.1,12.5" fill="{RED}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="12.1" y="11.8" width="1.4" height="1.4" fill="{YELLOW}"/>'
    ),
    "Saul": (
        # Multi-paradigm study advisor hex crest + central AI spark + 3 paradigm nodes
        f'<polygon points="12,2.5 20.2,7.2 20.2,16.8 12,21.5 3.8,16.8 3.8,7.2" '
        f'fill="{RED_DARK}" stroke="{CYAN}" stroke-width="1.3" stroke-linejoin="miter"/>'
        f'<line x1="12" y1="12" x2="12" y2="5.2" stroke="{CYAN}" stroke-width="1.15" opacity="0.8"/>'
        f'<line x1="12" y1="12" x2="6.2" y2="15.4" stroke="{CYAN}" stroke-width="1.15" opacity="0.8"/>'
        f'<line x1="12" y1="12" x2="17.8" y2="15.4" stroke="{CYAN}" stroke-width="1.15" opacity="0.8"/>'
        f'<polygon points="12,7.6 15.8,12 12,16.4 8.2,12" fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="11" y="11" width="2" height="2" fill="{SURFACE_DEEP}"/>'
        f'<rect x="10.4" y="3.6" width="3.2" height="3.2" fill="{YELLOW}"/>'
        f'<rect x="4.6" y="13.8" width="3.2" height="3.2" fill="{RED}"/>'
        f'<rect x="16.2" y="13.8" width="3.2" height="3.2" fill="{CYAN}"/>'
    ),
    "Huffman": (
        # Variable-length binary Huffman tree compressing to a crimson bitstream bar
        f'<line x1="12" y1="5.2" x2="6.5" y2="11.8" stroke="{CYAN}" stroke-width="1.35"/>'
        f'<line x1="12" y1="5.2" x2="17" y2="11.8" stroke="{CYAN}" stroke-width="1.35"/>'
        f'<line x1="17" y1="11.8" x2="13.5" y2="17.5" stroke="{YELLOW}" stroke-width="1.3"/>'
        f'<line x1="17" y1="11.8" x2="20" y2="17.5" stroke="{YELLOW}" stroke-width="1.3"/>'
        f'<polygon points="12,2.4 15,5.4 12,8.4 9,5.4" fill="{YELLOW}" stroke="{SURFACE_DEEP}" stroke-width="0.7"/>'
        f'<rect x="4.5" y="10.4" width="4" height="4" fill="{CYAN}"/>'
        f'<rect x="15.2" y="10" width="3.6" height="3.6" fill="{CYAN_DARK}" stroke="{YELLOW}" stroke-width="1.15"/>'
        f'<rect x="11.9" y="16.2" width="3.2" height="3.2" fill="{RED}"/>'
        f'<rect x="18.4" y="16.2" width="3.2" height="3.2" fill="{YELLOW}"/>'
        f'<rect x="3.2" y="18.4" width="2.2" height="2.6" fill="{RED}"/>'
        f'<rect x="6.2" y="18.4" width="3.8" height="2.6" fill="{YELLOW}"/>'
    ),
    "CSED_Vault": (
        # Armored knowledge vault door with yellow hex dial & crimson locking bolt
        f'<polygon points="3,4 19,4 21,6 21,20 5,20 3,18" '
        f'fill="{CYAN_DARK}" stroke="{CYAN}" stroke-width="1.4" stroke-linejoin="miter"/>'
        f'<polygon points="12,7.2 16.2,9.6 16.2,14.4 12,16.8 7.8,14.4 7.8,9.6" '
        f'fill="{SURFACE_DEEP}" stroke="{YELLOW}" stroke-width="1.3"/>'
        f'<line x1="12" y1="7.4" x2="12" y2="10.2" stroke="{YELLOW}" stroke-width="1.2"/>'
        f'<line x1="12" y1="13.8" x2="12" y2="16.6" stroke="{YELLOW}" stroke-width="1.2"/>'
        f'<rect x="10.5" y="10.5" width="3" height="3" fill="{RED}"/>'
        f'<rect x="4.8" y="6" width="2" height="2" fill="{RED}"/>'
        f'<rect x="17.2" y="16" width="2" height="2" fill="{CYAN}"/>'
    ),

    # Redacted Gig 09 — Encrypted NetWatch ICE Padlock
    "REDACTED_1": (
        # Shackle (angular geometric arch)
        f'<path d="M 7.5 10.5 V 6.5 L 10 4 H 14 L 16.5 6.5 V 10.5" '
        f'fill="none" stroke="{YELLOW}" stroke-width="1.7" stroke-linecap="square" stroke-linejoin="miter"/>'
        # Chamfered armored lock body
        f'<polygon points="4.5,10.2 19.5,10.2 19.5,18.2 16.5,21.2 4.5,21.2" '
        f'fill="{RED_DARK}" stroke="{RED}" stroke-width="1.5"/>'
        # Keyhole diamond + vertical slit
        f'<polygon points="12,12.8 14,14.8 12,16.8 10,14.8" fill="{YELLOW}"/>'
        f'<rect x="11.2" y="16.2" width="1.6" height="2.8" fill="{YELLOW}"/>'
        # Top-left tactical notch
        f'<rect x="6.5" y="12.2" width="2.5" height="1.2" fill="{RED}"/>'
    ),

    # Redacted Gig 10 — Blackwall Restricted Eye-Slash / Classified Shard
    "REDACTED_2": (
        # Outer chamfered classified shard outline
        f'<polygon points="3,6 17.5,6 21,9.5 21,18.5 6.5,18.5 3,15" '
        f'fill="{RED_DARK}" stroke="{RED}" stroke-width="1.45" stroke-linejoin="miter"/>'
        # Inner angular optic diamond
        f'<polygon points="12,8.8 16.2,12.2 12,15.6 7.8,12.2" fill="none" stroke="{YELLOW}" stroke-width="1.35"/>'
        f'<rect x="11" y="11.2" width="2" height="2" fill="{YELLOW}"/>'
        # Bold crimson redaction slash cutting across
        f'<line x1="4.5" y1="19.8" x2="19.5" y2="4.8" stroke="{RED}" stroke-width="2.2" stroke-linecap="square"/>'
        f'<line x1="4.5" y1="19.8" x2="19.5" y2="4.8" stroke="{YELLOW}" stroke-width="0.7" stroke-linecap="square" opacity="0.8"/>'
    ),
}


def render_cyber_icon(name: str, x: float, y: float, size: float = 20.0) -> str:
    """Render a custom Cyberpunk 2077 tech icon positioned at (x, y) scaled to `size`."""
    inner = CYBER_ICONS.get(name, f'<rect x="6" y="6" width="12" height="12" fill="{YELLOW}"/>')
    scale = size / 24.0
    return f'<g transform="translate({x:g}, {y:g}) scale({scale:.4f})">{inner}</g>'


def render_project_icon(name: str, x: float, y: float, size: float = 24.0) -> str:
    """Render a custom Cyberpunk 2077 project emblem positioned at (x, y) scaled to `size`."""
    inner = PROJECT_ICONS.get(name) or CYBER_ICONS.get(name, f'<rect x="6" y="6" width="12" height="12" fill="{YELLOW}"/>')
    scale = size / 24.0
    return f'<g transform="translate({x:g}, {y:g}) scale({scale:.4f})">{inner}</g>'
