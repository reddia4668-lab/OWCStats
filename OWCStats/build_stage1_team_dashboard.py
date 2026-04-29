import json
from pathlib import Path

from build_stage1_team_stats import RESULT_FILES, build_team_stats, parse_results_file


BASE = Path(r"C:\Users\user\Documents\Playground\OWCStats")
OUTPUT_FILE = BASE / "owcs_korea_2026_stage1_team_dashboard.html"


def pct(wins: int, losses: int) -> float:
    total = wins + losses
    return (wins / total * 100.0) if total else 0.0


def build_payload() -> dict:
    matches = []
    for path in RESULT_FILES:
        matches.extend(parse_results_file(path))

    raw_stats = build_team_stats(matches)
    teams = []

    for team_name in sorted(raw_stats):
        stats = raw_stats[team_name]
        map_rows = []
        for map_name, record in sorted(
            stats["map_stats"].items(),
            key=lambda item: (-(item[1]["wins"] + item[1]["losses"]), item[0]),
        ):
            wins = record["wins"]
            losses = record["losses"]
            map_rows.append(
                {
                    "map": map_name,
                    "wins": wins,
                    "losses": losses,
                    "winRate": round(pct(wins, losses), 1),
                    "games": wins + losses,
                }
            )

        bans_used = [
            {"hero": hero, "count": count}
            for hero, count in sorted(
                stats["bans_used"].items(), key=lambda item: (-item[1], item[0])
            )
        ]
        bans_received = [
            {"hero": hero, "count": count}
            for hero, count in sorted(
                stats["bans_received"].items(), key=lambda item: (-item[1], item[0])
            )
        ]

        teams.append(
            {
                "team": team_name,
                "seriesWins": stats["series_wins"],
                "seriesLosses": stats["series_losses"],
                "seriesWinRate": round(
                    pct(stats["series_wins"], stats["series_losses"]), 1
                ),
                "mapWins": stats["map_wins"],
                "mapLosses": stats["map_losses"],
                "mapWinRate": round(pct(stats["map_wins"], stats["map_losses"]), 1),
                "maps": map_rows,
                "bansUsed": bans_used,
                "bansReceived": bans_received,
            }
        )

    teams.sort(
        key=lambda row: (-row["seriesWinRate"], -row["mapWinRate"], row["team"])
    )

    return {
        "coverage": {
            "matches": len(matches),
            "maps": sum(len(match["maps"]) for match in matches),
            "teams": len(teams),
        },
        "teams": teams,
    }


