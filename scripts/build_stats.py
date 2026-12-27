"""Fetch live GitHub contribution calendar, Codeforces, and LeetCode stats for ysfw/ysfw.

Yellow + Relic Crimson Cyberpunk 2077 HUD styling with solid Cyber Yellow welded tabs,
crimson structural markers & corner ticks, and a calm Breach Protocol scanner.
Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any

from cp_theme import (
    BORDER_QUIET,
    BORDER_RED,
    BORDER_SUBTLE,
    CONTRIB_LEVELS,
    CYAN,
    RED,
    SURFACE,
    SURFACE_SLOT,
    TEXT_DARK,
    TEXT_MAIN,
    TEXT_MUTED,
    YELLOW,
    YELLOW_SOFT,
    card_enter_css,
    chamfer,
    esc,
    svg_wrap,
    tabbed_panel_path,
)

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

GITHUB_USER = os.environ.get("GITHUB_USERNAME", "ysfw")
CF_HANDLE = os.environ.get("CF_HANDLE", "ysfw")
LC_HANDLE = os.environ.get("LC_HANDLE", "ysfw")
USER_AGENT = "ysfw-cp2077-hud/10.0"


def http_json(
    url: str,
    payload: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 20,
) -> dict[str, Any]:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        req_headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError(f"Unexpected JSON root from {url}")
    return parsed


GITHUB_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""

LEVEL_MAP = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}


def fetch_github_contrib(username: str, token: str) -> dict[str, Any]:
    data = http_json(
        "https://api.github.com/graphql",
        payload={"query": GITHUB_QUERY, "variables": {"login": username}},
        headers={"Authorization": f"Bearer {token}"},
    )
    if data.get("errors"):
        raise RuntimeError(f"GitHub GraphQL error: {data['errors'][0].get('message', 'unknown')}")
    user = data.get("data", {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user '{username}' not found")

    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [
        [
            {
                "date": d["date"],
                "count": int(d["contributionCount"]),
                "level": LEVEL_MAP.get(d["contributionLevel"], 0),
            }
            for d in w["contributionDays"]
        ]
        for w in cal["weeks"][-52:]
    ]
    return {
        "total_contributions": int(cal["totalContributions"]),
        "weeks": weeks,
    }


def fetch_codeforces(handle: str) -> dict[str, Any]:
    info = http_json(f"https://codeforces.com/api/user.info?handles={handle}")
    if info.get("status") != "OK" or not info.get("result"):
        raise RuntimeError("Invalid Codeforces user.info response")
    u = info["result"][0]

    status = http_json(f"https://codeforces.com/api/user.status?handle={handle}")
    if status.get("status") != "OK":
        raise RuntimeError("Invalid Codeforces user.status response")

    solved = {
        (sub["problem"].get("contestId"), sub["problem"].get("index"), sub["problem"].get("name"))
        for sub in status.get("result", [])
        if sub.get("verdict") == "OK" and "problem" in sub
    }
    return {
        "handle": handle,
        "rank": str(u.get("rank", "unrated")).title(),
        "rating": int(u["rating"]) if u.get("rating") is not None else "—",
        "max_rating": int(u["maxRating"]) if u.get("maxRating") is not None else "—",
        "solved": len(solved),
    }


LEETCODE_QUERY = """
query($username: String!) {
  matchedUser(username: $username) {
    profile { ranking }
    submitStatsGlobal {
      acSubmissionNum { difficulty count }
    }
  }
}
"""


def fetch_leetcode(handle: str) -> dict[str, Any]:
    res = http_json(
        "https://leetcode.com/graphql",
        payload={"query": LEETCODE_QUERY, "variables": {"username": handle}},
        headers={"Referer": f"https://leetcode.com/u/{handle}/"},
    )
    mu = res.get("data", {}).get("matchedUser")
    if not mu:
        raise RuntimeError(f"LeetCode user '{handle}' not found")
    counts = {item["difficulty"]: int(item["count"]) for item in mu["submitStatsGlobal"]["acSubmissionNum"]}
    return {
        "handle": handle,
        "total": counts.get("All", 0),
        "easy": counts.get("Easy", 0),
        "medium": counts.get("Medium", 0),
        "hard": counts.get("Hard", 0),
        "ranking": int(mu["profile"].get("ranking") or 0),
    }


def fmt(val: Any) -> str:
    return f"{val:,}" if isinstance(val, int) else str(val)


# ---------------------------------------------------------------------------
# 1. Breach Protocol — Yellow Tab + Crimson Marker & Subtle Red Matrix Scanner
# ---------------------------------------------------------------------------
def render_contrib_svg(gh: dict[str, Any]) -> str:
    w, h = 880, 174
    weeks = gh["weeks"][-52:]
    grid_x, grid_y = 54, 54
    cell, col_step, row_step = 11.5, 15.5, 14

    rects = []
    months = []
    last_m = ""
    last_x = -100.0
    m_names = ["", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

    for wi, week in enumerate(weeks):
        x = grid_x + wi * col_step
        if week:
            dstr = week[0].get("date", "")
            if len(dstr) >= 7:
                ml = m_names[int(dstr[5:7])]
                if ml != last_m and wi < 50 and (x - last_x) >= 36:
                    months.append(
                        f'<text x="{x:.1f}" y="{grid_y - 7}" class="mono" font-size="8.8" letter-spacing="0.8" fill="{TEXT_MUTED}">{ml}</text>'
                    )
                    last_m = ml
                    last_x = x
        for di, day in enumerate(week[:7]):
            y = grid_y + di * row_step
            lvl = max(0, min(4, int(day.get("level", 0))))
            rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" fill="{CONTRIB_LEVELS[lvl]}"/>')

    legend = [
        f'<rect x="{748 + i * 14}" y="9" width="10" height="10" fill="{col}"/>'
        for i, col in enumerate(CONTRIB_LEVELS)
    ]

    total_str = (
        f'{gh["total_contributions"]:,} CONTRIBUTIONS IN THE LAST YEAR'
        if isinstance(gh["total_contributions"], int)
        else str(gh["total_contributions"])
    )

    defs = f"""
    <linearGradient id="matrixBeam" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{RED}" stop-opacity="0"/>
      <stop offset="85%" stop-color="{RED}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{RED}" stop-opacity="0.42"/>
    </linearGradient>
    <clipPath id="matrixClip">
      <rect x="{grid_x}" y="{grid_y}" width="{52 * col_step:.1f}" height="{7 * row_step:.1f}"/>
    </clipPath>
    """

    style = (
        card_enter_css(".card-enter", delay_s=0.12, duration_ms=680, offset_y=5)
        + """
    .breach-beam { animation: breachScan 11s linear infinite; }
    @keyframes breachScan {
      0% { transform: translateX(-40px); }
      100% { transform: translateX(835px); }
    }
    @media (prefers-reduced-motion: reduce) {
      .breach-beam { animation: none !important; opacity: 0 !important; }
    }
    """
    )

    body = f"""
  <g class="card-enter">
  <path d="{tabbed_panel_path(2, 2, w - 4, h - 4, tab_w=246, tab_h=22, cut=16)}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <polygon points="2,2 248,2 270,24 2,24" fill="{YELLOW}"/>
  <polygon points="245,2 250,2 272,24 267,24" fill="{RED}"/>
  <line x1="2" y1="24" x2="{w - 2}" y2="24" stroke="{BORDER_RED}" stroke-width="1"/>
  <rect x="14" y="9" width="5" height="9" fill="{RED}"/>
  <text x="26" y="17" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.3" fill="{TEXT_DARK}">
    03 // BREACH PROTOCOL
  </text>

  <text x="740" y="17" text-anchor="end" class="mono" font-size="8.5" letter-spacing="0.8" fill="{TEXT_MUTED}">IDLE</text>
  {''.join(legend)}
  <text x="822" y="17" class="mono" font-size="8.5" letter-spacing="0.8" fill="{YELLOW}">PEAK</text>
  <path d="M 862 24 L 878 24 L 878 38" fill="none" stroke="{RED}" stroke-width="1.6"/>

  <text x="44" y="{grid_y + 1 * row_step + 9.5:.1f}" text-anchor="end" class="mono" font-size="8.5" fill="{TEXT_MUTED}">0x1</text>
  <text x="44" y="{grid_y + 3 * row_step + 9.5:.1f}" text-anchor="end" class="mono" font-size="8.5" fill="{TEXT_MUTED}">0x3</text>
  <text x="44" y="{grid_y + 5 * row_step + 9.5:.1f}" text-anchor="end" class="mono" font-size="8.5" fill="{TEXT_MUTED}">0x5</text>

  {''.join(months)}
  {''.join(rects)}

  <g clip-path="url(#matrixClip)">
    <rect class="breach-beam" x="{grid_x}" y="{grid_y}" width="30" height="{7 * row_step:.1f}" fill="url(#matrixBeam)"/>
  </g>

  <rect x="54" y="157.5" width="5" height="5" fill="{RED}"/>
  <text x="65" y="164" class="mono" font-size="8.8" letter-spacing="1" fill="{TEXT_MUTED}">BUFFER // 52-WEEK COMMIT MATRIX</text>
  <text x="858" y="164" text-anchor="end" class="mono" font-size="9" font-weight="600" letter-spacing="0.9" fill="{YELLOW_SOFT}">{esc(total_str)}</text>
  </g>
    """
    return svg_wrap(w, h, body, "52-Week Contribution Graph — Breach Protocol Matrix", defs=defs, style=style)


# ---------------------------------------------------------------------------
# 2. Codeforces & LeetCode Daemon Cards — Yellow Tabs + Crimson Rails/Brackets
# ---------------------------------------------------------------------------
def render_codeforces_svg(cf: dict[str, Any]) -> str:
    w, h = 434, 118
    tiles = [
        ("RATING", fmt(cf["rating"]), YELLOW),
        ("MAX RATING", fmt(cf["max_rating"]), CYAN),
        ("SOLVED", fmt(cf["solved"]), TEXT_MAIN),
    ]
    tile_svg = []
    for i, (lbl, val, col) in enumerate(tiles):
        tx = 18 + i * 136
        tile_svg.append(
            f'<path d="{chamfer(tx, 42, 126, 60, cut=7, corners=("br",))}" fill="{SURFACE_SLOT}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>'
            f'<rect x="{tx}" y="42" width="2.5" height="22" fill="{RED}"/>'
            f'<text x="{tx + 13}" y="61" class="mono" font-size="8.8" font-weight="700" letter-spacing="1" fill="{TEXT_MUTED}">{lbl}</text>'
            f'<text x="{tx + 13}" y="89" class="num" font-size="21" font-weight="700" fill="{col}">{esc(val)}</text>'
        )

    style = card_enter_css(".card-enter", delay_s=0.24, duration_ms=680, offset_y=4)

    body = f"""
  <g class="card-enter">
  <path d="{tabbed_panel_path(2, 2, w - 4, h - 4, tab_w=204, tab_h=22, cut=14)}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <polygon points="2,2 206,2 228,24 2,24" fill="{YELLOW}"/>
  <polygon points="203,2 208,2 230,24 225,24" fill="{RED}"/>
  <line x1="2" y1="24" x2="{w - 2}" y2="24" stroke="{BORDER_RED}" stroke-width="1"/>
  <rect x="14" y="9" width="5" height="9" fill="{RED}"/>
  <text x="26" y="17" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.2" fill="{TEXT_DARK}">
    DAEMON // CODEFORCES
  </text>
  <text x="414" y="16.5" text-anchor="end" class="mono" font-size="9.5" font-weight="700" letter-spacing="0.8" fill="{RED}">
    [{esc(cf["rank"]).upper()}]
  </text>
  <path d="M 418 24 L 432 24 L 432 38" fill="none" stroke="{RED}" stroke-width="1.6"/>

  {''.join(tile_svg)}
  </g>
    """
    return svg_wrap(w, h, body, f"Codeforces Daemon — {cf['handle']}", style=style)


def render_leetcode_svg(lc: dict[str, Any]) -> str:
    w, h = 434, 118
    easy = lc["easy"] if isinstance(lc["easy"], int) else 0
    med = lc["medium"] if isinstance(lc["medium"], int) else 0
    hard = lc["hard"] if isinstance(lc["hard"], int) else 0
    denom = max(1, easy + med + hard)

    n_slots = 16
    bar_svg = []
    if easy + med + hard > 0:
        es = round(n_slots * easy / denom)
        ms = round(n_slots * med / denom)
        hs = max(0, n_slots - es - ms)
        cols = [CYAN] * es + [YELLOW] * ms + [RED] * hs
    else:
        cols = [SURFACE_SLOT] * n_slots

    for bi, col in enumerate(cols[:n_slots]):
        bx = 160 + bi * 15.8
        bar_svg.append(
            f'<polygon points="{bx + 3:.1f},85 {bx + 14.5:.1f},85 {bx + 11.5:.1f},96 {bx:.1f},96" fill="{col}"/>'
        )

    rank_str = f'RANK #{lc["ranking"]:,}' if isinstance(lc["ranking"], int) and lc["ranking"] > 0 else "U/YSFW"

    style = card_enter_css(".card-enter", delay_s=0.36, duration_ms=680, offset_y=4)

    body = f"""
  <g class="card-enter">
  <path d="{tabbed_panel_path(2, 2, w - 4, h - 4, tab_w=192, tab_h=22, cut=14)}"
        fill="{SURFACE}" stroke="{BORDER_QUIET}" stroke-width="1.2"/>
  <polygon points="2,2 194,2 216,24 2,24" fill="{YELLOW}"/>
  <polygon points="191,2 196,2 218,24 213,24" fill="{RED}"/>
  <line x1="2" y1="24" x2="{w - 2}" y2="24" stroke="{BORDER_RED}" stroke-width="1"/>
  <rect x="14" y="9" width="5" height="9" fill="{RED}"/>
  <text x="26" y="17" class="mono" font-size="10.5" font-weight="800" letter-spacing="1.2" fill="{TEXT_DARK}">
    DAEMON // LEETCODE
  </text>
  <text x="414" y="16.5" text-anchor="end" class="mono" font-size="9.5" font-weight="700" letter-spacing="0.8" fill="{RED}">
    [{esc(rank_str)}]
  </text>
  <path d="M 418 24 L 432 24 L 432 38" fill="none" stroke="{RED}" stroke-width="1.6"/>

  <path d="{chamfer(18, 42, 126, 60, cut=7, corners=('br',))}" fill="{SURFACE_SLOT}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <rect x="18" y="42" width="2.5" height="22" fill="{RED}"/>
  <text x="31" y="61" class="mono" font-size="8.8" font-weight="700" letter-spacing="1" fill="{TEXT_MUTED}">TOTAL SOLVED</text>
  <text x="31" y="89" class="num" font-size="21" font-weight="700" fill="{YELLOW}">{esc(fmt(lc["total"]))}</text>

  <text x="160" y="64" class="mono" font-size="10" font-weight="700" fill="{CYAN}">E <tspan font-size="14" fill="{TEXT_MAIN}">{esc(fmt(lc["easy"]))}</tspan></text>
  <text x="248" y="64" class="mono" font-size="10" font-weight="700" fill="{YELLOW}">M <tspan font-size="14" fill="{TEXT_MAIN}">{esc(fmt(lc["medium"]))}</tspan></text>
  <text x="338" y="64" class="mono" font-size="10" font-weight="700" fill="{RED}">H <tspan font-size="14" fill="{TEXT_MAIN}">{esc(fmt(lc["hard"]))}</tspan></text>
  {''.join(bar_svg)}
  </g>
    """
    return svg_wrap(w, h, body, f"LeetCode Daemon — {lc['handle']}", style=style)


def build_seed_data() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    today = dt.date(2026, 12, 27)
    start = today - dt.timedelta(days=52 * 7 - 1)
    weeks = []
    cur = start
    for wi in range(52):
        days = []
        for di in range(7):
            lvl = 0
            if (wi * 5 + di * 3) % 17 == 0:
                lvl = 1
            elif (wi * 7 + di * 2) % 29 == 0:
                lvl = 2
            elif (wi * 11 + di * 5) % 43 == 0:
                lvl = 3
            elif (wi * 13 + di * 7) % 67 == 0:
                lvl = 4
            days.append({"date": cur.isoformat(), "count": 0, "level": lvl})
            cur += dt.timedelta(days=1)
        weeks.append(days)

    gh_seed = {
        "total_contributions": "RUN WORKFLOW (stats.yml) FOR LIVE SYNC",
        "weeks": weeks,
    }
    cf_seed = {"handle": CF_HANDLE, "rank": "Syncing", "rating": "—", "max_rating": "—", "solved": "—"}
    lc_seed = {"handle": LC_HANDLE, "total": "—", "easy": "—", "medium": "—", "hard": "—", "ranking": 0}
    return gh_seed, cf_seed, lc_seed


def main() -> int:
    parser = argparse.ArgumentParser(description="Update live Cyberpunk 2077 HUD SVGs for ysfw/ysfw.")
    parser.add_argument("--seed", action="store_true", help="Render initial snapshot SVGs offline.")
    args = parser.parse_args()

    if args.seed:
        gh, cf, lc = build_seed_data()
        (ASSETS_DIR / "contrib.svg").write_text(render_contrib_svg(gh), encoding="utf-8")
        (ASSETS_DIR / "codeforces.svg").write_text(render_codeforces_svg(cf), encoding="utf-8")
        (ASSETS_DIR / "leetcode.svg").write_text(render_leetcode_svg(lc), encoding="utf-8")
        print("Rendered seed live SVGs (v10).")
        return 0

    exit_code = 0
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        try:
            gh = fetch_github_contrib(GITHUB_USER, token)
            (ASSETS_DIR / "contrib.svg").write_text(render_contrib_svg(gh), encoding="utf-8")
            print("Updated contrib.svg.")
        except Exception as exc:
            print(f"[warn] GitHub contrib fetch failed (keeping existing SVG): {exc}", file=sys.stderr)
            exit_code = 1

    try:
        cf = fetch_codeforces(CF_HANDLE)
        (ASSETS_DIR / "codeforces.svg").write_text(render_codeforces_svg(cf), encoding="utf-8")
        print("Updated codeforces.svg.")
    except Exception as exc:
        print(f"[warn] Codeforces fetch failed: {exc}", file=sys.stderr)

    try:
        lc = fetch_leetcode(LC_HANDLE)
        (ASSETS_DIR / "leetcode.svg").write_text(render_leetcode_svg(lc), encoding="utf-8")
        print("Updated leetcode.svg.")
    except Exception as exc:
        print(f"[warn] LeetCode fetch failed: {exc}", file=sys.stderr)

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
