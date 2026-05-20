from __future__ import annotations

import csv
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PREVIEW_DIR = ROOT / "data" / "preview"
OUTPUT_HTML = ROOT / "korea_with_asia_validation_dashboard.html"

KOREA_TEAMS = {
    "Crazy Raccoon",
    "T1",
    "Team Falcons",
    "ZETA DIVISION",
}

RESULT_INPUTS = [
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_WEEK1_RESULTS.md"),
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_WEEK2_RESULTS.md"),
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_WEEK3_RESULTS.md"),
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_WEEK4_RESULTS.md"),
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_SEEDING_DECIDER_RESULTS.md"),
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_LCQ_RESULTS.md"),
    ("Korea Stage", ROOT / "OWCS_KOREA_2026_PLAYOFF_RESULTS.md"),
    ("Asia Stage", ROOT / "OWCS_ASIA_2026_STAGE1_RESULTS.md"),
]


def normalize_phase(event: str, path: Path, match_title: str, match: dict[str, object]) -> str:
    raw_phase = str(match.get("phase", "")).strip()
    haystack = f"{path.name} {match_title} {raw_phase}".lower()
    if event == "Asia Stage":
        if "playoff" in haystack or "final" in haystack or "bracket" in haystack:
            return "Playoff"
        return "Group Stage"
    if "playoff" in haystack or "quarterfinal" in haystack or "semifinal" in haystack or "third place" in haystack or "grand final" in haystack:
        return "Playoff"
    if "lcq" in haystack or "last chance" in haystack:
        return "LCQ"
    if "seeding" in haystack:
        return "Seeding Decider"
    return "Regular Season"


def normalize_map_name(name: str) -> str:
    cleaned = re.sub(r"\s+", " ", name.strip())
    if cleaned == "Watchpoint Gibraltar":
        return "Watchpoint: Gibraltar"
    return cleaned


def split_team_and_hero(text: str, teams: tuple[str, str]) -> tuple[str | None, str | None]:
    cleaned = text.strip()
    if not cleaned or "unread" in cleaned.lower():
        return None, None
    for team in sorted(teams, key=len, reverse=True):
        prefix = f"{team} "
        if cleaned.startswith(prefix):
            hero = cleaned[len(prefix) :].strip()
            if not hero or "unread" in hero.lower():
                return None, None
            return team, hero
    return None, None


