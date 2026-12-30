#!/usr/bin/env python3
"""Generate the animated contribution-activity graph for a GitHub user.

Fetches the contribution calendar + stats via the GitHub GraphQL API and writes:
  - data/activity.json          structured snapshot of the fetched data
  - assets/activity-graph.svg   self-contained animated SVG (CSS animations only,
                                works inside GitHub README <img> embeds)

Token resolution: GH_TOKEN or GITHUB_TOKEN environment variable, otherwise
`gh auth token` (local convenience). If the token belongs to the target user,
the calendar includes private contributions; otherwise it is the public view.

Usage:
    python scripts/generate_activity_graph.py
    python scripts/generate_activity_graph.py --user notsoravii
"""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SVG = ROOT / "assets" / "activity-graph.svg"
DEFAULT_JSON = ROOT / "data" / "activity.json"
DEFAULT_USER = "notsoravii"

QUERY = """
query($login: String!) {
  viewer { login }
  user(login: $login) {
    login
    name
    avatarUrl(size: 96)
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
      restrictedContributionsCount
      totalCommitContributions
      totalIssueContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalRepositoryContributions
    }
  }
}
"""

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# --------------------------------------------------------------------------- #
# Data fetching
# --------------------------------------------------------------------------- #

def resolve_token() -> str:
    for env in ("GH_TOKEN", "GITHUB_TOKEN"):
        token = os.environ.get(env, "").strip()
        if token:
            return token
    try:
        proc = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=15)
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return ""


def run_query(query: str, variables: dict, token: str) -> dict:
    if not token:
        raise RuntimeError(
            "No GitHub token found. Set GH_TOKEN / GITHUB_TOKEN or log in with `gh auth login`."
        )
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "activity-graph-generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"GitHub API HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach GitHub API: {exc.reason}") from exc
    if payload.get("errors"):
        raise RuntimeError(f"GitHub GraphQL error: {payload['errors'][0].get('message', payload['errors'])}")
    if not payload.get("data", {}).get("user"):
        raise RuntimeError(f"GitHub user not found: {variables.get('login')}")
    return payload["data"]


# --------------------------------------------------------------------------- #
# Processing
# --------------------------------------------------------------------------- #

def build_activity(data: dict, username: str, now: datetime) -> dict:
    viewer = (data.get("viewer") or {}).get("login") or ""
    user = data["user"]
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    today = now.date()

    weeks: list[dict] = []
    days: list[dict] = []
    for week in cal["weeks"]:
        wdays = []
        for d in week["contributionDays"]:
            if date.fromisoformat(d["date"]) > today:
                continue
            wdays.append({"date": d["date"], "count": int(d["contributionCount"])})
        if not wdays:
            continue
        weeks.append({
            "week_start": wdays[0]["date"],
            "count": sum(d["count"] for d in wdays),
            "days": wdays,
        })
        days.extend(wdays)

    if not days:
        raise RuntimeError("Contribution calendar is empty")

    counts = [d["count"] for d in days]

    # Current streak (today with 0 still counts as "in progress" -> look back from yesterday)
    i = len(counts) - 1
    if i > 0 and counts[i] == 0:
        i -= 1
    current = 0
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1

    # Longest streak
    longest = 0
    longest_range = (days[0]["date"], days[0]["date"])
    run = 0
    run_start = 0
    for idx, c in enumerate(counts):
        if c > 0:
            if run == 0:
                run_start = idx
            run += 1
            if run > longest:
                longest = run
                longest_range = (days[run_start]["date"], days[idx]["date"])
        else:
            run = 0

    best = max(days, key=lambda d: d["count"])

    # restrictedContributionsCount > 0 means the response includes private
    # contributions (the calendar total then covers public + private work).
    restricted = int(cc.get("restrictedContributionsCount") or 0)
    includes_private = restricted > 0

    return {
        "username": user.get("login") or username,
        "name": user.get("name") or "",
        "updated": now.strftime("%Y-%m-%d"),
        "viewer": viewer,
        "includes_private": includes_private,
        "window": {"start": days[0]["date"], "end": days[-1]["date"]},
        "stats": {
            "contributions": int(cal.get("totalContributions") or 0),
            "commits": int(cc.get("totalCommitContributions") or 0),
            "issues": int(cc.get("totalIssueContributions") or 0),
            "pull_requests": int(cc.get("totalPullRequestContributions") or 0),
            "reviews": int(cc.get("totalPullRequestReviewContributions") or 0),
            "repositories": int(cc.get("totalRepositoryContributions") or 0),
            "restricted": int(cc.get("restrictedContributionsCount") or 0),
        },
        "streaks": {
            "current": current,
            "longest": longest,
            "longest_start": longest_range[0],
            "longest_end": longest_range[1],
        },
        "best_day": {"date": best["date"], "count": best["count"]},
        "weekly": [{"week_start": w["week_start"], "count": w["count"]} for w in weeks],
        "days": days,
    }


