from __future__ import annotations

import json
import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DASHBOARD_PATH = ROOT / "owcstats_global_dashboard.html"
CLEANED_EMEA_NA_PLAYER_STATS_PATH = ROOT / "EMEA_NA_PLAYER_STATS_CLEANED.csv"

POSTSEASON_QUALIFIER_PERIOD = "Seeding Decider & LCQ"
PERIODS = ["Week 1", "Week 2", "Week 3", "Week 4", POSTSEASON_QUALIFIER_PERIOD, "Playoff"]

REGIONS = {
    "KR": {
        "label": "KR",
        "pattern": "OWCS_KOREA_2026_*_STATS_REVIEW.md",
        "roster": "TEAM_ROSTERS_2026.md",
        "teams": {
            "Cheeseburger",
            "Crazy Raccoon",
            "New Era",
            "ONSIDE GAMING",
            "Poker Face",
            "T1",
            "Team Falcons",
            "ZAN Esports",
            "ZETA DIVISION",
        },
    },
    "NA": {
        "label": "NA",
        "pattern": "OWCS_NA_2026_*_STATS_REVIEW.md",
        "roster": "OWCS_NA_2026_TEAM_ROSTERS.md",
        "teams": {
            "Dallas Fuel",
            "Disguised",
            "Extinction",
            "LuneX Gaming",
            "Spacestation Gaming",
            "Team Liquid",
        },
    },
    "EMEA": {
        "label": "EMEA",
        "pattern": "OWCS_EMEA_2026_*_STATS_REVIEW.md",
        "roster": "OWCS_EMEA_2026_TEAM_ROSTERS.md",
        "teams": {
            "Al Qadsiah",
            "Anyone's Legend",
            "Geekay Esports",
            "Team Peps",
            "Twisted Minds",
            "Virtus.pro",
        },
    },
}

TRUSTED_PLAYER_STAT_REGIONS = {"KR", "NA", "EMEA"}
CLEANED_PLAYER_STAT_REGIONS = {"NA", "EMEA"}
PLAYER_STAT_DATA_NOTES = {
    "KR": "KR uses the reviewed markdown player-stat tables.",
    "NA": "NA uses EMEA_NA_PLAYER_STATS_CLEANED.csv after row-level re-OCR verification.",
    "EMEA": "EMEA uses EMEA_NA_PLAYER_STATS_CLEANED.csv after row-level re-OCR verification and one manual image review override.",
}

SPECIAL_PHASE_PATTERNS = [
    (
        POSTSEASON_QUALIFIER_PERIOD,
        re.compile(r"SEEDING[_ ]DECIDER|SEEDING[_ ]DECIDE|\bLCQ\b|LAST[_ ]CHANCE", re.IGNORECASE),
    ),
    ("Playoff", re.compile(r"PLAYOFF|PLAY[_ ]OFF|REGIONAL[_ ]PLAYOFF", re.IGNORECASE)),
]

TEAM_COLORS = {
    "Cheeseburger": "#f59e0b",
    "Crazy Raccoon": "#d946ef",
    "New Era": "#22c55e",
    "ONSIDE GAMING": "#38bdf8",
    "Poker Face": "#f97316",
    "T1": "#ef4444",
    "Team Falcons": "#10b981",
    "ZAN Esports": "#a855f7",
    "ZETA DIVISION": "#60a5fa",
    "Dallas Fuel": "#2563eb",
    "Disguised": "#f43f5e",
    "Extinction": "#84cc16",
    "LuneX Gaming": "#eab308",
    "Spacestation Gaming": "#fb923c",
    "Team Liquid": "#0ea5e9",
    "Al Qadsiah": "#16a34a",
    "Anyone's Legend": "#facc15",
    "Geekay Esports": "#8b5cf6",
    "Team Peps": "#ec4899",
    "Twisted Minds": "#14b8a6",
    "Virtus.pro": "#f97316",
}


def parse_elapsed_to_minutes(text: str) -> float | None:
    match = re.fullmatch(r"(\d+):(\d{1,2})", text.strip())
    if not match:
        return None
    seconds = int(match.group(2))
    if seconds >= 60:
        return None
    return int(match.group(1)) + seconds / 60.0


def load_canonical_names(roster_path: Path) -> dict[tuple[str, str], str]:
    if not roster_path.exists():
        return {}

    text = roster_path.read_text(encoding="utf-8")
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
    haystack = f"{path.stem}\n{text[:1000]}"
    week_match = re.search(r"WEEK(\d+)|Week\s+(\d+)", haystack, re.IGNORECASE)
    if week_match:
        week_number = week_match.group(1) or week_match.group(2)
        return f"Week {int(week_number)}"

    for label, pattern in SPECIAL_PHASE_PATTERNS:
        if pattern.search(haystack):
            return label
    return None


def parse_int(value: str) -> int:
    return int(value.replace(",", "").strip())


def parse_review_file(region: str, path: Path, known_teams: set[str]) -> tuple[str | None, list[dict[str, object]], int]:
    text = path.read_text(encoding="utf-8")
    period = infer_period(path, text)
    if period not in PERIODS:
        return None, [], 0

    rows: list[dict[str, object]] = []
    current_elapsed: float | None = None
    current_team: str | None = None
    in_table = False
    skipped_unread_tables = 0

    for line in text.splitlines():
        stripped = line.strip()

        elapsed_match = re.match(r"- Elapsed time: `([^`]+)`", stripped)
        if elapsed_match:
            current_elapsed = parse_elapsed_to_minutes(elapsed_match.group(1))
            if current_elapsed is None:
                skipped_unread_tables += 1
            continue

        team_match = re.match(r"### (.+)", stripped)
        if team_match:
            team = team_match.group(1).strip()
            current_team = team if team in known_teams else None
            in_table = False
            continue

        if stripped.startswith("| Player | Role |"):
            in_table = current_team is not None and current_elapsed is not None and current_elapsed > 0
            continue

        if in_table and re.match(r"^\|\s*:?-{3,}", stripped):
            continue

        if in_table and stripped.startswith("|"):
            cols = [col.strip() for col in stripped.strip("|").split("|")]
            if len(cols) != 8 or current_team is None or current_elapsed is None:
                continue
            if cols[0].lstrip(":").startswith("---"):
                continue
            player, role, e, a, d, dmg, healing, mit = cols
            rows.append(
                {
                    "Region": region,
                    "Team": current_team,
                    "Player": player,
                    "Role": role,
                    "Minutes": current_elapsed,
                    "E": parse_int(e),
                    "A": parse_int(a),
                    "D": parse_int(d),
                    "DMG": parse_int(dmg),
                    "H": parse_int(healing),
                    "MIT": parse_int(mit),
                }
            )
            continue

        if in_table and not stripped.startswith("|"):
            in_table = False

    return period, rows, skipped_unread_tables


def load_cleaned_player_stat_rows(region: str, known_teams: set[str]) -> tuple[dict[str, list[dict[str, object]]], int]:
    raw_by_period: dict[str, list[dict[str, object]]] = {period: [] for period in PERIODS}
    if not CLEANED_EMEA_NA_PLAYER_STATS_PATH.exists():
        return raw_by_period, 0

    loaded = 0
    with CLEANED_EMEA_NA_PLAYER_STATS_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for record in reader:
            if record.get("Region") != region:
                continue
            team = str(record.get("Team", ""))
            if team not in known_teams:
                continue
            elapsed = parse_elapsed_to_minutes(str(record.get("Elapsed", "")))
            if elapsed is None or elapsed <= 0:
                continue
            period = infer_period(Path(str(record.get("ReviewFile", ""))), "")
            if period not in PERIODS:
                continue
            raw_by_period[period].append(
                {
                    "Region": region,
                    "Team": team,
                    "Player": record["Player"],
                    "Role": record["Role"],
                    "Minutes": elapsed,
                    "E": parse_int(record["E"]),
                    "A": parse_int(record["A"]),
                    "D": parse_int(record["D"]),
                    "DMG": parse_int(record["DMG"]),
                    "H": parse_int(record["H"]),
                    "MIT": parse_int(record["MIT"]),
                }
            )
            loaded += 1

    return raw_by_period, loaded