def build_html(payload: dict) -> str:
    payload_json = json.dumps(payload, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OWCS Korea 2026 Stage 1 Team Dashboard</title>
  <style>
    :root {{
      --bg: #0a1015;
      --panel: #101922;
      --panel-2: #152231;
      --panel-3: #0f2b31;
      --line: #223447;
      --text: #edf5fb;
      --muted: #9db1c2;
      --accent: #ff7a45;
      --accent-2: #5ed6bb;
      --accent-3: #69b6ff;
      --gold: #f2cb68;
      --danger: #ff7f9f;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", "Noto Sans KR", sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at top left, rgba(255,122,69,.14), transparent 28%),
        radial-gradient(circle at top right, rgba(94,214,187,.10), transparent 24%),
        linear-gradient(180deg, #071017 0%, var(--bg) 100%);
    }}
    .wrap {{
      width: min(1460px, calc(100vw - 28px));
      margin: 0 auto;
      padding: 24px 0 40px;
    }}
    .hero {{
      display: grid;
      grid-template-columns: 1.3fr .9fr;
      gap: 18px;
      padding: 24px;
      border-radius: 26px;
      background: linear-gradient(135deg, rgba(255,122,69,.16), rgba(105,182,255,.08));
      border: 1px solid rgba(255,255,255,.08);
      box-shadow: 0 18px 44px rgba(0,0,0,.24);
      margin-bottom: 20px;
    }}
    .hero h1 {{
      margin: 0 0 10px;
      font-size: clamp(30px, 4vw, 48px);
      line-height: 1.02;
    }}
    .hero p {{
      margin: 0;
      color: var(--muted);
      line-height: 1.6;
      font-size: 15px;
    }}
    .hero-stats {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      align-self: stretch;
    }}
    .hero-card, .panel {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 20px;
      box-shadow: 0 12px 30px rgba(0,0,0,.18);
    }}
    .hero-card {{
      padding: 18px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 120px;
    }}
    .hero-card .label {{
      color: var(--muted);
      font-size: 12px;
      letter-spacing: .08em;
      text-transform: uppercase;
      margin-bottom: 8px;
    }}
    .hero-card .value {{
      font-size: 34px;
      font-weight: 800;
      line-height: 1;
    }}
    .hero-card .sub {{
      margin-top: 10px;
      color: var(--muted);
      font-size: 13px;
    }}
    .section {{
      margin-top: 18px;
    }}
    .section-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 12px;
    }}
    .section-head h2 {{
      margin: 0;
      font-size: 22px;
    }}
    .section-head p {{
      margin: 0;
      color: var(--muted);
      font-size: 13px;
    }}
    .panel {{
      padding: 18px;
      overflow: hidden;
    }}
    .overview-grid {{
      display: grid;
      grid-template-columns: 1.2fr .8fr;
      gap: 16px;
    }}
    .chart-box {{
      background: linear-gradient(180deg, rgba(255,255,255,.02), rgba(255,255,255,.01));
      border: 1px solid rgba(255,255,255,.05);
      border-radius: 18px;
      padding: 16px;
    }}
    .chart-box h3 {{
      margin: 0 0 12px;
      font-size: 17px;
    }}
    .team-bars {{
      display: grid;
      gap: 12px;
    }}
    .team-bar-row {{
      display: grid;
      grid-template-columns: 170px 1fr 84px 84px;
      gap: 12px;
      align-items: center;
    }}
    .team-name {{
      font-weight: 700;
      font-size: 14px;
    }}
    .bar-track {{
      position: relative;
      height: 12px;
      border-radius: 999px;
      background: rgba(255,255,255,.06);
      overflow: hidden;
    }}
    .bar-fill {{
      position: absolute;
      inset: 0 auto 0 0;
      border-radius: 999px;
    }}
    .bar-fill.series {{
      background: linear-gradient(90deg, var(--accent), #ffb066);
    }}
    .bar-fill.map {{
      background: linear-gradient(90deg, var(--accent-2), #8ce6d2);
    }}
    .bar-stat {{
      text-align: right;
      font-variant-numeric: tabular-nums;
      font-size: 13px;
      color: var(--muted);
    }}
    .leaderboard {{
      display: grid;
      gap: 10px;
    }}
    .leader-row {{
      display: grid;
      grid-template-columns: 34px 1fr auto;
      gap: 12px;
      align-items: center;
      padding: 12px 14px;
      background: var(--panel-2);
      border-radius: 14px;
      border: 1px solid rgba(255,255,255,.04);
    }}
    .rank {{
      color: var(--gold);
      font-weight: 800;
      text-align: center;
    }}
    .leader-meta strong {{
      display: block;
      font-size: 14px;
    }}
    .leader-meta span {{
      display: block;
      color: var(--muted);
      font-size: 12px;
      margin-top: 4px;
    }}
    .leader-value {{
      font-weight: 800;
      color: var(--accent-2);
      font-variant-numeric: tabular-nums;
    }}
    .team-layout {{
      display: grid;
      grid-template-columns: 320px 1fr;
      gap: 16px;
    }}
    .selector-panel {{
      padding: 16px;
      background: linear-gradient(180deg, rgba(255,255,255,.025), rgba(255,255,255,.01));
      border: 1px solid rgba(255,255,255,.05);
      border-radius: 18px;
    }}
    .selector-panel h3 {{
      margin: 0 0 12px;
      font-size: 18px;
    }}
    select {{
      width: 100%;
      border-radius: 12px;
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      padding: 12px 14px;
      font-size: 14px;
      outline: none;
      margin-bottom: 14px;
    }}
    .summary-grid {{
      display: grid;
      gap: 10px;
    }}
    .summary-card {{
      padding: 14px;
      background: var(--panel-2);
      border: 1px solid rgba(255,255,255,.04);
      border-radius: 14px;
    }}
    .summary-card .label {{
      color: var(--muted);
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: .06em;
      margin-bottom: 7px;
    }}
    .summary-card .value {{
      font-size: 28px;
      font-weight: 800;
    }}
    .summary-card .sub {{
      margin-top: 6px;
      color: var(--muted);
      font-size: 13px;
    }}
    .detail-grid {{
      display: grid;
      grid-template-columns: 1.05fr .95fr;
      gap: 16px;
    }}
    .subgrid {{
      display: grid;
      gap: 16px;
    }}
    .bar-list {{
      display: grid;
      gap: 10px;
    }}
    .value-row {{
      display: grid;
      grid-template-columns: 140px 1fr 54px;
      gap: 10px;
      align-items: center;
      font-size: 13px;
    }}
    .value-label {{
      font-weight: 600;
    }}
    .value-count {{
      text-align: right;
      color: var(--muted);
      font-variant-numeric: tabular-nums;
    }}
    .mini-fill {{
      background: linear-gradient(90deg, var(--accent-3), #9bd3ff);
    }}
    .mini-fill.receive {{
      background: linear-gradient(90deg, var(--danger), #ffb1c3);
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
    }}
    th, td {{
      padding: 11px 10px;
      text-align: left;
      font-size: 13px;
      border-bottom: 1px solid rgba(255,255,255,.05);
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
    }}
    th {{
      color: var(--muted);
      font-weight: 600;
    }}
    tbody tr:hover {{
      background: rgba(255,255,255,.025);
    }}
    .note {{
      color: var(--muted);
      font-size: 12px;
      line-height: 1.5;
      margin-top: 12px;
    }}
    @media (max-width: 1100px) {{
      .hero,
      .overview-grid,
      .team-layout,
      .detail-grid {{
        grid-template-columns: 1fr;
      }}
      .hero-stats {{
        grid-template-columns: repeat(3, minmax(0, 1fr));
      }}
      .team-bar-row {{
        grid-template-columns: 120px 1fr 72px 72px;
      }}
    }}
    @media (max-width: 720px) {{
      .wrap {{
        width: min(100vw - 18px, 100%);
      }}
      .hero,
      .panel {{
        border-radius: 18px;
      }}
      .hero-stats {{
        grid-template-columns: 1fr;
      }}
      .team-bar-row {{
        grid-template-columns: 1fr;
        gap: 6px;
      }}
      .value-row {{
        grid-template-columns: 96px 1fr 42px;
      }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <section class="hero">
      <div>
        <h1>OWCS Korea 2026 Stage 1 Team Dashboard</h1>
        <p>
          정규 시즌 Weeks 1-4 기준 팀 전적, 맵 승률, 밴 성향을 한 화면에서 비교하는 대시보드입니다.
          상단에서는 전체 팀 흐름을 보고, 아래에서는 팀 하나를 골라 맵 풀과 밴 성향을 자세히 볼 수 있습니다.
        </p>
      </div>
      <div class="hero-stats">
        <div class="hero-card">
          <div class="label">Matches</div>
          <div class="value" id="coverageMatches"></div>
          <div class="sub">확인된 Stage 1 시리즈 수</div>
        </div>
        <div class="hero-card">
          <div class="label">Maps</div>
          <div class="value" id="coverageMaps"></div>
          <div class="sub">맵 결과가 기록된 총 맵 수</div>
        </div>
        <div class="hero-card">
          <div class="label">Teams</div>
          <div class="value" id="coverageTeams"></div>
          <div class="sub">한국 지역 참가 팀 수</div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-head">
        <h2>Overall Comparison</h2>
        <p>시리즈 승률과 맵 승률을 같은 축에서 비교합니다.</p>
      </div>
      <div class="overview-grid">
        <div class="panel chart-box">
          <h3>Team Win Rates</h3>
          <div class="team-bars" id="teamBars"></div>
        </div>
        <div class="panel chart-box">
          <h3>Series Win Rate Leaderboard</h3>
          <div class="leaderboard" id="leaderboard"></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-head">
        <h2>Team Deep Dive</h2>
        <p>팀별 전적, 맵 풀, 밴/피밴 빈도를 확인합니다.</p>
      </div>
      <div class="panel team-layout">
        <aside class="selector-panel">
          <h3>Choose Team</h3>
          <select id="teamSelect"></select>
          <div class="summary-grid">
            <div class="summary-card">
              <div class="label">Series Record</div>
              <div class="value" id="seriesRecord"></div>
              <div class="sub" id="seriesRate"></div>
            </div>
            <div class="summary-card">
              <div class="label">Map Record</div>
              <div class="value" id="mapRecord"></div>
              <div class="sub" id="mapRate"></div>
            </div>
            <div class="summary-card">
              <div class="label">Most Played Map</div>
              <div class="value" id="mostPlayedMap"></div>
              <div class="sub" id="mostPlayedMapSub"></div>
            </div>
          </div>
        </aside>
        <div class="detail-grid">
          <div class="subgrid">
            <div class="chart-box">
              <h3>Map Win Rates</h3>
              <table>
                <thead>
                  <tr>
                    <th>Map</th>
                    <th>Record</th>
                    <th>Win Rate</th>
                    <th>Games</th>
                  </tr>
                </thead>
                <tbody id="mapTableBody"></tbody>
              </table>
            </div>
            <div class="chart-box">
              <h3>Most Used Bans</h3>
              <div class="bar-list" id="bansUsedList"></div>
            </div>
          </div>
          <div class="subgrid">
            <div class="chart-box">
              <h3>Most Received Bans</h3>
              <div class="bar-list" id="bansReceivedList"></div>
            </div>
            <div class="chart-box">
              <h3>Reading Notes</h3>
              <div class="note">
                시리즈 승률은 세트 승패 기준이고, 맵 승률은 실제 맵 결과 기준입니다.<br>
                Week 4의 일부 `visible bans` 항목은 화살표 순서는 불명확했지만 팀과 영웅 자체는 보여서 집계에 포함했습니다.<br>
                `Watchpoint Gibraltar` 표기는 `Watchpoint: Gibraltar`로 정규화해 하나의 맵으로 묶었습니다.
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>

  <script>
    const payload = {payload_json};
    const teams = payload.teams;

    const el = (id) => document.getElementById(id);

    function formatPct(value) {{
      return `${{value.toFixed(1)}}%`;
    }}

    function formatRecord(wins, losses) {{
      return `${{wins}}-${{losses}}`;
    }}

    function renderOverview() {{
      el("coverageMatches").textContent = payload.coverage.matches;
      el("coverageMaps").textContent = payload.coverage.maps;
      el("coverageTeams").textContent = payload.coverage.teams;

      el("teamBars").innerHTML = teams.map((team) => `
        <div class="team-bar-row">
          <div class="team-name">${{team.team}}</div>
          <div>
            <div class="bar-track" title="Series Win Rate">
              <div class="bar-fill series" style="width:${{team.seriesWinRate}}%"></div>
            </div>
            <div class="bar-track" title="Map Win Rate" style="margin-top:6px;">
              <div class="bar-fill map" style="width:${{team.mapWinRate}}%"></div>
            </div>
          </div>
          <div class="bar-stat">${{formatPct(team.seriesWinRate)}}</div>
          <div class="bar-stat">${{formatPct(team.mapWinRate)}}</div>
        </div>
      `).join("");

      el("leaderboard").innerHTML = teams.map((team, index) => `
        <div class="leader-row">
          <div class="rank">${{index + 1}}</div>
          <div class="leader-meta">
            <strong>${{team.team}}</strong>
            <span>Series ${{formatRecord(team.seriesWins, team.seriesLosses)}} · Map ${{formatRecord(team.mapWins, team.mapLosses)}}</span>
          </div>
          <div class="leader-value">${{formatPct(team.seriesWinRate)}}</div>
        </div>
      `).join("");
    }}

    function buildValueRows(items, mode) {{
      const topItems = items.slice(0, 8);
      const maxCount = Math.max(...topItems.map((item) => item.count), 1);
      const fillClass = mode === "received" ? "mini-fill receive" : "mini-fill";

      return topItems.map((item) => `
        <div class="value-row">
          <div class="value-label">${{item.hero}}</div>
          <div class="bar-track">
            <div class="${{fillClass}}" style="width:${{(item.count / maxCount) * 100}}%"></div>
          </div>
          <div class="value-count">${{item.count}}</div>
        </div>
      `).join("");
    }}

    function renderTeam(teamName) {{
      const team = teams.find((row) => row.team === teamName) || teams[0];
      const maps = [...team.maps].sort((a, b) => b.games - a.games || b.winRate - a.winRate || a.map.localeCompare(b.map));
      const mostPlayed = maps[0];

      el("seriesRecord").textContent = formatRecord(team.seriesWins, team.seriesLosses);
      el("seriesRate").textContent = `Series win rate ${{formatPct(team.seriesWinRate)}}`;
      el("mapRecord").textContent = formatRecord(team.mapWins, team.mapLosses);
      el("mapRate").textContent = `Map win rate ${{formatPct(team.mapWinRate)}}`;
      el("mostPlayedMap").textContent = mostPlayed ? mostPlayed.map : "-";
      el("mostPlayedMapSub").textContent = mostPlayed
        ? `${{mostPlayed.games}} maps · ${{formatRecord(mostPlayed.wins, mostPlayed.losses)}} · ${{formatPct(mostPlayed.winRate)}}`
        : "No recorded maps";

      el("mapTableBody").innerHTML = maps.map((row) => `
        <tr>
          <td>${{row.map}}</td>
          <td>${{formatRecord(row.wins, row.losses)}}</td>
          <td>${{formatPct(row.winRate)}}</td>
          <td>${{row.games}}</td>
        </tr>
      `).join("");

      el("bansUsedList").innerHTML = buildValueRows(team.bansUsed, "used");
      el("bansReceivedList").innerHTML = buildValueRows(team.bansReceived, "received");
    }}

    function init() {{
      renderOverview();
      const select = el("teamSelect");
      select.innerHTML = teams.map((team) => `<option value="${{team.team}}">${{team.team}}</option>`).join("");
      select.value = teams[0].team;
      select.addEventListener("change", (event) => renderTeam(event.target.value));
      renderTeam(teams[0].team);
    }}

    init();
  </script>
</body>
</html>
"""


def main() -> None:
    payload = build_payload()
    OUTPUT_FILE.write_text(build_html(payload), encoding="utf-8")
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