def parse_results_file(event: str, path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []

    matches: list[dict[str, object]] = []
    current: dict[str, object] | None = None
    current_title = ""
    section = ""

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("### "):
            if current:
                current["phase"] = normalize_phase(event, path, current_title, current)
                matches.append(current)
            current_title = line.removeprefix("### ").strip()
            current = {
                "event": event,
                "phase": "",
                "match": current_title,
                "maps": [],
                "bans": [],
            }
            section = ""
            continue

        if current is None:
            continue

        if line == "Maps:":
            section = "maps"
            continue
        if line == "Bans:":
            section = "bans"
            continue

        field_match = re.match(r"- ([a-z0-9_]+): (.+)", line)
        if field_match:
            key, value = field_match.groups()
            current[key] = value.strip()
            continue

        if section == "maps":
            map_match = re.match(r"\d+\.\s+(.+?)\s+-\s+(.+?) win(?:\s+-\s+.+)?$", line)
            if map_match:
                map_name, winner = map_match.groups()
                current["maps"].append(
                    {
                        "map": normalize_map_name(map_name),
                        "winner": winner.strip(),
                    }
                )
            continue

        if section == "bans":
            ban_match = re.match(
                r"\d+\.\s+Game \d+ - (?:initial ban|ban order unread|visible bans): (.+?) / (?:follow-up ban: )?(.+?)(?: \(.+\))?$",
                line,
            )
            if not ban_match:
                continue
            teams = (str(current.get("team_1", "")), str(current.get("team_2", "")))
            for team_hero in ban_match.groups():
                team, hero = split_team_and_hero(team_hero, teams)
                if team and hero:
                    current["bans"].append({"team": team, "hero": hero})

    if current:
        current["phase"] = normalize_phase(event, path, current_title, current)
        matches.append(current)

    return [match for match in matches if match_involves_korea_team(match)]


def match_involves_korea_team(match: dict[str, object]) -> bool:
    return str(match.get("team_1")) in KOREA_TEAMS or str(match.get("team_2")) in KOREA_TEAMS


def build_result_rows(matches: list[dict[str, object]]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for match in matches:
        rows.append(
            {
                "event": match["event"],
                "phase": match["phase"],
                "team_1": match.get("team_1", ""),
                "team_2": match.get("team_2", ""),
                "winner": match.get("winner", ""),
                "loser": match.get("loser", ""),
                "series_score": match.get("series_score", ""),
            }
        )
    return rows


def build_team_rows(matches: list[dict[str, object]]) -> tuple[list[dict[str, object]], dict[str, dict[str, object]]]:
    grouped: dict[tuple[str, str, str], dict[str, object]] = defaultdict(
        lambda: {
            "event": "",
            "phase": "",
            "team": "",
            "series_wins": 0,
            "series_losses": 0,
            "map_wins": 0,
            "map_losses": 0,
            "bans_used": Counter(),
            "bans_received": Counter(),
        }
    )

    for match in matches:
        event = str(match["event"])
        phase = str(match["phase"])
        team_1 = str(match.get("team_1", ""))
        team_2 = str(match.get("team_2", ""))
        winner = str(match.get("winner", ""))
        loser = str(match.get("loser", ""))

        for team in sorted({team_1, team_2} & KOREA_TEAMS):
            entry = grouped[(event, phase, team)]
            entry["event"] = event
            entry["phase"] = phase
            entry["team"] = team
            if team == winner:
                entry["series_wins"] = int(entry["series_wins"]) + 1
            elif team == loser:
                entry["series_losses"] = int(entry["series_losses"]) + 1

        for game_map in match["maps"]:
            map_winner = str(game_map["winner"])
            map_loser = team_2 if map_winner == team_1 else team_1
            if map_winner in KOREA_TEAMS:
                grouped[(event, phase, map_winner)]["map_wins"] = int(grouped[(event, phase, map_winner)]["map_wins"]) + 1
            if map_loser in KOREA_TEAMS:
                grouped[(event, phase, map_loser)]["map_losses"] = int(grouped[(event, phase, map_loser)]["map_losses"]) + 1

        for ban in match["bans"]:
            banning_team = str(ban["team"])
            banned_team = team_2 if banning_team == team_1 else team_1
            hero = str(ban["hero"])
            if banning_team in KOREA_TEAMS:
                grouped[(event, phase, banning_team)]["bans_used"][hero] += 1
            if banned_team in KOREA_TEAMS:
                grouped[(event, phase, banned_team)]["bans_received"][hero] += 1

    csv_rows: list[dict[str, object]] = []
    payload_rows: dict[str, dict[str, object]] = {}
    for key in sorted(grouped):
        entry = grouped[key]
        map_total = int(entry["map_wins"]) + int(entry["map_losses"])
        public_entry = {
            "event": entry["event"],
            "phase": entry["phase"],
            "team": entry["team"],
            "series_wins": entry["series_wins"],
            "series_losses": entry["series_losses"],
            "map_wins": entry["map_wins"],
            "map_losses": entry["map_losses"],
            "map_win_rate": round(int(entry["map_wins"]) / map_total * 100, 1) if map_total else 0.0,
        }
        csv_rows.append(public_entry)
        payload_rows["||".join(key)] = {
            **public_entry,
            "bans_used": counter_rows(entry["bans_used"]),
            "bans_received": counter_rows(entry["bans_received"]),
        }

    return csv_rows, payload_rows


def counter_rows(counter: Counter[str]) -> list[dict[str, object]]:
    return [{"hero": hero, "count": count} for hero, count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))]


def event_from_review_path(path: Path) -> str | None:
    if path.name.startswith("OWCS_KOREA_2026_"):
        return "Korea Stage"
    if path.name.startswith("OWCS_ASIA_2026_"):
        return "Asia Stage"
    return None


def phase_from_review_path(path: Path, text: str) -> str:
    haystack = f"{path.name}\n{text[:1200]}".lower()
    if "asia_2026_group_stage" in haystack or "group stage" in haystack:
        return "Group Stage"
    if "playoff" in haystack or "grand final" in haystack or "bracket" in haystack:
        return "Playoff"
    if "lcq" in haystack:
        return "LCQ"
    if "seeding" in haystack:
        return "Seeding Decider"
    return "Regular Season"


def parse_elapsed_to_minutes(text: str) -> float | None:
    match = re.fullmatch(r"(\d+):(\d{1,2})", text.strip())
    if not match:
        return None
    return int(match.group(1)) + int(match.group(2)) / 60.0


def parse_int(text: str) -> int | None:
    cleaned = text.replace(",", "").strip()
    if not re.fullmatch(r"\d+", cleaned):
        return None
    return int(cleaned)


