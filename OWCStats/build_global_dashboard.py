from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DASHBOARD_PATH = ROOT / "owcstats_global_dashboard.html"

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
    return int(match.group(1)) + int(match.group(2)) / 60.0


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
        region: {period: [] for period in PERIODS} for region in REGIONS
    }
    summary: dict[str, object] = {
        "files": {},
        "raw_rows": {},
        "players": {},
        "skipped_unread_game_tables": {},
    }

    for region, config in REGIONS.items():
        canonical = load_canonical_names(ROOT / str(config["roster"]))
        raw_by_period: dict[str, list[dict[str, object]]] = {period: [] for period in PERIODS}
        files = sorted(ROOT.glob(str(config["pattern"])))
        skipped = 0
        for path in files:
            period, rows, skipped_tables = parse_review_file(region, path, set(config["teams"]))
            skipped += skipped_tables
            if period is None:
                continue
            raw_by_period[period].extend(rows)

        region_period_rows[region] = {
            period: aggregate_period_rows(raw_by_period[period], canonical) for period in PERIODS
        }
        summary["files"][region] = len(files)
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
    region_labels = {region: str(config["label"]) for region, config in REGIONS.items()}
    html = HTML_TEMPLATE
    replacements = {
        "__PERIODS_JSON__": json.dumps(PERIODS, ensure_ascii=False, separators=(",", ":")),
        "__REGION_LABELS_JSON__": json.dumps(region_labels, ensure_ascii=False, separators=(",", ":")),
        "__REGION_PERIOD_ROWS_JSON__": json.dumps(region_period_rows, ensure_ascii=False, separators=(",", ":")),
        "__TEAM_COLORS_JSON__": json.dumps(TEAM_COLORS, ensure_ascii=False, separators=(",", ":")),
        "__SUMMARY_JSON__": json.dumps(summary, ensure_ascii=False, separators=(",", ":")),
    }
    for marker, value in replacements.items():
        html = html.replace(marker, value)
    return html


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
        <p>KR, NA, EMEA 선수 스탯을 지역별로 선택해 비교합니다. 플레이 시간이 읽힌 게임만 분당 지표에 반영됩니다.</p>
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