# --------------------------------------------------------------------------- #
# SVG rendering
# --------------------------------------------------------------------------- #

def esc(text: object) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def fmt_int(n: int) -> str:
    return f"{int(n):,}"


def parse_day(iso: str) -> date:
    return date.fromisoformat(iso)


def fmt_day(iso: str) -> str:
    d = parse_day(iso)
    return f"{MONTHS[d.month - 1]} {d.day}"


def nice_step(raw: float) -> int:
    if raw <= 0:
        return 1
    exp = math.floor(math.log10(raw))
    base = 10 ** exp
    for m in (1, 2, 5, 10):
        if raw <= m * base + 1e-9:
            return int(m * base)
    return int(10 * base)


def render_svg(activity: dict) -> str:
    W, H = 900, 470
    LEFT, RIGHT = 32, 868
    P_LEFT, P_RIGHT = 64, 868
    P_TOP, P_BOTTOM = 104, 318
    P_W = P_RIGHT - P_LEFT
    P_H = P_BOTTOM - P_TOP

    user = activity["username"]
    stats = activity["stats"]
    streaks = activity["streaks"]
    total = stats["contributions"]
    weekly = [w["count"] for w in activity["weekly"]]
    n = len(weekly)
    max_week = max(weekly) if weekly else 0

    step = nice_step(max_week / 4) if max_week else 1
    top_tick = max(step, math.ceil(max_week / step) * step)
    ticks = list(range(0, top_tick + 1, step))

    slot = P_W / n
    bar_w = max(3.0, slot * 0.62)

    start_d = parse_day(activity["window"]["start"])
    end_d = parse_day(activity["window"]["end"])
    updated = parse_day(activity["updated"])
    visibility = "public + private" if activity["includes_private"] else "public"

    title = f"@{user} · contribution activity"
    subtitle = (
        f"{fmt_day(activity['window']['start'])}, {start_d.year} – {fmt_day(activity['window']['end'])}, {end_d.year}"
        f" · updated {MONTHS[updated.month - 1]} {updated.day}, {updated.year} · {visibility}"
    )

    out: list[str] = []
    add = out.append

    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ag-title ag-desc">')
    add(f'  <title id="ag-title">{esc(title)}</title>')
    add(f'  <desc id="ag-desc">Animated chart of {total} GitHub contributions over the last 12 months: weekly bars, cumulative line and summary stats.</desc>')
    add("  <defs>")
    add('    <linearGradient id="barGrad" x1="0" y1="0" x2="0" y2="1">')
    add('      <stop offset="0%" stop-color="#3fb950"/>')
    add('      <stop offset="100%" stop-color="#1a7f37"/>')
    add("    </linearGradient>")
    add('    <linearGradient id="cumGrad" x1="0" y1="0" x2="0" y2="1">')
    add('      <stop offset="0%" stop-color="#8250df" stop-opacity="0.16"/>')
    add('      <stop offset="100%" stop-color="#8250df" stop-opacity="0"/>')
    add("    </linearGradient>")
    add('    <linearGradient id="shimGrad" x1="0" y1="0" x2="1" y2="0">')
    add('      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>')
    add('      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.55"/>')
    add('      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>')
    add("    </linearGradient>")
    add(f'    <clipPath id="plotClip"><rect x="{P_LEFT - 2}" y="{P_TOP - 14}" width="{P_W + 4}" height="{P_H + 16}" rx="6"/></clipPath>')
    add("  </defs>")
    add("  <style>")
    add("""    text { font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; }
    .fade { animation: fadein .7s ease backwards; }
    .bar { transform-box: view-box; animation: grow .85s cubic-bezier(.22,1,.36,1) backwards; }
    @keyframes grow { from { transform: scaleY(0); opacity: .35; } to { transform: scaleY(1); opacity: 1; } }
    .cum { stroke-dasharray: 1; stroke-dashoffset: 0; animation: draw 2s cubic-bezier(.4,0,.2,1) .85s backwards; }
    @keyframes draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
    .cum-area { animation: fadein 1.2s ease 2.3s backwards; }
    .cum-dot { animation: fadein .4s ease 2.8s backwards; }
    .ping { transform-box: view-box; opacity: 0; animation: ping 2.6s ease-out 3.2s infinite; }
    @keyframes ping { 0% { transform: scale(.6); opacity: .6; } 60%, 100% { transform: scale(3.4); opacity: 0; } }
    .pop { animation: pop .55s cubic-bezier(.22,1,.36,1) backwards; }
    @keyframes pop { from { opacity: 0; transform: translateY(6px); } }
    .card { animation: rise .55s cubic-bezier(.22,1,.36,1) backwards; }
    @keyframes rise { from { opacity: 0; transform: translateY(10px); } }
    .shimmer { opacity: 0; animation: sweep 7s ease-in-out 2.8s infinite; }
    @keyframes sweep { 0% { transform: translateX(0); opacity: 0; } 6% { opacity: .5; } 26% { transform: translateX(950px); opacity: 0; } 100% { transform: translateX(950px); opacity: 0; } }
    @keyframes fadein { from { opacity: 0; } }
    @media (prefers-reduced-motion: reduce) {
      .fade, .bar, .cum, .cum-area, .cum-dot, .ping, .pop, .card, .shimmer { animation: none !important; }
      .ping, .shimmer { opacity: 0 !important; }
      .cum { stroke-dashoffset: 0 !important; }
    }""")
    add("  </style>")
    add(f'  <rect width="{W}" height="{H}" fill="#ffffff"/>')

    # ---- Header -----------------------------------------------------------
    add(f'  <text x="{LEFT}" y="36" font-size="21" font-weight="700" fill="#1f2328" class="fade">{esc(title)}</text>')
    add(f'  <text x="{LEFT}" y="56" font-size="11" fill="#57606a" class="fade" style="animation-delay:120ms">{esc(subtitle)}</text>')
    add(f'  <text x="{RIGHT}" y="42" text-anchor="end" font-size="34" font-weight="700" fill="#1a7f37" class="fade" style="animation-delay:200ms">{fmt_int(total)}</text>')
    add(f'  <text x="{RIGHT}" y="60" text-anchor="end" font-size="11" fill="#57606a" class="fade" style="animation-delay:260ms">contributions</text>')

    # ---- Legend -----------------------------------------------------------
    add(f'  <rect x="{P_LEFT}" y="79" width="9" height="9" rx="2" fill="url(#barGrad)"/>')
    add(f'  <text x="{P_LEFT + 14}" y="87" font-size="10.5" fill="#57606a">weekly contributions</text>')
    lx = P_LEFT + 168
    add(f'  <line x1="{lx}" y1="84" x2="{lx + 18}" y2="84" stroke="#8250df" stroke-width="2.5" stroke-linecap="round"/>')
    add(f'  <circle cx="{lx + 18}" cy="84" r="3" fill="#8250df"/>')
    add(f'  <text x="{lx + 26}" y="87" font-size="10.5" fill="#57606a">cumulative</text>')

    # ---- Grid + y labels --------------------------------------------------
    for t in ticks:
        y = P_BOTTOM - (t / top_tick) * P_H
        dash = ' stroke-dasharray="4 4"' if t else ""
        add(f'  <line x1="{P_LEFT}" y1="{y:.1f}" x2="{P_RIGHT}" y2="{y:.1f}" stroke="#d0d7de" stroke-width="1"{dash}/>')
        add(f'  <text x="{P_LEFT - 8}" y="{y + 3.5:.1f}" text-anchor="end" font-size="10" fill="#8c959f">{fmt_int(t)}</text>')

    # ---- Bars -------------------------------------------------------------
    cumulative: list[float] = []
    running = 0.0
    peak_i = max(range(n), key=lambda i: weekly[i]) if n else -1
    bar_svg: list[str] = []
    for i, count in enumerate(weekly):
        cx = P_LEFT + (i + 0.5) * slot
        x = cx - bar_w / 2
        delay = 60 + i * 11
        if count <= 0:
            bar_svg.append(f'<rect x="{x:.1f}" y="{P_BOTTOM - 2}" width="{bar_w:.1f}" height="2" rx="1" fill="#eaeef2"/>')
        else:
            h = (count / top_tick) * P_H
            y = P_BOTTOM - h
            bar_svg.append(
                f'<rect class="bar" x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" rx="{min(3.0, bar_w / 2):.1f}" '
                f'fill="url(#barGrad)" style="transform-origin:{cx:.1f}px {P_BOTTOM}px; animation-delay:{delay}ms"/>'
            )
        running += count
        cumulative.append(running)

    add('  <g clip-path="url(#plotClip)">')
    out.extend(bar_svg)

    # ---- Cumulative area + line ------------------------------------------
    if total > 0 and n:
        pts = [(P_LEFT, float(P_BOTTOM))]
        for i, cum in enumerate(cumulative):
            cx = P_LEFT + (i + 0.5) * slot
            cy = P_BOTTOM - (cum / total) * P_H * 0.97
            pts.append((cx, cy))
        line_d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        end_x, end_y = pts[-1]
        area_d = f"{line_d} L {end_x:.1f} {P_BOTTOM} L {P_LEFT} {P_BOTTOM} Z"
        add(f'    <path class="cum-area" d="{area_d}" fill="url(#cumGrad)"/>')
        add(f'    <path class="cum" d="{line_d}" fill="none" stroke="#8250df" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/>')
    add(f'    <rect class="shimmer" x="{P_LEFT - 130}" y="{P_TOP - 14}" width="130" height="{P_H + 16}" fill="url(#shimGrad)"/>')
    add("  </g>")

    if total > 0 and n:
        add(f'  <circle class="ping" cx="{end_x:.1f}" cy="{end_y:.1f}" r="5" fill="none" stroke="#8250df" stroke-width="2" style="transform-origin:{end_x:.1f}px {end_y:.1f}px"/>')
        add(f'  <circle class="cum-dot" cx="{end_x:.1f}" cy="{end_y:.1f}" r="4.5" fill="#8250df" stroke="#ffffff" stroke-width="1.5"/>')

    # ---- Peak annotation --------------------------------------------------
    if peak_i >= 0 and weekly[peak_i] > 0:
        cx_peak = P_LEFT + (peak_i + 0.5) * slot
        h_peak = (weekly[peak_i] / top_tick) * P_H
        y_peak = P_BOTTOM - h_peak
        lx_peak = min(max(cx_peak, P_LEFT + 58), P_RIGHT - 84)
        week_day = activity["weekly"][peak_i]["week_start"]
        add(
            f'  <text class="pop" x="{lx_peak:.1f}" y="{y_peak - 7:.1f}" text-anchor="middle" font-size="10.5" font-weight="600" '
            f'fill="#1a7f37" style="animation-delay:{60 + peak_i * 11 + 900}ms">+{weekly[peak_i]} · week of {esc(fmt_day(week_day))}</text>'
        )

    # ---- X labels (months) ------------------------------------------------
    # Group weeks into month segments; skip tiny partial segments (e.g. the
    # 1-week tail of the starting month) so every month gets a readable label.
    segments: list[dict] = []
    for i, w in enumerate(activity["weekly"]):
        d = parse_day(w["week_start"])
        key = (d.year, d.month)
        if not segments or segments[-1]["key"] != key:
            segments.append({"key": key, "year": d.year, "month": d.month, "start": i, "weeks": 0})
        segments[-1]["weeks"] += 1
    last_label_x = -999.0
    for seg in segments:
        if seg["weeks"] < 3 and len(segments) > 1:
            continue
        cx = P_LEFT + (seg["start"] + 0.5) * slot
        if cx - last_label_x < 40:
            continue
        label = MONTHS[seg["month"] - 1] if seg["month"] != 1 else f"Jan '{str(seg['year'])[2:]}"
        add(f'  <text class="fade" x="{cx:.1f}" y="{P_BOTTOM + 18}" text-anchor="middle" font-size="10.5" fill="#57606a" style="animation-delay:700ms">{label}</text>')
        last_label_x = cx

    # ---- Stat cards -------------------------------------------------------
    card_top, card_h, gap = 348, 94, 8
    card_w = (RIGHT - LEFT - 5 * gap) / 6
    cur = streaks["current"]
    cards = [
        (fmt_int(total), "CONTRIBUTIONS", "last 12 months"),
        (fmt_int(stats["commits"]), "COMMITS", "last 12 months"),
        (fmt_int(stats["issues"]), "ISSUES OPENED", "last 12 months"),
        (fmt_int(stats["pull_requests"]), "PULL REQUESTS", "last 12 months"),
        (fmt_int(stats["reviews"]), "REVIEWS", "last 12 months"),
        (f"{streaks['longest']} days", "LONGEST STREAK", f"current: {cur} day{'s' if cur != 1 else ''}"),
    ]
    for i, (value, label, sub) in enumerate(cards):
        x = LEFT + i * (card_w + gap)
        cx = x + card_w / 2
        delay = 1250 + i * 70
        add(f'  <g class="card" style="animation-delay:{delay}ms">')
        add(f'    <rect x="{x:.1f}" y="{card_top}" width="{card_w:.1f}" height="{card_h}" rx="10" fill="#f6f8fa" stroke="#d0d7de" stroke-width="1"/>')
        add(f'    <text x="{cx:.1f}" y="{card_top + 38}" text-anchor="middle" font-size="20" font-weight="700" fill="#1f2328">{esc(value)}</text>')
        add(f'    <text x="{cx:.1f}" y="{card_top + 59}" text-anchor="middle" font-size="9.5" font-weight="600" letter-spacing="0.7" fill="#57606a">{esc(label)}</text>')
        add(f'    <text x="{cx:.1f}" y="{card_top + 76}" text-anchor="middle" font-size="9.5" fill="#8c959f">{esc(sub)}</text>')
        add("  </g>")

    add("</svg>")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate the animated GitHub contribution activity graph.")
    p.add_argument("--user", default=DEFAULT_USER, help=f"GitHub username (default: {DEFAULT_USER})")
    p.add_argument("--svg", type=Path, default=DEFAULT_SVG, help="output SVG path")
    p.add_argument("--json", type=Path, default=DEFAULT_JSON, help="output JSON snapshot path")
    p.add_argument("--token", default="", help="GitHub token (default: GH_TOKEN/GITHUB_TOKEN env or `gh auth token`)")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    token = args.token.strip() or resolve_token()
    now = datetime.now(timezone.utc).replace(microsecond=0)
    try:
        data = run_query(QUERY, {"login": args.user}, token)
        activity = build_activity(data, args.user, now)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    svg = render_svg(activity)
    args.svg.parent.mkdir(parents=True, exist_ok=True)
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.svg.write_text(svg, encoding="utf-8")
    args.json.write_text(json.dumps(activity, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    s = activity["stats"]
    print(
        f"Wrote {args.svg} and {args.json} — {s['contributions']:,} contributions "
        f"({'public + private' if activity['includes_private'] else 'public'}; "
        f"viewer={activity['viewer']}, restricted={s['restricted']}), "
        f"current streak {activity['streaks']['current']}d, longest {activity['streaks']['longest']}d, "
        f"best day {activity['best_day']['date']} (+{activity['best_day']['count']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
