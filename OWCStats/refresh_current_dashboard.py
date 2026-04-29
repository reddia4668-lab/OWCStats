from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DASHBOARD_PATH = ROOT / "owcstats_current_dashboard.html"
ROSTER_PATH = ROOT / "TEAM_ROSTERS_2026.md"

POSTSEASON_QUALIFIER_PERIOD = "Seeding Decider & LCQ"
PERIODS = ["Week 1", "Week 2", "Week 3", "Week 4", POSTSEASON_QUALIFIER_PERIOD, "Playoff"]

KNOWN_TEAMS = {
    "Cheeseburger",
    "Crazy Raccoon",
    "New Era",
    "ONSIDE GAMING",
    "Poker Face",
    "T1",
    "Team Falcons",
    "ZAN Esports",
    "ZETA DIVISION",
}

SPECIAL_PHASE_PATTERNS = [
    (
        POSTSEASON_QUALIFIER_PERIOD,
        re.compile(r"SEEDING[_ ]DECIDER|SEEDING[_ ]DECIDE|\bLCQ\b|LAST[_ ]CHANCE", re.IGNORECASE),
    ),
    ("Playoff", re.compile(r"PLAYOFF|PLAY[_ ]OFF|REGIONAL[_ ]PLAYOFF", re.IGNORECASE)),
]


def parse_elapsed_to_minutes(text: str) -> float:
    minutes, seconds = text.split(":")
    return int(minutes) + int(seconds) / 60.0


def load_canonical_names() -> dict[tuple[str, str], str]:
    text = ROSTER_PATH.read_text(encoding="utf-8")
    match = re.search(r"```json\s*(\[.*?\])\s*```", text, re.DOTALL)
    if not match:
        return {}

    records = json.loads(match.group(1))
    canonical: dict[tuple[str, str], str] = {}
    for record in records:
        team = str(record["team_name"])
        player = str(record["player_id"])
        canonical[(team, player.lower())] = player
    return canonical


def infer_period(path: Path, text: str) -> str | None:
    name = path.stem
    week_match = re.search(r"WEEK(\d+)|Week\s+(\d+)", name + "\n" + text[:300], re.IGNORECASE)
    if week_match:
        week_number = week_match.group(1) or week_match.group(2)
        return f"Week {int(week_number)}"

    haystack = f"{name}\n{text[:1000]}"
    for label, pattern in SPECIAL_PHASE_PATTERNS:
        if pattern.search(haystack):
            return label
    return None


def parse_review_file(path: Path) -> tuple[str | None, list[dict[str, object]]]:
    text = path.read_text(encoding="utf-8")
    period = infer_period(path, text)
    if period not in PERIODS:
        return None, []

    rows: list[dict[str, object]] = []
    current_elapsed = 0.0
    current_team: str | None = None
    in_table = False

    for line in text.splitlines():
        stripped = line.strip()

        elapsed_match = re.match(r"- Elapsed time: `([^`]+)`", stripped)
        if elapsed_match:
            current_elapsed = parse_elapsed_to_minutes(elapsed_match.group(1))
            continue

        team_match = re.match(r"### (.+)", stripped)
        if team_match:
            team = team_match.group(1).strip()
            current_team = team if team in KNOWN_TEAMS else None
            in_table = False
            continue

        if stripped.startswith("| Player | Role |"):
            in_table = current_team is not None and current_elapsed > 0
            continue

        if in_table and stripped.startswith("| ---"):
            continue

        if in_table and stripped.startswith("|"):
            cols = [col.strip() for col in stripped.strip("|").split("|")]
            if len(cols) != 8 or current_team is None:
                continue
            if cols[0].startswith("---"):
                continue
            player, role, e, a, d, dmg, healing, mit = cols
            rows.append(
                {
                    "Team": current_team,
                    "Player": player,
                    "Role": role,
                    "Minutes": current_elapsed,
                    "E": int(e.replace(",", "")),
                    "A": int(a.replace(",", "")),
                    "D": int(d.replace(",", "")),
                    "DMG": int(dmg.replace(",", "")),
                    "H": int(healing.replace(",", "")),
                    "MIT": int(mit.replace(",", "")),
                }
            )
            continue

        if in_table and not stripped.startswith("|"):
            in_table = False

    return period, rows