def aggregate_period_rows(
    raw_rows: list[dict[str, object]], canonical: dict[tuple[str, str], str]
) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str, str], dict[str, object]] = defaultdict(
        lambda: {
            "Region": "",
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
        region = str(row["Region"])
        team = str(row["Team"])
        player = canonical.get((team, str(row["Player"]).lower()), str(row["Player"]))
        role = str(row["Role"])
        key = (region, team, player, role)
        entry = grouped[key]
        entry["Region"] = region
        entry["Team"] = team
        entry["Player"] = player
        entry["Role"] = role
        entry["Appearances"] = int(entry["Appearances"]) + 1
        entry["Minutes"] = float(entry["Minutes"]) + float(row["Minutes"])
        for stat in ("E", "A", "D", "DMG", "H", "MIT"):
            entry[stat] = int(entry[stat]) + int(row[stat])

    aggregated: list[dict[str, object]] = []
    for key in sorted(grouped, key=lambda item: (item[0], item[1], item[2].lower(), item[3])):
        row = grouped[key]
        minutes = float(row["Minutes"])
        if minutes <= 0:
            continue
        deaths = int(row["D"])
        elims = int(row["E"])
        assists = int(row["A"])
        damage = int(row["DMG"])
        healing = int(row["H"])
        mitigation = int(row["MIT"])
        aggregated.append(
            {
                "Region": row["Region"],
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


def build_region_period_rows() -> tuple[dict[str, dict[str, list[dict[str, object]]]], dict[str, object]]:
    region_period_rows: dict[str, dict[str, list[dict[str, object]]]] = {
        region: {period: [] for period in PERIODS} for region in TRUSTED_PLAYER_STAT_REGIONS
    }
    summary: dict[str, object] = {
        "files": {},
        "raw_rows": {},
        "players": {},
        "skipped_unread_game_tables": {},
        "trusted_regions": sorted(TRUSTED_PLAYER_STAT_REGIONS),
        "cleaned_regions": sorted(CLEANED_PLAYER_STAT_REGIONS),
        "data_notes": PLAYER_STAT_DATA_NOTES,
    }

    for region, config in REGIONS.items():
        files = sorted(ROOT.glob(str(config["pattern"])))
        summary["files"][region] = len(files)

        canonical = load_canonical_names(ROOT / str(config["roster"]))
        raw_by_period: dict[str, list[dict[str, object]]] = {period: [] for period in PERIODS}
        skipped = 0
        if region in CLEANED_PLAYER_STAT_REGIONS:
            raw_by_period, loaded = load_cleaned_player_stat_rows(region, set(config["teams"]))
            summary["cleaned_source_rows"] = summary.get("cleaned_source_rows", {})
            summary["cleaned_source_rows"][region] = loaded
        else:
            for path in files:
                period, rows, skipped_tables = parse_review_file(region, path, set(config["teams"]))
                skipped += skipped_tables
                if period is None:
                    continue
                raw_by_period[period].extend(rows)

        region_period_rows[region] = {
            period: aggregate_period_rows(raw_by_period[period], canonical) for period in PERIODS
        }
        summary["raw_rows"][region] = sum(len(rows) for rows in raw_by_period.values())
        summary["players"][region] = len(
            {
                (row["Region"], row["Team"], row["Player"], row["Role"])
                for rows in region_period_rows[region].values()
                for row in rows
            }
        )
        summary["skipped_unread_game_tables"][region] = skipped

    return region_period_rows, summary


def render_dashboard(region_period_rows: dict[str, dict[str, list[dict[str, object]]]], summary: dict[str, object]) -> str:
    region_labels = {
        region: str(REGIONS[region]["label"])
        for region in sorted(TRUSTED_PLAYER_STAT_REGIONS)
        if region in REGIONS
    }
    trusted_teams = {
        team
        for region in TRUSTED_PLAYER_STAT_REGIONS
        for team in REGIONS.get(region, {}).get("teams", set())
    }
    team_colors = {team: color for team, color in TEAM_COLORS.items() if team in trusted_teams}
    html = CURRENT_STYLE_TEMPLATE
    replacements = {
        "__PERIODS_JSON__": json.dumps(PERIODS, ensure_ascii=False, separators=(",", ":")),
        "__REGION_LABELS_JSON__": json.dumps(region_labels, ensure_ascii=False, separators=(",", ":")),
        "__REGION_PERIOD_ROWS_JSON__": json.dumps(region_period_rows, ensure_ascii=False, separators=(",", ":")),
        "__TEAM_COLORS_JSON__": json.dumps(team_colors, ensure_ascii=False, separators=(",", ":")),
        "__SUMMARY_JSON__": json.dumps(summary, ensure_ascii=False, separators=(",", ":")),
    }
    for marker, value in replacements.items():
        html = html.replace(marker, value)
    return html


CURRENT_STYLE_TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>OWCS 2026 Global Player Stats Review</title>
  <style>
    :root {
      --bg: #08111a;
      --panel: #0f1b28;
      --panel-2: #132335;
      --panel-3: #172a40;
      --line: #223852;
      --line-strong: #36516f;
      --text: #eef4fb;
      --muted: #9cb0c4;
      --accent: #8db9ff;
      --accent-soft: rgba(141,185,255,0.16);
      --good: #9ff7b3;
      --warn: #ffd37b;
      --danger: #fda4af;
      --shadow: 0 16px 36px rgba(0,0,0,0.25);
      --body-bg: linear-gradient(180deg, #06101a 0%, #0b1622 100%);
      --hero-bg: linear-gradient(135deg, rgba(141,185,255,0.15), rgba(15,27,40,0.95));
      --thead-bg: rgba(255,255,255,0.02);
      --row-border: rgba(255,255,255,0.04);
      --row-hover: rgba(141,185,255,0.06);
      --grid-line: #223852;
      --grid-guide: rgba(255,255,255,0.05);
      --point-stroke: #08111a;
    }
    body[data-theme="light"] {
      --bg: #f4f6f8;
      --panel: #ffffff;
      --panel-2: #f8fafc;
      --panel-3: #eef2f7;
      --line: #d7dee8;
      --line-strong: #b9c5d3;
      --text: #132238;
      --muted: #64748b;
      --accent: #1d4ed8;
      --accent-soft: #dbeafe;
      --good: #15803d;
      --warn: #b45309;
      --danger: #dc2626;
      --shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
      --body-bg:
        radial-gradient(circle at top left, rgba(29,78,216,.08), transparent 30%),
        radial-gradient(circle at bottom right, rgba(148,163,184,.12), transparent 26%),
        linear-gradient(180deg, #f8fafc 0%, #eef2f6 100%);
      --hero-bg: linear-gradient(135deg, #ffffff, #f8fafc);
      --thead-bg: rgba(15,23,42,0.025);
      --row-border: rgba(15,23,42,0.06);
      --row-hover: rgba(29,78,216,0.06);
      --grid-line: #d7dee8;
      --grid-guide: rgba(15,23,42,0.06);
      --point-stroke: #ffffff;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", Arial, sans-serif;
      background: var(--body-bg);
      color: var(--text);
    }
    .page {
      max-width: 1480px;
      margin: 0 auto;
      padding: 24px;
    }
    .hero, .panel {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 22px;
      box-shadow: var(--shadow);
    }
    .hero {
      padding: 24px 28px;
      margin-bottom: 20px;
      background: var(--hero-bg);
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 18px;
    }
    .hero h1 {
      margin: 0 0 8px;
      font-size: 28px;
      font-weight: 800;
    }
    .hero p {
      margin: 0;
      color: var(--muted);
      line-height: 1.55;
    }
    .quality-note {
      margin-top: 14px;
      max-width: 900px;
      padding: 12px 14px;
      border: 1px solid rgba(255,211,123,0.38);
      border-radius: 14px;
      background: rgba(255,211,123,0.10);
      color: var(--warn);
      line-height: 1.55;
      font-size: 13px;
    }
    .quality-note strong {
      color: var(--text);
    }
    .theme-toggle {
      flex: none;
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      border-radius: 14px;
      padding: 11px 14px;
      cursor: pointer;
      font: inherit;
      font-size: 13px;
      font-weight: 800;
      min-width: 116px;
      transition: .18s ease;
    }
    .theme-toggle:hover {
      border-color: var(--line-strong);
      background: var(--panel);
      transform: translateY(-1px);
    }
    .controls {
      display: grid;
      grid-template-columns: 260px 150px 150px 150px 1fr 150px;
      gap: 12px;
      padding: 18px;
      margin-bottom: 18px;
    }
    .region-checks {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }
    .region-checks label {
      min-height: 42px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      margin: 0;
      padding: 8px 10px;
      border: 1px solid var(--line);
      border-radius: 12px;
      background: var(--panel-2);
      color: var(--text);
      text-transform: none;
      letter-spacing: 0;
      cursor: pointer;
    }
    .region-checks input {
      width: auto;
      accent-color: var(--accent);
    }
    .graph-controls {
      display: grid;
      grid-template-columns: 180px 180px 180px;
      gap: 12px;
      margin-bottom: 16px;
    }
    label {
      display: block;
      font-size: 12px;
      font-weight: 700;
      color: var(--muted);
      margin-bottom: 6px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }
    select, input {
      width: 100%;
      padding: 12px 14px;
      border-radius: 12px;
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      outline: none;
    }
    .section-title {
      margin: 0 0 12px;
      font-size: 20px;
      font-weight: 800;
    }
    .table-panel { overflow: hidden; margin-bottom: 18px; }
    .table-scroll { overflow-x: auto; }
    table {
      width: 100%;
      min-width: 1220px;
      border-collapse: collapse;
      font-size: 14px;
    }
    thead th {
      padding: 14px 12px;
      text-align: left;
      color: #b8cae0;
      background: var(--thead-bg);
      border-bottom: 1px solid var(--line);
      cursor: pointer;
      white-space: nowrap;
      user-select: none;
    }
    tbody td {
      padding: 13px 12px;
      border-bottom: 1px solid var(--row-border);
      white-space: nowrap;
    }
    tbody tr:hover { background: var(--row-hover); }
    .rank { font-weight: 800; color: var(--accent); }
    .muted { color: var(--muted); }
    .player-panel {
      display: grid;
      grid-template-columns: 320px 1fr;
      gap: 18px;
      padding: 18px;
      margin-bottom: 18px;
    }
    .player-side, .player-main, .graph-panel, .role-board-wrap { padding: 18px; }
    .player-picker { margin-bottom: 16px; }
    .pills {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 14px;
    }
    .pill {
      border-radius: 999px;
      padding: 8px 12px;
      background: var(--panel-3);
      border: 1px solid var(--line);
      color: var(--muted);
      font-size: 13px;
    }
    .player-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }
    .stat-card {
      position: relative;
      background: var(--panel-2);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 14px;
      min-height: 108px;
    }
    .stat-card h4 {
      margin: 0 0 8px;
      color: var(--muted);
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }
    .stat-card .value {
      font-size: 28px;
      font-weight: 800;
      margin-bottom: 6px;
    }
    .stat-card .sub {
      color: var(--muted);
      font-size: 13px;
    }
    .rank-badge {
      position: absolute;
      top: 12px;
      right: 12px;
      border-radius: 999px;
      padding: 5px 9px;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 12px;
      font-weight: 800;
    }
    .role-board-wrap { margin-bottom: 18px; }
    .role-board-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
    }
    .role-board {
      background: var(--panel-2);
      border: 1px solid var(--line);
      border-radius: 18px;
      padding: 16px;
    }
    .role-board h3 {
      margin: 0 0 12px;
      font-size: 18px;
    }
    .board-block { margin-bottom: 14px; }
    .board-block:last-child { margin-bottom: 0; }
    .board-block h4 {
      margin: 0 0 8px;
      color: var(--muted);
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
    }
    .leader-row {
      display: grid;
      grid-template-columns: 28px 1fr auto;
      gap: 10px;
      padding: 7px 0;
      border-bottom: 1px solid var(--row-border);
      font-size: 13px;
    }
    .leader-row:last-child { border-bottom: 0; }
    .graph-panel { margin-bottom: 18px; }
    .graph-shell {
      background: var(--panel-2);
      border: 1px solid var(--line);
      border-radius: 18px;
      padding: 14px;
      overflow-x: auto;
    }
    svg { width: 100%; height: 520px; display: block; }
    .graph-note {
      color: var(--muted);
      font-size: 13px;
      margin: 10px 0 0;
    }
    .empty {
      padding: 28px;
      color: var(--muted);
      text-align: center;
    }
    @media (max-width: 1180px) {
      .controls { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .player-panel { grid-template-columns: 1fr; }
      .role-board-grid { grid-template-columns: 1fr; }
      .graph-controls { grid-template-columns: 1fr; }
    }
    @media (max-width: 720px) {
      .page { padding: 14px; }
      .hero { display: block; }
      .theme-toggle { margin-top: 14px; width: 100%; }
      .controls { grid-template-columns: 1fr; }
      .region-checks { grid-template-columns: 1fr; }
      .player-grid { grid-template-columns: 1fr; }
      thead th, tbody td { padding: 10px 8px; font-size: 12px; }
      .hero h1 { font-size: 24px; }
    }
  </style>
</head>
<body>
  <div class="page">
    <section class="hero">
      <div>
        <h1>OWCS 2026 Global Player Stats Review</h1>
        <p>KR, NA, EMEA 선수 스탯을 지역별로 선택해 비교합니다. 플레이 시간이 읽힌 게임만 분당 지표에 반영됩니다.</p>
        <div class="quality-note"><strong>Data quality note:</strong> NA/EMEA player stat은 원본 OCR markdown을 그대로 쓰지 않고, 전체 이미지 재OCR과 row-level 검증을 거친 cleaned dataset만 반영합니다. 명백한 열 밀림/전체 0 row만 교체했고 정상 범위 row는 기존 검토값을 유지했습니다.</div>
      </div>
      <button id="themeToggle" class="theme-toggle" type="button">Light Mode</button>
    </section>

    <section class="panel controls">
      <div>
        <label>Region</label>
        <div id="regionChecks" class="region-checks"></div>
      </div>
      <div>
        <label for="startPeriod">Start Period</label>
        <select id="startPeriod"></select>
      </div>
      <div>
        <label for="endPeriod">End Period</label>
        <select id="endPeriod"></select>
      </div>
      <div>
        <label for="roleFilter">Role</label>
        <select id="roleFilter">
          <option value="ALL">All Roles</option>
          <option value="DPS">DPS</option>
          <option value="Tank">Tank</option>
          <option value="Support">Support</option>
        </select>
      </div>
      <div>
        <label for="search">Search</label>
        <input id="search" type="text" placeholder="Search player, team, or region" />
      </div>
      <div>
        <label for="minMinutes">Min Minutes</label>
        <input id="minMinutes" type="number" min="0" step="1" value="0" />
      </div>
    </section>

    <section class="panel table-panel">
      <div class="table-scroll">
        <table>
          <thead>
            <tr>
              <th data-sort="Rank">Rank</th>
              <th data-sort="Region">Region</th>
              <th data-sort="Team">Team</th>
              <th data-sort="Player">Player</th>
              <th data-sort="Role">Role</th>
              <th data-sort="E/10">킬</th>
              <th data-sort="A/10">어시</th>
              <th data-sort="D/10">데스</th>
              <th data-sort="E/D">목숨당 처치</th>
              <th data-sort="DMG/10">딜</th>
              <th data-sort="H/10">힐</th>
              <th data-sort="MIT/10">경감</th>
              <th data-sort="Appearances">출전 경기</th>
              <th data-sort="Minutes">출전 시간</th>
            </tr>
          </thead>
          <tbody id="rows"></tbody>
        </table>
      </div>
      <div id="empty" class="empty" hidden>선택한 조건에 맞는 선수가 없습니다.</div>
    </section>

    <section class="panel player-panel">
      <div class="player-side">
        <h2 class="section-title">Player Detail</h2>
        <div class="player-picker">
          <label for="selectedPlayer">Player</label>
          <select id="selectedPlayer"></select>
        </div>
        <div id="playerMeta"></div>
      </div>
      <div class="player-main">
        <div id="playerCards" class="player-grid"></div>
      </div>
    </section>

    <section class="panel role-board-wrap">
      <h2 class="section-title">역할별 리더보드</h2>
      <div id="roleBoards" class="role-board-grid"></div>
    </section>

    <section class="panel graph-panel">
      <h2 class="section-title">기간별 추이 그래프</h2>
      <div class="graph-controls">
        <div>
          <label for="graphRole">Graph Role</label>
          <select id="graphRole">
            <option value="DPS">DPS</option>
            <option value="Tank">Tank</option>
            <option value="Support">Support</option>
          </select>
        </div>
        <div>
          <label for="graphMetric">Graph Metric</label>
          <select id="graphMetric">
            <option value="E/10">킬</option>
            <option value="A/10">어시</option>
            <option value="D/10">데스</option>
            <option value="E/D">목숨당 처치</option>
            <option value="DMG/10">딜</option>
            <option value="H/10">힐</option>
            <option value="MIT/10">경감</option>
          </select>
        </div>
        <div>
          <label for="graphMinAppearances">출전 경기 최소</label>
          <input id="graphMinAppearances" type="number" min="1" step="1" value="1" />
        </div>
      </div>
      <div class="graph-shell">
        <div id="graph"></div>
      </div>
      <p class="graph-note">그래프는 신뢰 승인된 지역에서 조건을 만족하는 모든 선수를 대상으로 하며, 팀별 색상으로 구분됩니다.</p>
    </section>
  </div>

  <script>
    const PERIODS = __PERIODS_JSON__;
    const REGION_LABELS = __REGION_LABELS_JSON__;
    const REGION_PERIOD_ROWS = __REGION_PERIOD_ROWS_JSON__;
    const TEAM_COLORS = __TEAM_COLORS_JSON__;
    const BUILD_SUMMARY = __SUMMARY_JSON__;

    const METRIC_LABELS = {
      "E/10": "킬",
      "A/10": "어시",
      "D/10": "데스",
      "E/D": "목숨당 처치",
      "DMG/10": "딜",
      "H/10": "힐",
      "MIT/10": "경감"
    };

    const ROLE_BOARD_METRICS = {
      DPS: ["E/10", "A/10", "D/10", "DMG/10"],
      Support: ["E/10", "DMG/10", "H/10", "D/10"],
      Tank: ["E/10", "DMG/10", "MIT/10", "D/10"]
    };

    const state = {
      start: PERIODS[0],
      end: PERIODS[PERIODS.length - 1],
      regions: Object.keys(REGION_LABELS),
      role: "ALL",
      sort: "DMG/10",
      dir: "desc",
      search: "",
      min: 0,
      selected: "",
      graphRole: "DPS",
      graphMetric: "DMG/10",
      graphMinApps: 1
    };

    const $ = (id) => document.getElementById(id);
    const fmt = (n) => Number.isFinite(n) ? n.toFixed(2) : "0.00";
    const mins = (n) => Number.isFinite(n) ? n.toFixed(2) : "0.00";
    const rowKey = (row) => `${row.Region}||${row.Team}||${row.Player}||${row.Role}`;

    function cssVar(name) {
      return getComputedStyle(document.body).getPropertyValue(name).trim();
    }

    function applyTheme(theme) {
      document.body.dataset.theme = theme;
      $("themeToggle").textContent = theme === "light" ? "Dark Mode" : "Light Mode";
      localStorage.setItem("owcs-global-dashboard-theme", theme);
    }

    function rangePeriods() {
      const s = PERIODS.indexOf(state.start);
      const e = PERIODS.indexOf(state.end);
      if (s === -1 || e === -1) return [PERIODS[0]];
      const from = Math.min(s, e);
      const to = Math.max(s, e);
      return PERIODS.slice(from, to + 1);
    }

    function normalizeRow(row) {
      const e = Number(row.E || 0);
      const a = Number(row.A || 0);
      const d = Number(row.D || 0);
      const dmg = Number(row.DMG || 0);
      const h = Number(row.H || 0);
      const mit = Number(row.MIT || 0);
      const minutes = Number(row.Minutes || 0);
      return {
        Region: row.Region,
        Team: row.Team,
        Player: row.Player,
        Role: row.Role,
        Appearances: Number(row.Appearances || 0),
        Minutes: minutes,
        E: e,
        A: a,
        D: d,
        DMG: dmg,
        H: h,
        MIT: mit,
        "E/10": minutes > 0 ? (e * 10) / minutes : 0,
        "A/10": minutes > 0 ? (a * 10) / minutes : 0,
        "D/10": minutes > 0 ? (d * 10) / minutes : 0,
        "E/D": e / (d + 1),
        "DMG/10": minutes > 0 ? (dmg * 10) / minutes : 0,
        "H/10": minutes > 0 ? (h * 10) / minutes : 0,
        "MIT/10": minutes > 0 ? (mit * 10) / minutes : 0
      };
    }

    function aggregate(periods = rangePeriods(), regions = state.regions) {
      const map = new Map();
      for (const region of regions) {
        for (const period of periods) {
          for (const row of (REGION_PERIOD_ROWS[region] && REGION_PERIOD_ROWS[region][period]) || []) {
            const key = rowKey(row);
            if (!map.has(key)) {
              map.set(key, { Region: row.Region, Team: row.Team, Player: row.Player, Role: row.Role, Appearances: 0, Minutes: 0, E: 0, A: 0, D: 0, DMG: 0, H: 0, MIT: 0 });
            }
            const entry = map.get(key);
            entry.Appearances += Number(row.Appearances || 0);
            entry.Minutes += Number(row.Minutes || 0);
            entry.E += Number(row.E || 0);
            entry.A += Number(row.A || 0);
            entry.D += Number(row.D || 0);
            entry.DMG += Number(row.DMG || 0);
            entry.H += Number(row.H || 0);
            entry.MIT += Number(row.MIT || 0);
          }
        }
      }
      return Array.from(map.values()).map(normalizeRow);
    }

    function sortRows(list) {
      const metric = state.sort;
      const direction = state.dir === "asc" ? 1 : -1;
      return [...list].sort((a, b) => {
        let av = a[metric];
        let bv = b[metric];
        if (["Region", "Team", "Player", "Role"].includes(metric)) {
          av = String(av);
          bv = String(bv);
          return av.localeCompare(bv) * direction;
        }
        if (metric === "Rank") return 0;
        return ((av ?? 0) - (bv ?? 0)) * direction;
      });
    }

    function rows() {
      let list = aggregate();
      if (state.role !== "ALL") list = list.filter((r) => r.Role === state.role);
      if (state.search.trim()) {
        const q = state.search.trim().toLowerCase();
        list = list.filter((r) =>
          r.Player.toLowerCase().includes(q) ||
          r.Team.toLowerCase().includes(q) ||
          r.Region.toLowerCase().includes(q)
        );
      }
      list = list.filter((r) => r.Minutes >= state.min);
      list = sortRows(list);
      return list.map((row, idx) => ({ ...row, Rank: idx + 1 }));
    }

    function metricRankingPool(list, metric) {
      const base = [...list];
      const asc = metric === "D/10";
      base.sort((a, b) => asc ? (a[metric] - b[metric]) : (b[metric] - a[metric]));
      return base;
    }

    function rankForMetric(metric, row, list) {
      const pool = metricRankingPool(list, metric);
      const found = pool.findIndex((item) => rowKey(item) === rowKey(row));
      return found === -1 ? "-" : found + 1;
    }

    function renderTable(list) {
      const tbody = $("rows");
      tbody.innerHTML = list.map((row) => {
        return `
        <tr>
          <td class="rank">${row.Rank}</td>
          <td>${row.Region}</td>
          <td>${row.Team}</td>
          <td>${row.Player}</td>
          <td>${row.Role}</td>
          <td>${fmt(row["E/10"])}</td>
          <td>${fmt(row["A/10"])}</td>
          <td>${fmt(row["D/10"])}</td>
          <td>${fmt(row["E/D"])}</td>
          <td>${fmt(row["DMG/10"])}</td>
          <td>${fmt(row["H/10"])}</td>
          <td>${fmt(row["MIT/10"])}</td>
          <td>${row.Appearances}</td>
          <td>${mins(row.Minutes)}</td>
        </tr>`;
      }).join("");
      $("empty").hidden = list.length > 0;
    }

    function renderPlayer(list) {
      const select = $("selectedPlayer");
      const current = list.find((r) => `${r.Player} | ${r.Region} | ${r.Team} | ${r.Role}` === state.selected) || list[0] || null;
      select.innerHTML = list.map((r) => {
        const key = `${r.Player} | ${r.Region} | ${r.Team} | ${r.Role}`;
        return `<option value="${key}">${key}</option>`;
      }).join("");
      if (current) {
        state.selected = `${current.Player} | ${current.Region} | ${current.Team} | ${current.Role}`;
        select.value = state.selected;
      } else {
        state.selected = "";
      }
      if (!current) {
        $("playerMeta").innerHTML = '<div class="muted">선수를 선택하면 세부 지표를 볼 수 있습니다.</div>';
        $("playerCards").innerHTML = "";
        return;
      }
      $("playerMeta").innerHTML = `
        <div class="pills">
          <span class="pill">Region: ${current.Region}</span>
          <span class="pill">Team: ${current.Team}</span>
          <span class="pill">Role: ${current.Role}</span>
          <span class="pill">출전 경기 횟수: ${current.Appearances}</span>
          <span class="pill">출전 시간: ${mins(current.Minutes)}분</span>
        </div>`;
      const metrics = ["E/10", "A/10", "D/10", "E/D", "DMG/10", "H/10", "MIT/10"];
      $("playerCards").innerHTML = metrics.map((metric) => `
        <article class="stat-card">
          <span class="rank-badge">#${rankForMetric(metric, current, list)}</span>
          <h4>${METRIC_LABELS[metric]}</h4>
          <div class="value">${fmt(current[metric])}</div>
          <div class="sub">현재 필터 기준 순위</div>
        </article>`).join("");
    }

    function roleBoardRows(role, metric) {
      return aggregate(rangePeriods(), state.regions)
        .filter((r) => r.Role === role)
        .filter((r) => r.Minutes >= state.min)
        .sort((a, b) => metric === "D/10" ? a[metric] - b[metric] : b[metric] - a[metric])
        .slice(0, 5);
    }

    function renderRoleBoards() {
      $("roleBoards").innerHTML = ["DPS", "Support", "Tank"].map((role) => `
        <section class="role-board">
          <h3>${role}</h3>
          ${ROLE_BOARD_METRICS[role].map((metric) => `
            <div class="board-block">
              <h4>${METRIC_LABELS[metric]}</h4>
              ${roleBoardRows(role, metric).map((row, idx) => `
                <div class="leader-row">
                  <div class="rank">${idx + 1}</div>
                  <div>${row.Player} <span class="muted">(${row.Region} · ${row.Team})</span></div>
                  <div>${fmt(row[metric])}</div>
                </div>`).join("") || '<div class="muted">데이터 없음</div>'}
            </div>`).join("")}
        </section>`).join("");
    }

    function renderGraph() {
      const periods = rangePeriods();
      const role = state.graphRole;
      const metric = state.graphMetric;
      const minApps = Math.max(1, Number(state.graphMinApps || 1));
      const aggregated = aggregate(periods, state.regions).filter((r) => r.Role === role && r.Appearances >= minApps);
      const players = aggregated.sort((a, b) => metric === "D/10" ? a[metric] - b[metric] : b[metric] - a[metric]);
      if (!players.length) {
        $("graph").innerHTML = '<div class="empty">선택한 그래프 조건에 맞는 선수가 없습니다.</div>';
        return;
      }
      const periodData = new Map();
      for (const period of periods) {
        const periodRows = aggregate([period], state.regions).filter((r) => r.Role === role);
        periodData.set(period, periodRows);
      }
      const series = players.map((player) => {
        const values = periods.map((period) => {
          const row = (periodData.get(period) || []).find((r) => rowKey(r) === rowKey(player));
          return row ? row[metric] : null;
        });
        return { ...player, values };
      });
      const numericValues = series.flatMap((s) => s.values.filter((v) => v !== null));
      const max = Math.max(...numericValues, 1);
      const min = Math.min(...numericValues, 0);
      const width = Math.max(820, periods.length * 220);
      const height = 520;
      const margin = { top: 20, right: 30, bottom: 70, left: 70 };
      const innerW = width - margin.left - margin.right;
      const innerH = height - margin.top - margin.bottom;
      const x = (idx) => margin.left + (periods.length === 1 ? innerW / 2 : (idx * innerW) / (periods.length - 1));
      const y = (value) => {
        if (max === min) return margin.top + innerH / 2;
        return margin.top + innerH - ((value - min) / (max - min)) * innerH;
      };
      const yTicks = 5;
      let svg = `<svg viewBox="0 0 ${width} ${height}" role="img" aria-label="${role} ${metric} trend chart">`;
      const gridLine = cssVar("--grid-line") || "#223852";
      const gridGuide = cssVar("--grid-guide") || "rgba(255,255,255,0.05)";
      const textColor = cssVar("--muted") || "#9cb0c4";
      const pointStroke = cssVar("--point-stroke") || "#08111a";
      for (let i = 0; i <= yTicks; i++) {
        const value = min + ((max - min) * i) / yTicks;
        const yy = margin.top + innerH - (innerH * i) / yTicks;
        svg += `<line x1="${margin.left}" y1="${yy}" x2="${width - margin.right}" y2="${yy}" stroke="${gridLine}" stroke-width="1" />`;
        svg += `<text x="${margin.left - 10}" y="${yy + 4}" fill="${textColor}" font-size="12" text-anchor="end">${fmt(value)}</text>`;
      }
      periods.forEach((period, idx) => {
        const xx = x(idx);
        svg += `<line x1="${xx}" y1="${margin.top}" x2="${xx}" y2="${margin.top + innerH}" stroke="${gridGuide}" stroke-width="1" />`;
        svg += `<text x="${xx}" y="${height - 24}" fill="${textColor}" font-size="12" text-anchor="middle">${period}</text>`;
      });
      series.forEach((s) => {
        const color = TEAM_COLORS[s.Team] || '#8db9ff';
        const points = s.values.map((v, idx) => v === null ? null : `${x(idx)},${y(v)}`).filter(Boolean);
        if (points.length >= 2) {
          svg += `<polyline fill="none" stroke="${color}" stroke-width="2.4" points="${points.join(' ')}"><title>${s.Player} (${s.Region} · ${s.Team})</title></polyline>`;
        }
        s.values.forEach((v, idx) => {
          if (v === null) return;
          svg += `<circle cx="${x(idx)}" cy="${y(v)}" r="4.5" fill="${color}" stroke="${pointStroke}" stroke-width="1.5"><title>${s.Player} | ${s.Region} | ${s.Team} | ${periods[idx]} | ${METRIC_LABELS[metric]} ${fmt(v)}</title></circle>`;
        });
      });
      svg += `</svg>`;
      $("graph").innerHTML = svg;
    }

    function render() {
      const list = rows();
      renderTable(list);
      renderPlayer(list);
      renderRoleBoards();
      renderGraph();
    }

    function bind() {
      const savedTheme = localStorage.getItem("owcs-global-dashboard-theme") || "dark";
      applyTheme(savedTheme === "light" ? "light" : "dark");
      $("regionChecks").innerHTML = Object.keys(REGION_LABELS).map((region) => `
        <label><input type="checkbox" data-region value="${region}" checked /> ${REGION_LABELS[region]}</label>
      `).join("");
      const start = $("startPeriod");
      const end = $("endPeriod");
      start.innerHTML = PERIODS.map((p) => `<option value="${p}">${p}</option>`).join("");
      end.innerHTML = PERIODS.map((p) => `<option value="${p}">${p}</option>`).join("");
      start.value = state.start;
      end.value = state.end;
      $("themeToggle").addEventListener("click", () => {
        const next = document.body.dataset.theme === "light" ? "dark" : "light";
        applyTheme(next);
        renderGraph();
      });
      document.querySelectorAll("[data-region]").forEach((input) => {
        input.addEventListener("change", () => {
          const selected = Array.from(document.querySelectorAll("[data-region]:checked")).map((item) => item.value);
          state.regions = selected.length ? selected : Object.keys(REGION_LABELS);
          render();
        });
      });
      start.addEventListener('change', (e) => { state.start = e.target.value; render(); });
      end.addEventListener('change', (e) => { state.end = e.target.value; render(); });
      $("roleFilter").addEventListener('change', (e) => { state.role = e.target.value; render(); });
      $("search").addEventListener('input', (e) => { state.search = e.target.value; render(); });
      $("minMinutes").addEventListener('input', (e) => { state.min = Number(e.target.value || 0); render(); });
      $("selectedPlayer").addEventListener('change', (e) => { state.selected = e.target.value; render(); });
      $("graphRole").addEventListener('change', (e) => { state.graphRole = e.target.value; renderGraph(); });
      $("graphMetric").addEventListener('change', (e) => { state.graphMetric = e.target.value; renderGraph(); });
      $("graphMinAppearances").addEventListener('input', (e) => { state.graphMinApps = Number(e.target.value || 1); renderGraph(); });
      document.querySelectorAll('thead th[data-sort]').forEach((th) => {
        th.addEventListener('click', () => {
          const key = th.dataset.sort;
          if (state.sort === key) {
            state.dir = state.dir === 'asc' ? 'desc' : 'asc';
          } else {
            state.sort = key;
            state.dir = ['D/10'].includes(key) ? 'asc' : 'desc';
          }
          render();
        });
      });
    }

    bind();
    render();
  </script>
</body>
</html>
"""


HTML_TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>OWCS 2026 Global Player Stats Dashboard</title>
  <style>
    :root {
      --bg: #071016;
      --panel: #101923;
      --panel-2: #152230;
      --panel-3: #1b2b3c;
      --line: #26384b;
      --text: #edf5fb;
      --muted: #a8b8c7;
      --accent: #7dd3fc;
      --good: #86efac;
      --warn: #fde68a;
      --bad: #fda4af;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", Arial, sans-serif;
      background: #071016;
      color: var(--text);
    }
    .page {
      max-width: 1540px;
      margin: 0 auto;
      padding: 22px;
    }
    .hero, .panel {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: 0 16px 34px rgba(0,0,0,0.22);
    }
    .hero {
      padding: 22px 24px;
      margin-bottom: 16px;
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      gap: 18px;
      align-items: end;
    }
    .hero h1 {
      margin: 0 0 8px;
      font-size: 27px;
      font-weight: 800;
      letter-spacing: 0;
    }
    .hero p {
      margin: 0;
      color: var(--muted);
      line-height: 1.55;
    }
    .summary {
      display: grid;
      grid-template-columns: repeat(3, 108px);
      gap: 8px;
    }
    .summary-card {
      padding: 10px 12px;
      background: var(--panel-2);
      border: 1px solid var(--line);
      border-radius: 8px;
      text-align: right;
    }
    .summary-card b { display: block; font-size: 19px; }
    .summary-card span { display: block; color: var(--muted); font-size: 11px; margin-top: 2px; }
    .controls {
      display: grid;
      grid-template-columns: 250px 150px 150px 135px minmax(220px, 1fr) 130px 150px;
      gap: 12px;
      padding: 16px;
      margin-bottom: 16px;
    }
    .graph-controls {
      display: grid;
      grid-template-columns: 180px 180px 180px;
      gap: 12px;
      margin-bottom: 16px;
    }
    label {
      display: block;
      font-size: 12px;
      font-weight: 800;
      color: var(--muted);
      margin-bottom: 6px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    select, input {
      width: 100%;
      padding: 11px 12px;
      border-radius: 8px;
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      outline: none;
      font-size: 14px;
    }
    .region-toggle {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }
    .region-toggle label {
      margin: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      min-height: 40px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel-2);
      color: var(--text);
      cursor: pointer;
      text-transform: none;
      letter-spacing: 0;
    }
    .region-toggle input {
      width: 15px;
      height: 15px;
      margin: 0;
      accent-color: var(--accent);
    }
    .check-control {
      min-height: 40px;
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 0 10px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel-2);
      color: var(--text);
      font-size: 13px;
      font-weight: 700;
    }
    .check-control input {
      width: 15px;
      height: 15px;
      margin: 0;
      accent-color: var(--accent);
    }
    .main-grid {
      display: grid;
      grid-template-columns: minmax(0, 1fr) 390px;
      gap: 16px;
      align-items: start;
    }
    .panel {
      padding: 16px;
      margin-bottom: 16px;
    }
    .panel h2 {
      margin: 0 0 12px;
      font-size: 18px;
    }
    .table-wrap {
      overflow: auto;
      max-height: 650px;
      border: 1px solid var(--line);
      border-radius: 8px;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      min-width: 1120px;
      font-size: 13px;
    }
    th, td {
      padding: 9px 10px;
      border-bottom: 1px solid rgba(255,255,255,0.07);
      text-align: right;
      white-space: nowrap;
    }
    th {
      position: sticky;
      top: 0;
      z-index: 1;
      background: var(--panel-3);
      color: var(--muted);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      cursor: pointer;
    }
    th:first-child, td:first-child,
    th:nth-child(2), td:nth-child(2),
    th:nth-child(3), td:nth-child(3),
    th:nth-child(4), td:nth-child(4),
    th:nth-child(5), td:nth-child(5) { text-align: left; }
    tr:hover td { background: rgba(125,211,252,0.06); }
    .pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 8px;
      border-radius: 999px;
      background: rgba(125,211,252,0.12);
      border: 1px solid rgba(125,211,252,0.22);
      color: var(--text);
      font-size: 12px;
      font-weight: 800;
    }
    .role { color: var(--warn); font-weight: 800; }
    .dup-tag {
      display: inline-flex;
      align-items: center;
      margin-left: 6px;
      padding: 2px 6px;
      border-radius: 999px;
      background: rgba(253,164,175,0.13);
      border: 1px solid rgba(253,164,175,0.32);
      color: var(--bad);
      font-size: 10px;
      font-weight: 900;
      vertical-align: middle;
    }
    .muted { color: var(--muted); }
    .player-btn {
      width: 100%;
      text-align: left;
      padding: 9px 10px;
      margin-bottom: 6px;
      border-radius: 8px;
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      cursor: pointer;
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      gap: 8px;
    }
    .player-btn.active {
      border-color: var(--accent);
      background: rgba(125,211,252,0.13);
    }
    .player-name {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-weight: 800;
    }
    .stat-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 8px;
    }
    .stat-card {
      background: var(--panel-2);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 12px;
    }
    .stat-card h4 {
      margin: 0 0 5px;
      color: var(--muted);
      font-size: 12px;
    }
    .stat-card b {
      font-size: 22px;
    }
    .role-board {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
    }
    .role-column {
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
      background: rgba(255,255,255,0.02);
    }
    .role-column h3 {
      margin: 0;
      padding: 10px 12px;
      background: var(--panel-3);
      font-size: 14px;
    }
    .role-row {
      display: grid;
      grid-template-columns: 26px minmax(0, 1fr) auto;
      gap: 8px;
      padding: 8px 10px;
      border-top: 1px solid rgba(255,255,255,0.06);
      align-items: center;
      font-size: 13px;
    }
    .role-row b {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .graph {
      overflow: auto;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #09131c;
    }
    svg text {
      fill: var(--muted);
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 12px;
    }
    .legend {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 10px;
    }
    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--muted);
      font-size: 12px;
    }
    .dot {
      width: 9px;
      height: 9px;
      border-radius: 999px;
      display: inline-block;
    }
    .empty {
      padding: 18px;
      color: var(--muted);
      text-align: center;
    }
    @media (max-width: 1100px) {
      .hero { grid-template-columns: 1fr; }
      .summary { grid-template-columns: repeat(3, 1fr); }
      .controls { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .main-grid { grid-template-columns: 1fr; }
      .role-board { grid-template-columns: 1fr; }
      .graph-controls { grid-template-columns: 1fr; }
    }
    @media (max-width: 640px) {
      .page { padding: 12px; }
      .controls { grid-template-columns: 1fr; }
      .summary { grid-template-columns: 1fr; }
      .hero h1 { font-size: 23px; }
    }
  </style>
</head>
<body>
  <div class="page">
    <section class="hero">
      <div>
        <h1>OWCS 2026 Global Player Stats Dashboard</h1>
        <p>KR, NA, EMEA 선수 스탯을 지역별로 선택해 비교합니다. NA/EMEA는 재OCR 검증 후 정제된 player stat만 반영합니다.</p>
      </div>
      <div class="summary" id="summaryCards"></div>
    </section>

    <section class="panel controls">
      <div>
        <label>Region</label>
        <div class="region-toggle" id="regionToggle"></div>
      </div>
      <div>
        <label for="startPeriod">Start</label>
        <select id="startPeriod"></select>
      </div>
      <div>
        <label for="endPeriod">End</label>
        <select id="endPeriod"></select>
      </div>
      <div>
        <label for="roleFilter">Role</label>
        <select id="roleFilter">
          <option value="All">All</option>
          <option value="Tank">Tank</option>
          <option value="DPS">DPS</option>
          <option value="Support">Support</option>
        </select>
      </div>
      <div>
        <label for="searchBox">Search</label>
        <input id="searchBox" placeholder="Player, team, region" />
      </div>
      <div>
        <label for="minMaps">Min maps</label>
        <input id="minMaps" type="number" min="1" step="1" value="1" />
      </div>
      <div>
        <label for="duplicateOnly">Duplicate</label>
        <span class="check-control"><input id="duplicateOnly" type="checkbox" /> 중복 선수명</span>
      </div>
    </section>

    <div class="main-grid">
      <main>
        <section class="panel">
          <h2>Player Rankings</h2>
          <div class="table-wrap">
            <table id="rankTable"></table>
          </div>
        </section>

        <section class="panel">
          <h2>Role Leaders</h2>
          <div class="role-board" id="roleBoards"></div>
        </section>

        <section class="panel">
          <h2>Trend</h2>
          <div class="graph-controls">
            <div>
              <label for="graphRole">Role</label>
              <select id="graphRole">
                <option value="All">All</option>
                <option value="Tank">Tank</option>
                <option value="DPS">DPS</option>
                <option value="Support">Support</option>
              </select>
            </div>
            <div>
              <label for="graphMetric">Metric</label>
              <select id="graphMetric">
                <option value="E/10">E/10</option>
                <option value="D/10">D/10</option>
                <option value="DMG/10">DMG/10</option>
                <option value="H/10">H/10</option>
                <option value="MIT/10">MIT/10</option>
              </select>
            </div>
            <div>
              <label for="graphLimit">Players</label>
              <select id="graphLimit">
                <option value="5">Top 5</option>
                <option value="8">Top 8</option>
                <option value="12">Top 12</option>
              </select>
            </div>
          </div>
          <div class="graph" id="graph"></div>
          <div class="legend" id="legend"></div>
        </section>
      </main>

      <aside>
        <section class="panel">
          <h2>Players</h2>
          <div id="playerPicker"></div>
        </section>
        <section class="panel">
          <h2>Selected Player</h2>
          <div id="playerDetail"></div>
        </section>
      </aside>
    </div>
  </div>

  <script>
    const PERIODS = __PERIODS_JSON__;
    const REGION_LABELS = __REGION_LABELS_JSON__;
    const REGION_PERIOD_ROWS = __REGION_PERIOD_ROWS_JSON__;
    const TEAM_COLORS = __TEAM_COLORS_JSON__;
    const BUILD_SUMMARY = __SUMMARY_JSON__;

    const METRIC_LABELS = {
      "E/10": "Elims / 10",
      "A/10": "Assists / 10",
      "D/10": "Deaths / 10",
      "E/D": "E / D",
      "DMG/10": "Damage / 10",
      "H/10": "Healing / 10",
      "MIT/10": "Mitigation / 10",
      "Appearances": "Maps",
      "Minutes": "Minutes"
    };

    const state = {
      sortKey: "E/10",
      sortDir: "desc",
      selectedPlayerKey: null
    };

    const rankMetrics = ["E/10", "A/10", "D/10", "E/D", "DMG/10", "H/10", "MIT/10"];

    function fmt(value, digits = 1) {
      if (value === null || value === undefined || Number.isNaN(Number(value))) return "-";
      return Number(value).toLocaleString(undefined, { maximumFractionDigits: digits, minimumFractionDigits: digits });
    }

    function playerKey(row) {
      return `${row.Region}||${row.Team}||${row.Player}||${row.Role}`;
    }

    function selectedRegions() {
      const checked = Array.from(document.querySelectorAll("[data-region]:checked")).map(input => input.value);
      return checked.length ? checked : Object.keys(REGION_LABELS);
    }

    function rangePeriods() {
      const start = document.getElementById("startPeriod").value;
      const end = document.getElementById("endPeriod").value;
      let a = PERIODS.indexOf(start);
      let b = PERIODS.indexOf(end);
      if (a < 0) a = 0;
      if (b < 0) b = PERIODS.length - 1;
      if (a > b) [a, b] = [b, a];
      return PERIODS.slice(a, b + 1);
    }

    function normalizeAggregate(entry) {
      const minutes = entry.Minutes || 0;
      return {
        ...entry,
        "E/10": minutes ? entry.E / minutes * 10 : 0,
        "A/10": minutes ? entry.A / minutes * 10 : 0,
        "D/10": minutes ? entry.D / minutes * 10 : 0,
        "E/D": entry.D ? entry.E / entry.D : 0,
        "DMG/10": minutes ? entry.DMG / minutes * 10 : 0,
        "H/10": minutes ? entry.H / minutes * 10 : 0,
        "MIT/10": minutes ? entry.MIT / minutes * 10 : 0
      };
    }

    function aggregate(periods = rangePeriods(), regions = selectedRegions()) {
      const grouped = new Map();
      for (const region of regions) {
        for (const period of periods) {
          const rows = (REGION_PERIOD_ROWS[region] && REGION_PERIOD_ROWS[region][period]) || [];
          for (const row of rows) {
            const key = playerKey(row);
            if (!grouped.has(key)) {
              grouped.set(key, {
                Region: row.Region,
                Team: row.Team,
                Player: row.Player,
                Role: row.Role,
                E: 0, A: 0, D: 0, DMG: 0, H: 0, MIT: 0,
                Appearances: 0,
                Minutes: 0
              });
            }
            const entry = grouped.get(key);
            for (const stat of ["E", "A", "D", "DMG", "H", "MIT"]) entry[stat] += row[stat] || 0;
            entry.Appearances += row.Appearances || 0;
            entry.Minutes += row.Minutes || 0;
          }
        }
      }
      return Array.from(grouped.values()).map(normalizeAggregate);
    }

    function duplicateNameSet(rows) {
      const grouped = new Map();
      for (const row of rows) {
        const name = String(row.Player).trim().toLowerCase();
        if (!grouped.has(name)) grouped.set(name, new Set());
        grouped.get(name).add(`${row.Region}||${row.Team}`);
      }
      return new Set(Array.from(grouped.entries()).filter(([, teams]) => teams.size > 1).map(([name]) => name));
    }

    function filteredRows() {
      const role = document.getElementById("roleFilter").value;
      const query = document.getElementById("searchBox").value.trim().toLowerCase();
      const minMaps = Number(document.getElementById("minMaps").value || 1);
      const duplicateOnly = document.getElementById("duplicateOnly").checked;
      let rows = aggregate()
        .filter(row => role === "All" || row.Role === role)
        .filter(row => row.Appearances >= minMaps)
        .filter(row => {
          if (!query) return true;
          return [row.Region, row.Team, row.Player, row.Role].some(value => String(value).toLowerCase().includes(query));
        });
      if (duplicateOnly) {
        const duplicates = duplicateNameSet(rows);
        rows = rows.filter(row => duplicates.has(String(row.Player).trim().toLowerCase()));
      }
      return rows;
    }

    function compareRows(a, b) {
      const key = state.sortKey;
      let diff;
      if (typeof a[key] === "number") diff = a[key] - b[key];
      else diff = String(a[key]).localeCompare(String(b[key]));
      if (state.sortDir === "desc") diff *= -1;
      if (diff !== 0) return diff;
      return String(a.Player).localeCompare(String(b.Player));
    }

    function rankFor(row, rows) {
      const metric = state.sortKey;
      if (!rankMetrics.includes(metric)) return "";
      const sorted = [...rows].sort((a, b) => metric === "D/10" ? a[metric] - b[metric] : b[metric] - a[metric]);
      return sorted.findIndex(item => playerKey(item) === playerKey(row)) + 1;
    }

    function renderTable(rows) {
      const sorted = [...rows].sort(compareRows);
      const duplicates = duplicateNameSet(rows);
      const headers = [
        ["Rank", "rank"], ["Region", "Region"], ["Team", "Team"], ["Player", "Player"], ["Role", "Role"],
        ["E/10", "E/10"], ["A/10", "A/10"], ["D/10", "D/10"], ["E/D", "E/D"],
        ["DMG/10", "DMG/10"], ["H/10", "H/10"], ["MIT/10", "MIT/10"], ["Maps", "Appearances"], ["Minutes", "Minutes"]
      ];
      const table = document.getElementById("rankTable");
      table.innerHTML = `
        <thead><tr>${headers.map(([label, key]) => `<th data-sort="${key}">${label}${state.sortKey === key ? (state.sortDir === "desc" ? " ▼" : " ▲") : ""}</th>`).join("")}</tr></thead>
        <tbody>
          ${sorted.map(row => `
            <tr>
              <td>${rankFor(row, rows) || ""}</td>
              <td><span class="pill">${row.Region}</span></td>
              <td>${row.Team}</td>
              <td><b>${row.Player}</b>${duplicates.has(String(row.Player).trim().toLowerCase()) ? `<span class="dup-tag">dup</span>` : ""}</td>
              <td><span class="role">${row.Role}</span></td>
              <td>${fmt(row["E/10"])}</td>
              <td>${fmt(row["A/10"])}</td>
              <td>${fmt(row["D/10"])}</td>
              <td>${fmt(row["E/D"], 2)}</td>
              <td>${fmt(row["DMG/10"], 0)}</td>
              <td>${fmt(row["H/10"], 0)}</td>
              <td>${fmt(row["MIT/10"], 0)}</td>
              <td>${row.Appearances}</td>
              <td>${fmt(row.Minutes, 1)}</td>
            </tr>`).join("")}
        </tbody>`;
      table.querySelectorAll("th[data-sort]").forEach(th => {
        th.addEventListener("click", () => {
          const key = th.dataset.sort;
          if (state.sortKey === key) state.sortDir = state.sortDir === "desc" ? "asc" : "desc";
          else {
            state.sortKey = key;
            state.sortDir = key === "D/10" ? "asc" : "desc";
          }
          renderAll();
        });
      });
    }

    function renderPlayerPicker(rows) {
      const picker = document.getElementById("playerPicker");
      const sorted = [...rows].sort((a, b) => b[state.sortKey] - a[state.sortKey]).slice(0, 45);
      if (!sorted.length) {
        picker.innerHTML = `<div class="empty">선택된 조건에 맞는 선수가 없습니다.</div>`;
        state.selectedPlayerKey = null;
        return;
      }
      if (!state.selectedPlayerKey || !sorted.some(row => playerKey(row) === state.selectedPlayerKey)) {
        state.selectedPlayerKey = playerKey(sorted[0]);
      }
      picker.innerHTML = sorted.map(row => `
        <button class="player-btn ${playerKey(row) === state.selectedPlayerKey ? "active" : ""}" data-player-key="${playerKey(row)}">
          <span class="player-name">${row.Player}<br><span class="muted">${row.Region} · ${row.Team}</span></span>
          <span>${fmt(row[state.sortKey], state.sortKey.includes("DMG") || state.sortKey.includes("H/") || state.sortKey.includes("MIT") ? 0 : 1)}</span>
        </button>`).join("");
      picker.querySelectorAll("[data-player-key]").forEach(button => {
        button.addEventListener("click", () => {
          state.selectedPlayerKey = button.dataset.playerKey;
          renderAll();
        });
      });
    }

    function renderPlayerDetail(rows) {
      const detail = document.getElementById("playerDetail");
      const row = rows.find(item => playerKey(item) === state.selectedPlayerKey);
      if (!row) {
        detail.innerHTML = `<div class="empty">선수를 선택하세요.</div>`;
        return;
      }
      const metrics = ["E/10", "A/10", "D/10", "E/D", "DMG/10", "H/10", "MIT/10", "Appearances", "Minutes"];
      detail.innerHTML = `
        <p><span class="pill">${row.Region}</span> <b>${row.Player}</b><br><span class="muted">${row.Team} · ${row.Role}</span></p>
        <div class="stat-grid">
          ${metrics.map(metric => `
            <div class="stat-card">
              <h4>${METRIC_LABELS[metric]}</h4>
              <b>${metric === "Appearances" ? row[metric] : fmt(row[metric], metric.includes("DMG") || metric.includes("H/") || metric.includes("MIT") ? 0 : 1)}</b>
            </div>`).join("")}
        </div>`;
    }

    function roleBoardRows(rows, role, metric) {
      return rows
        .filter(row => row.Role === role)
        .sort((a, b) => metric === "D/10" ? a[metric] - b[metric] : b[metric] - a[metric])
        .slice(0, 5);
    }

    function renderRoleBoards(rows) {
      const board = document.getElementById("roleBoards");
      const metrics = { Tank: "MIT/10", DPS: "DMG/10", Support: "H/10" };
      board.innerHTML = ["Tank", "DPS", "Support"].map(role => {
        const metric = metrics[role];
        const leaders = roleBoardRows(rows, role, metric);
        return `
          <div class="role-column">
            <h3>${role} · ${METRIC_LABELS[metric]}</h3>
            ${leaders.length ? leaders.map((row, idx) => `
              <div class="role-row">
                <span>${idx + 1}</span>
                <b>${row.Player}<br><span class="muted">${row.Region} · ${row.Team}</span></b>
                <span>${fmt(row[metric], 0)}</span>
              </div>`).join("") : `<div class="empty">No data</div>`}
          </div>`;
      }).join("");
    }

    function renderGraph() {
      const periods = rangePeriods();
      const regions = selectedRegions();
      const role = document.getElementById("graphRole").value;
      const metric = document.getElementById("graphMetric").value;
      const limit = Number(document.getElementById("graphLimit").value);
      const graph = document.getElementById("graph");
      const legend = document.getElementById("legend");
      const baseRows = aggregate(periods, regions)
        .filter(row => role === "All" || row.Role === role)
        .sort((a, b) => metric === "D/10" ? a[metric] - b[metric] : b[metric] - a[metric])
        .slice(0, limit);

      if (!baseRows.length) {
        graph.innerHTML = `<div class="empty">그래프를 그릴 데이터가 없습니다.</div>`;
        legend.innerHTML = "";
        return;
      }

      const series = baseRows.map(row => ({
        key: playerKey(row),
        label: `${row.Region} · ${row.Player}`,
        team: row.Team,
        values: periods.map(period => {
          const periodRows = aggregate([period], regions);
          const item = periodRows.find(candidate => playerKey(candidate) === playerKey(row));
          return item ? item[metric] : null;
        })
      }));

      const allValues = series.flatMap(s => s.values).filter(v => v !== null);
      const maxValue = Math.max(...allValues, 1);
      const minValue = metric === "D/10" ? Math.min(...allValues, 0) : 0;
      const width = Math.max(820, periods.length * 135);
      const height = 360;
      const pad = { left: 64, right: 28, top: 28, bottom: 56 };
      const plotW = width - pad.left - pad.right;
      const plotH = height - pad.top - pad.bottom;
      const x = idx => pad.left + (periods.length === 1 ? plotW / 2 : idx / (periods.length - 1) * plotW);
      const y = value => pad.top + (maxValue - value) / Math.max(maxValue - minValue, 1) * plotH;

      let svg = `<svg viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img">`;
      svg += `<line x1="${pad.left}" y1="${pad.top}" x2="${pad.left}" y2="${height - pad.bottom}" stroke="#26384b"/>`;
      svg += `<line x1="${pad.left}" y1="${height - pad.bottom}" x2="${width - pad.right}" y2="${height - pad.bottom}" stroke="#26384b"/>`;
      for (let i = 0; i <= 4; i++) {
        const value = minValue + (maxValue - minValue) * i / 4;
        const yy = y(value);
        svg += `<line x1="${pad.left}" y1="${yy}" x2="${width - pad.right}" y2="${yy}" stroke="#152230"/>`;
        svg += `<text x="${pad.left - 10}" y="${yy + 4}" text-anchor="end">${fmt(value, metric.includes("DMG") || metric.includes("H/") || metric.includes("MIT") ? 0 : 1)}</text>`;
      }
      periods.forEach((period, idx) => {
        svg += `<text x="${x(idx)}" y="${height - 24}" text-anchor="middle">${period}</text>`;
      });
      series.forEach(s => {
        const color = TEAM_COLORS[s.team] || "#7dd3fc";
        const points = s.values.map((value, idx) => value === null ? null : `${x(idx)},${y(value)}`).filter(Boolean);
        if (points.length > 1) svg += `<polyline points="${points.join(" ")}" fill="none" stroke="${color}" stroke-width="2.5"/>`;
        s.values.forEach((value, idx) => {
          if (value === null) return;
          svg += `<circle cx="${x(idx)}" cy="${y(value)}" r="4.5" fill="${color}" stroke="#071016" stroke-width="1.5"><title>${s.label} | ${periods[idx]} | ${METRIC_LABELS[metric]} ${fmt(value)}</title></circle>`;
        });
      });
      svg += `</svg>`;
      graph.innerHTML = svg;
      legend.innerHTML = series.map(s => `<span class="legend-item"><span class="dot" style="background:${TEAM_COLORS[s.team] || "#7dd3fc"}"></span>${s.label}</span>`).join("");
    }

    function renderSummary() {
      const cards = document.getElementById("summaryCards");
      cards.innerHTML = Object.keys(REGION_LABELS).map(region => `
        <div class="summary-card">
          <b>${BUILD_SUMMARY.players[region] || 0}</b>
          <span>${region} players</span>
        </div>`).join("");
    }

    function renderAll() {
      const rows = filteredRows();
      renderTable(rows);
      renderPlayerPicker(rows);
      renderPlayerDetail(rows);
      renderRoleBoards(rows);
      renderGraph();
    }

    function init() {
      renderSummary();
      const regionToggle = document.getElementById("regionToggle");
      regionToggle.innerHTML = Object.keys(REGION_LABELS).map(region => `
        <label><input type="checkbox" data-region value="${region}" checked /> ${region}</label>`).join("");
      for (const id of ["startPeriod", "endPeriod"]) {
        const select = document.getElementById(id);
        select.innerHTML = PERIODS.map(period => `<option value="${period}">${period}</option>`).join("");
      }
      document.getElementById("startPeriod").value = PERIODS[0];
      document.getElementById("endPeriod").value = PERIODS[PERIODS.length - 1];
      document.querySelectorAll("select, input").forEach(element => element.addEventListener("input", renderAll));
      document.querySelectorAll("[data-region]").forEach(element => element.addEventListener("change", renderAll));
      renderAll();
    }

    init();
  </script>
</body>
</html>
"""


def main() -> None:
    region_period_rows, summary = build_region_period_rows()
    DASHBOARD_PATH.write_text(render_dashboard(region_period_rows, summary), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"Wrote {DASHBOARD_PATH.name}")


if __name__ == "__main__":
    main()