def parse_player_stat_files() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    paths = sorted(ROOT.glob("OWCS_KOREA_2026_*_STATS_REVIEW.md")) + sorted(ROOT.glob("OWCS_ASIA_2026_*_STATS_REVIEW.md"))

    for path in paths:
        event = event_from_review_path(path)
        if not event:
            continue
        text = path.read_text(encoding="utf-8")
        phase = phase_from_review_path(path, text)
        current_elapsed: float | None = None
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
                current_team = team if team in KOREA_TEAMS else None
                in_table = False
                continue

            if stripped.startswith("| Player | Role |"):
                in_table = current_team is not None and current_elapsed is not None
                continue

            if in_table and re.match(r"^\|\s*:?-{3,}", stripped):
                continue

            if in_table and stripped.startswith("|"):
                cols = [col.strip() for col in stripped.strip("|").split("|")]
                if len(cols) != 8 or current_team is None or current_elapsed is None:
                    continue
                player, role, e, a, d, dmg, healing, mit = cols
                parsed = [parse_int(value) for value in (e, a, d, dmg, healing, mit)]
                if any(value is None for value in parsed):
                    continue
                rows.append(
                    {
                        "event": event,
                        "phase": phase,
                        "team": current_team,
                        "player": player,
                        "role": role,
                        "maps": 1,
                        "minutes": current_elapsed,
                        "e": parsed[0],
                        "a": parsed[1],
                        "d": parsed[2],
                        "dmg": parsed[3],
                        "h": parsed[4],
                        "mit": parsed[5],
                    }
                )
                continue

            if in_table and not stripped.startswith("|"):
                in_table = False

    return rows


def aggregate_player_rows(raw_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str, str, str], dict[str, object]] = defaultdict(
        lambda: {
            "event": "",
            "phase": "",
            "team": "",
            "player": "",
            "role": "",
            "maps": 0,
            "minutes": 0.0,
            "e": 0,
            "a": 0,
            "d": 0,
            "dmg": 0,
            "h": 0,
            "mit": 0,
        }
    )

    for row in raw_rows:
        key = (str(row["event"]), str(row["phase"]), str(row["team"]), str(row["player"]), str(row["role"]))
        entry = grouped[key]
        for field in ("event", "phase", "team", "player", "role"):
            entry[field] = row[field]
        entry["maps"] = int(entry["maps"]) + 1
        entry["minutes"] = float(entry["minutes"]) + float(row["minutes"])
        for field in ("e", "a", "d", "dmg", "h", "mit"):
            entry[field] = int(entry[field]) + int(row[field])

    return [with_rates(row) for _, row in sorted(grouped.items())]