def aggregate_period_rows(raw_rows: list[dict[str, object]], canonical: dict[tuple[str, str], str]) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str], dict[str, object]] = defaultdict(
        lambda: {
            "Team": "",
            "Player": "",
            "Role": "",
            "E": 0,
            "A": 0,
            "D": 0,
            "DMG": 0,
            "H": 0,
            "MIT": 0,
            "Appearances": 0,
            "Minutes": 0.0,
        }
    )

    for row in raw_rows:
        team = str(row["Team"])
        player = canonical.get((team, str(row["Player"]).lower()), str(row["Player"]))
        role = str(row["Role"])
        key = (team, player, role)
        entry = grouped[key]
        entry["Team"] = team
        entry["Player"] = player
        entry["Role"] = role
        entry["Appearances"] = int(entry["Appearances"]) + 1
        entry["Minutes"] = float(entry["Minutes"]) + float(row["Minutes"])
        for stat in ("E", "A", "D", "DMG", "H", "MIT"):
            entry[stat] = int(entry[stat]) + int(row[stat])

    aggregated: list[dict[str, object]] = []
    for key in sorted(grouped, key=lambda item: (item[0], item[1].lower(), item[2])):
        row = grouped[key]
        minutes = float(row["Minutes"])
        deaths = int(row["D"])
        elims = int(row["E"])
        assists = int(row["A"])
        damage = int(row["DMG"])
        healing = int(row["H"])
        mitigation = int(row["MIT"])
        aggregated.append(
            {
                "Team": row["Team"],
                "Player": row["Player"],
                "Role": row["Role"],
                "E": elims,
                "A": assists,
                "D": deaths,
                "DMG": damage,
                "H": healing,
                "MIT": mitigation,
                "Appearances": int(row["Appearances"]),
                "Minutes": round(minutes, 4),
                "E/10": round(elims / minutes * 10, 4),
                "A/10": round(assists / minutes * 10, 4),
                "D/10": round(deaths / minutes * 10, 4),
                "E/D": round(elims / deaths, 4) if deaths else 0.0,
                "DMG/10": round(damage / minutes * 10, 4),
                "H/10": round(healing / minutes * 10, 4),
                "MIT/10": round(mitigation / minutes * 10, 4),
            }
        )
    return aggregated


def build_period_rows() -> dict[str, list[dict[str, object]]]:
    canonical = load_canonical_names()
    raw_by_period: dict[str, list[dict[str, object]]] = {period: [] for period in PERIODS}

    for path in sorted(ROOT.glob("OWCS_KOREA_2026_*_STATS_REVIEW.md")):
        period, rows = parse_review_file(path)
        if period is None:
            continue
        raw_by_period[period].extend(rows)

    return {
        period: aggregate_period_rows(raw_by_period[period], canonical)
        for period in PERIODS
    }


def update_dashboard(period_rows: dict[str, list[dict[str, object]]]) -> None:
    html = DASHBOARD_PATH.read_text(encoding="utf-8")
    periods_json = json.dumps(PERIODS, ensure_ascii=False, separators=(",", ":"))
    rows_json = json.dumps(period_rows, ensure_ascii=False, separators=(",", ":"))

    html = re.sub(r"const PERIODS = \[.*?\];", f"const PERIODS = {periods_json};", html, count=1)
    html = re.sub(r"const PERIOD_ROWS = \{.*?\};", f"const PERIOD_ROWS = {rows_json};", html, count=1, flags=re.DOTALL)
    DASHBOARD_PATH.write_text(html, encoding="utf-8")


def main() -> None:
    period_rows = build_period_rows()
    update_dashboard(period_rows)
    for period in PERIODS:
        print(f"{period}: {len(period_rows[period])} rows")


if __name__ == "__main__":
    main()