def with_rates(row: dict[str, object]) -> dict[str, object]:
    minutes = float(row["minutes"])
    public = {
        "event": row["event"],
        "phase": row["phase"],
        "team": row["team"],
        "player": row["player"],
        "role": row["role"],
        "maps": int(row["maps"]),
        "minutes": round(minutes, 2),
        "e": int(row["e"]),
        "a": int(row["a"]),
        "d": int(row["d"]),
        "dmg": int(row["dmg"]),
        "h": int(row["h"]),
        "mit": int(row["mit"]),
    }
    for source, target in (
        ("e", "e_per_10"),
        ("a", "a_per_10"),
        ("d", "d_per_10"),
        ("dmg", "dmg_per_10"),
        ("h", "h_per_10"),
        ("mit", "mit_per_10"),
    ):
        public[target] = round(int(row[source]) / minutes * 10, 2) if minutes else 0.0
    return public


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_html(player_rows: list[dict[str, object]], team_rows: dict[str, dict[str, object]], result_rows: list[dict[str, object]]) -> str:
    payload = {
        "teams": sorted(KOREA_TEAMS),
        "players": player_rows,
        "teamStats": list(team_rows.values()),
        "results": result_rows,
    }
    payload_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Korea Teams With Asia Stage Stats</title>
  <style>
    :root {{
      --bg: #071018;
      --panel: #101923;
      --panel-2: #142232;
      --line: #25364a;
      --text: #eef6fb;
      --muted: #a5b6c7;
      --accent: #4fc3b1;
      --accent-2: #ffb15f;
      --danger: #ff7f9f;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", "Noto Sans KR", sans-serif;
      background: linear-gradient(180deg, #06101a 0%, var(--bg) 100%);
      color: var(--text);
    }}
    .wrap {{ width: min(1480px, calc(100vw - 32px)); margin: 0 auto; padding: 24px 0 44px; }}
    header {{
      display: flex;
      justify-content: space-between;
      gap: 18px;
      align-items: end;
      padding: 18px 0 22px;
      border-bottom: 1px solid var(--line);
    }}
    h1 {{ margin: 0; font-size: 32px; }}
    .sub {{ margin: 8px 0 0; color: var(--muted); }}
    .controls {{
      display: grid;
      grid-template-columns: 1.1fr 1fr 1fr 1fr;
      gap: 12px;
      margin: 18px 0;
    }}
    label {{ display: grid; gap: 6px; color: var(--muted); font-size: 12px; }}
    select, input {{
      width: 100%;
      background: var(--panel);
      color: var(--text);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 10px 11px;
      font: inherit;
    }}
    .cards {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin-bottom: 18px; }}
    .card, .panel {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: 0 14px 28px rgba(0,0,0,.18);
    }}
    .card {{ padding: 16px; }}
    .card .label {{ color: var(--muted); font-size: 12px; text-transform: uppercase; }}
    .card .value {{ margin-top: 8px; font-size: 28px; font-weight: 800; }}
    .grid {{ display: grid; grid-template-columns: 1fr; gap: 18px; }}
    .panel {{ padding: 16px; overflow: hidden; }}
    .panel h2 {{ margin: 0 0 12px; font-size: 19px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
    th, td {{ padding: 9px 10px; border-bottom: 1px solid rgba(255,255,255,.07); text-align: right; white-space: nowrap; }}
    th {{ color: var(--muted); font-size: 11px; text-transform: uppercase; cursor: pointer; }}
    td:first-child, th:first-child, td:nth-child(2), th:nth-child(2), td:nth-child(3), th:nth-child(3) {{ text-align: left; }}
    .muted {{ color: var(--muted); }}
    .team-grid {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}
    .team-card {{ background: var(--panel-2); border: 1px solid var(--line); border-radius: 8px; padding: 14px; }}
    .team-card h3 {{ margin: 0 0 10px; font-size: 16px; }}
    .record {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px; }}
    .record div {{ background: rgba(255,255,255,.04); border-radius: 8px; padding: 10px; }}
    .record b {{ display: block; margin-top: 4px; font-size: 17px; }}
    .ban-row {{ display: flex; justify-content: space-between; gap: 10px; color: var(--muted); padding: 3px 0; }}
    @media (max-width: 980px) {{
      header {{ display: block; }}
      .controls, .cards, .team-grid {{ grid-template-columns: 1fr; }}
      .panel {{ overflow-x: auto; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <h1>Korea Teams With Asia Stage Stats</h1>
        <p class="sub">ZETA DIVISION, T1, Team Falcons, Crazy Raccoon 경기와 선수 스탯 합산.</p>
      </div>
    </header>

    <section class="controls">
      <label>Scope
        <select id="scope">
          <option value="All">All</option>
          <option value="Korea Stage">Korea Stage</option>
          <option value="Asia Stage">Asia Stage</option>
        </select>
      </label>
      <label>Team
        <select id="team"></select>
      </label>
      <label>Role
        <select id="role">
          <option value="All">All</option>
          <option value="Tank">Tank</option>
          <option value="DPS">DPS</option>
          <option value="Support">Support</option>
        </select>
      </label>
      <label>Search
        <input id="search" type="search" placeholder="Player or team" />
      </label>
    </section>

    <section class="cards" id="cards"></section>
    <section class="grid">
      <div class="panel">
        <h2>Player Stats</h2>
        <div id="playerTable"></div>
      </div>
      <div class="panel">
        <h2>Team Results</h2>
        <div id="teamCards" class="team-grid"></div>
      </div>
      <div class="panel">
        <h2>Match Results</h2>
        <div id="matchTable"></div>
      </div>
    </section>
  </div>

  <script>
    const DATA = {payload_json};
    const $ = (id) => document.getElementById(id);
    const state = {{ sort: "dmg_per_10", dir: "desc" }};
    const numeric = ["maps","minutes","e","a","d","dmg","h","mit","e_per_10","a_per_10","d_per_10","dmg_per_10","h_per_10","mit_per_10"];

    function scopeRows(rows) {{
      const scope = $("scope").value;
      const team = $("team").value;
      const role = $("role").value;
      const query = $("search").value.trim().toLowerCase();
      return rows
        .filter((row) => scope === "All" || row.event === scope)
        .filter((row) => team === "All" || row.team === team)
        .filter((row) => !row.role || role === "All" || row.role === role)
        .filter((row) => !query || String(row.player || "").toLowerCase().includes(query) || String(row.team || "").toLowerCase().includes(query));
    }}

    function aggregatePlayers(rows) {{
      const grouped = new Map();
      for (const row of rows) {{
        const key = `${{row.team}}||${{row.player}}||${{row.role}}`;
        if (!grouped.has(key)) grouped.set(key, {{ team: row.team, player: row.player, role: row.role, maps: 0, minutes: 0, e: 0, a: 0, d: 0, dmg: 0, h: 0, mit: 0 }});
        const entry = grouped.get(key);
        for (const field of ["maps","e","a","d","dmg","h","mit"]) entry[field] += Number(row[field] || 0);
        entry.minutes += Number(row.minutes || 0);
      }}
      return Array.from(grouped.values()).map(withRates);
    }}

    function aggregateTeams(rows) {{
      const grouped = new Map();
      for (const row of rows.filter((r) => $("scope").value === "All" || r.event === $("scope").value)) {{
        if ($("team").value !== "All" && row.team !== $("team").value) continue;
        if (!grouped.has(row.team)) grouped.set(row.team, {{ team: row.team, series_wins: 0, series_losses: 0, map_wins: 0, map_losses: 0, bans_used: new Map(), bans_received: new Map() }});
        const entry = grouped.get(row.team);
        for (const field of ["series_wins","series_losses","map_wins","map_losses"]) entry[field] += Number(row[field] || 0);
        for (const ban of row.bans_used || []) entry.bans_used.set(ban.hero, (entry.bans_used.get(ban.hero) || 0) + ban.count);
        for (const ban of row.bans_received || []) entry.bans_received.set(ban.hero, (entry.bans_received.get(ban.hero) || 0) + ban.count);
      }}
      return Array.from(grouped.values()).map((row) => {{
        const mapTotal = row.map_wins + row.map_losses;
        return {{ ...row, map_win_rate: mapTotal ? row.map_wins / mapTotal * 100 : 0 }};
      }});
    }}

    function withRates(row) {{
      const minutes = Number(row.minutes || 0);
      const out = {{ ...row, minutes: Number(minutes.toFixed(2)) }};
      for (const [source, target] of [["e","e_per_10"],["a","a_per_10"],["d","d_per_10"],["dmg","dmg_per_10"],["h","h_per_10"],["mit","mit_per_10"]]) {{
        out[target] = minutes ? Number((Number(row[source] || 0) / minutes * 10).toFixed(2)) : 0;
      }}
      return out;
    }}

    function sortRows(rows) {{
      return rows.sort((a, b) => {{
        const av = a[state.sort];
        const bv = b[state.sort];
        let result = numeric.includes(state.sort) ? Number(av) - Number(bv) : String(av).localeCompare(String(bv));
        return state.dir === "asc" ? result : -result;
      }});
    }}

    function fmt(value) {{
      return typeof value === "number" ? value.toLocaleString(undefined, {{ maximumFractionDigits: 2 }}) : value;
    }}

    function renderCards(players, teams) {{
      const totals = players.reduce((acc, row) => {{
        acc.maps += row.maps; acc.minutes += row.minutes; acc.dmg += row.dmg; acc.h += row.h;
        return acc;
      }}, {{ maps: 0, minutes: 0, dmg: 0, h: 0 }});
      const seriesWins = teams.reduce((sum, row) => sum + row.series_wins, 0);
      const seriesLosses = teams.reduce((sum, row) => sum + row.series_losses, 0);
      $("cards").innerHTML = [
        ["Players", players.length],
        ["Player Maps", totals.maps],
        ["Series Record", `${{seriesWins}}-${{seriesLosses}}`],
        ["Minutes", totals.minutes.toFixed(1)]
      ].map(([label, value]) => `<div class="card"><div class="label">${{label}}</div><div class="value">${{value}}</div></div>`).join("");
    }}

    function renderPlayerTable(rows) {{
      const cols = [["team","Team"],["player","Player"],["role","Role"],["maps","Maps"],["minutes","Min"],["e","E"],["a","A"],["d","D"],["dmg","DMG"],["h","H"],["mit","MIT"],["e_per_10","E/10"],["dmg_per_10","DMG/10"],["h_per_10","H/10"],["mit_per_10","MIT/10"]];
      $("playerTable").innerHTML = `<table><thead><tr>${{cols.map(([key, label]) => `<th data-sort="${{key}}">${{label}}</th>`).join("")}}</tr></thead><tbody>${{rows.map((row) => `<tr>${{cols.map(([key]) => `<td>${{fmt(row[key])}}</td>`).join("")}}</tr>`).join("")}}</tbody></table>`;
      document.querySelectorAll("[data-sort]").forEach((th) => th.addEventListener("click", () => {{
        const key = th.dataset.sort;
        state.dir = state.sort === key && state.dir === "desc" ? "asc" : "desc";
        state.sort = key;
        render();
      }}));
    }}

    function renderTeams(rows) {{
      function banList(map) {{
        const items = Array.from(map.entries()).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 5);
        return items.length ? items.map(([hero, count]) => `<div class="ban-row"><span>${{hero}}</span><b>${{count}}</b></div>`).join("") : '<div class="muted">No bans</div>';
      }}
      $("teamCards").innerHTML = rows.map((row) => `<div class="team-card">
        <h3>${{row.team}}</h3>
        <div class="record">
          <div><span class="muted">Series</span><b>${{row.series_wins}}-${{row.series_losses}}</b></div>
          <div><span class="muted">Maps</span><b>${{row.map_wins}}-${{row.map_losses}} (${{row.map_win_rate.toFixed(1)}}%)</b></div>
        </div>
        <div class="muted">Bans Used</div>${{banList(row.bans_used)}}
        <div class="muted" style="margin-top:8px">Bans Received</div>${{banList(row.bans_received)}}
      </div>`).join("");
    }}

    function renderMatches() {{
      const scope = $("scope").value;
      const team = $("team").value;
      const rows = DATA.results
        .filter((row) => scope === "All" || row.event === scope)
        .filter((row) => team === "All" || row.team_1 === team || row.team_2 === team);
      $("matchTable").innerHTML = `<table><thead><tr><th>Event</th><th>Phase</th><th>Team 1</th><th>Team 2</th><th>Winner</th><th>Loser</th><th>Score</th></tr></thead><tbody>${{rows.map((row) => `<tr><td>${{row.event}}</td><td>${{row.phase}}</td><td>${{row.team_1}}</td><td>${{row.team_2}}</td><td>${{row.winner}}</td><td>${{row.loser}}</td><td>${{row.series_score}}</td></tr>`).join("")}}</tbody></table>`;
    }}

    function render() {{
      const players = sortRows(aggregatePlayers(scopeRows(DATA.players)));
      const teams = aggregateTeams(DATA.teamStats).sort((a, b) => b.map_win_rate - a.map_win_rate || a.team.localeCompare(b.team));
      renderCards(players, teams);
      renderPlayerTable(players);
      renderTeams(teams);
      renderMatches();
    }}

    $("team").innerHTML = '<option value="All">All</option>' + DATA.teams.map((team) => `<option value="${{team}}">${{team}}</option>`).join("");
    ["scope","team","role","search"].forEach((id) => $(id).addEventListener("input", render));
    render();
  </script>
</body>
</html>
"""


def main() -> None:
    matches: list[dict[str, object]] = []
    for event, path in RESULT_INPUTS:
        matches.extend(parse_results_file(event, path))

    result_rows = build_result_rows(matches)
    team_csv_rows, team_payload_rows = build_team_rows(matches)
    player_rows = aggregate_player_rows(parse_player_stat_files())

    write_csv(
        PREVIEW_DIR / "korea_team_results_with_asia.csv",
        result_rows,
        ["event", "phase", "team_1", "team_2", "winner", "loser", "series_score"],
    )
    write_csv(
        PREVIEW_DIR / "korea_player_stats_with_asia.csv",
        player_rows,
        ["event", "phase", "team", "player", "role", "maps", "minutes", "e", "a", "d", "dmg", "h", "mit", "e_per_10", "a_per_10", "d_per_10", "dmg_per_10", "h_per_10", "mit_per_10"],
    )
    write_csv(
        PREVIEW_DIR / "korea_team_stats_with_asia.csv",
        team_csv_rows,
        ["event", "phase", "team", "series_wins", "series_losses", "map_wins", "map_losses", "map_win_rate"],
    )
    OUTPUT_HTML.write_text(build_html(player_rows, team_payload_rows, result_rows), encoding="utf-8")

    print(f"matches={len(result_rows)}")
    print(f"team_rows={len(team_csv_rows)}")
    print(f"player_rows={len(player_rows)}")
    print(f"output={OUTPUT_HTML.name}")


if __name__ == "__main__":
    main()
