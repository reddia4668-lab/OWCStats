from __future__ import annotations

import json
from pathlib import Path

from build_owcs_player_scatter import load_roster_names, load_rows, normalize_rows


ROOT = Path(__file__).resolve().parent
OUTPUT_PATH = ROOT / "owcs_korea_2026_support_scatter_explorer.html"

TEAM_COLORS = {
    "ZETA DIVISION": "#CEFF00",
    "Team Falcons": "#02BD70",
    "Crazy Raccoon": "#E11919",
    "T1": "#E2012D",
    "Cheeseburger": "#FFBE17",
    "ONSIDE GAMING": "#E2E319",
    "ZAN Esports": "#828493",
    "Poker Face": "#501F64",
    "New Era": "#1A1662",
}

ROLE_ORDER = ["Support", "DPS", "Tank"]

METRICS = [
    {"key": "dmg_per_10", "label": "DMG/10", "title": "DAMAGE per 10 min."},
    {"key": "heal_per_10", "label": "H/10", "title": "HEALING per 10 min."},
    {"key": "elim_per_10", "label": "E/10", "title": "KILLS per 10 min."},
    {"key": "assist_per_10", "label": "A/10", "title": "ASSISTS per 10 min."},
    {"key": "death_per_10", "label": "D/10", "title": "DEATHS per 10 min."},
    {"key": "ed_ratio", "label": "E/D", "title": "KILLS per LIFE"},
    {"key": "mit_per_10", "label": "MIT/10", "title": "MITIGATION per 10 min."},
]

DEFAULT_METRIC_PAIR = {
    "Support": {"x": "dmg_per_10", "y": "heal_per_10"},
    "DPS": {"x": "dmg_per_10", "y": "ed_ratio"},
    "Tank": {"x": "dmg_per_10", "y": "elim_per_10"},
}


def load_role_rows() -> tuple[dict[str, list[dict[str, object]]], list[str]]:
    canonical = load_roster_names()
    role_rows: dict[str, list[dict[str, object]]] = {}
    teams: set[str] = set()
    for role_name in ROLE_ORDER:
        rows = normalize_rows(load_rows(role_name, canonical))
        role_rows[role_name] = rows
        teams.update(str(row["team"]) for row in rows)
    return role_rows, sorted(teams)


def build_html() -> str:
    role_rows, all_teams = load_role_rows()
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OWCS Korea 2026 Role Scatter Explorer</title>
  <style>
    :root {{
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
      --shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", Arial, sans-serif;
      background:
        radial-gradient(circle at top left, rgba(29,78,216,.08), transparent 30%),
        radial-gradient(circle at bottom right, rgba(148,163,184,.12), transparent 26%),
        linear-gradient(180deg, #f8fafc 0%, #eef2f6 100%);
      color: var(--text);
    }}
    .page {{
      width: min(1440px, calc(100vw - 28px));
      margin: 0 auto;
      padding: 24px 0 40px;
    }}
    .hero, .panel {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 24px;
      box-shadow: var(--shadow);
    }}
    .hero {{
      padding: 22px 28px;
      margin-bottom: 18px;
      background: linear-gradient(135deg, #ffffff, #f8fafc);
    }}
    .hero h1 {{
      margin: 0;
      font-size: clamp(28px, 3.6vw, 40px);
      line-height: 1.04;
    }}
    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 320px;
      gap: 18px;
      align-items: start;
    }}
    .panel {{
      padding: 18px;
    }}
    .main-stack,
    .stack {{
      display: grid;
      gap: 18px;
    }}
    .axis-panel {{
      position: sticky;
      top: 20px;
    }}
    .panel h2 {{
      margin: 0 0 12px;
      font-size: 18px;
    }}
    .subhead {{
      margin: 0 0 8px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: .08em;
    }}
    .toggle-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }}
    .role-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
      margin-bottom: 16px;
    }}
    button {{
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      border-radius: 14px;
      padding: 11px 12px;
      cursor: pointer;
      transition: .18s ease;
      font: inherit;
    }}
    button:hover {{
      border-color: var(--line-strong);
      transform: translateY(-1px);
      background: #ffffff;
    }}
    button.active {{
      background: linear-gradient(135deg, var(--accent-soft), #eff6ff);
      border-color: #93c5fd;
      box-shadow: inset 0 0 0 1px rgba(29,78,216,.08);
    }}
    .role-button {{
      min-height: 54px;
      text-align: center;
      font-weight: 700;
    }}
    .chart-frame {{
      background: linear-gradient(180deg, #ffffff, #f8fafc);
      border: 1px solid var(--line);
      border-radius: 22px;
      padding: 16px;
      overflow: hidden;
    }}
    .chart-copy {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 14px;
      margin-bottom: 12px;
    }}
    .chart-copy h2 {{
      margin: 0 0 6px;
      font-size: 22px;
    }}
    .chart-copy p {{
      margin: 0;
      color: var(--muted);
      line-height: 1.5;
      max-width: 720px;
    }}
    svg {{
      width: 100%;
      height: 640px;
      display: block;
      border-radius: 18px;
      background: #f8fbff;
    }}
    .legend {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px 14px;
      margin-top: 12px;
    }}
    .legend-item {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      color: var(--muted);
      font-size: 13px;
    }}
    .legend-item .swatch {{
      width: 12px;
      height: 12px;
      border-radius: 999px;
      flex: none;
    }}
    .empty-note {{
      margin-top: 12px;
      color: var(--muted);
      font-size: 13px;
      min-height: 20px;
    }}
    .team-actions {{
      display: flex;
      gap: 8px;
      margin-bottom: 10px;
    }}
    .team-actions button {{
      flex: 1;
      padding: 10px 12px;
      font-size: 13px;
    }}
    .team-list {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 10px;
    }}
    .team-chip {{
      display: grid;
      grid-template-columns: 14px 1fr auto;
      align-items: center;
      gap: 10px;
      text-align: left;
      min-height: 56px;
    }}
    .team-dot {{
      width: 14px;
      height: 14px;
      border-radius: 999px;
      box-shadow: 0 0 0 2px rgba(255,255,255,.7);
    }}
    .team-count {{
      color: var(--muted);
      font-size: 12px;
      font-variant-numeric: tabular-nums;
    }}
    @media (max-width: 1080px) {{
      .layout {{
        grid-template-columns: 1fr;
      }}
      .axis-panel {{
        position: static;
      }}
    }}
    @media (max-width: 720px) {{
      .page {{
        width: min(100vw - 18px, 1440px);
        padding: 14px 0 24px;
      }}
      .hero, .panel {{
        border-radius: 20px;
      }}
      .hero {{
        padding: 18px;
      }}
      .panel {{
        padding: 14px;
      }}
      .toggle-grid,
      .role-grid,
      .team-list {{
        grid-template-columns: 1fr;
      }}
      svg {{
        height: 500px;
      }}
    }}
  </style>
</head>
<body>
  <div class="page">
    <section class="hero">
      <h1 id="pageTitle">OWCS Korea 2026 Support</h1>
    </section>

    <div class="layout">
      <main class="main-stack">
        <section class="panel">
          <div id="chartShell">
            <div class="chart-frame">
              <div class="chart-copy">
                <div>
                  <h2 id="chartTitle">Support DMG/10 vs H/10</h2>
                  <p id="chartSubtitle">Axis bounds snap to clean integers.</p>
                </div>
              </div>
              <svg id="chart" viewBox="0 0 1200 640" aria-label="Role scatter chart"></svg>
              <div id="legend" class="legend"></div>
              <div id="emptyNote" class="empty-note"></div>
            </div>
          </div>
        </section>

        <section class="panel">
          <h2>Team Filter</h2>
          <div class="team-actions">
            <button id="showAllTeams" type="button">Show All</button>
            <button id="clearTeams" type="button">Clear</button>
          </div>
          <div id="teamButtons" class="team-list"></div>
        </section>
      </main>

      <aside class="stack axis-panel">
        <section class="panel">
          <h2>Role</h2>
          <div id="roleButtons" class="role-grid"></div>
          <h2>Axis Selection</h2>
          <p class="subhead">X Axis</p>
          <div id="xMetricButtons" class="toggle-grid"></div>
          <p class="subhead" style="margin-top:16px;">Y Axis</p>
          <div id="yMetricButtons" class="toggle-grid"></div>
        </section>
      </aside>
    </div>
  </div>

  <script>
    const TEAM_COLORS = {json.dumps(TEAM_COLORS, ensure_ascii=False)};
    const METRICS = {json.dumps(METRICS, ensure_ascii=False)};
    const ROLE_ORDER = {json.dumps(ROLE_ORDER, ensure_ascii=False)};
    const DEFAULT_METRIC_PAIR = {json.dumps(DEFAULT_METRIC_PAIR, ensure_ascii=False)};
    const ROLE_ROWS = {json.dumps(role_rows, ensure_ascii=False)};
    const ALL_TEAMS = {json.dumps(all_teams, ensure_ascii=False)};

    const state = {{
      role: "Support",
      xMetric: DEFAULT_METRIC_PAIR.Support.x,
      yMetric: DEFAULT_METRIC_PAIR.Support.y,
      teams: new Set(ALL_TEAMS)
    }};

    let previousChartState = null;
    let animationFrameId = null;
    let animationVersion = 0;

    const esc = (value) => String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");

    function metricMeta(key) {{
      return METRICS.find((metric) => metric.key === key);
    }}

    function roleRows(role = state.role) {{
      return ROLE_ROWS[role] || [];
    }}

    function filteredRows() {{
      return roleRows().filter((row) => state.teams.has(row.team));
    }}

    function formatTick(value) {{
      return Math.round(value).toLocaleString("en-US");
    }}

    function roundDown(value, unit) {{
      return Math.floor(value / unit) * unit;
    }}

    function roundUp(value, unit) {{
      return Math.ceil(value / unit) * unit;
    }}

    function snapUnit(maxValue) {{
      if (maxValue >= 1000) return 100;
      if (maxValue >= 100) return 10;
      return 1;
    }}

    function buildAxis(values) {{
      const safeValues = values.length ? values : [0];
      const dataMin = Math.min(...safeValues);
      const dataMax = Math.max(...safeValues);
      const unit = snapUnit(Math.max(Math.abs(dataMin), Math.abs(dataMax)));

      let min = roundDown(dataMin, unit);
      let max = roundUp(dataMax, unit);

      if (min === max) {{
        if (max === 0) {{
          max = unit * 5;
        }} else {{
          min -= unit;
          max += unit;
        }}
      }}

      const span = max - min;
      let roughStep = span / 5;
      if (roughStep <= 0) roughStep = unit;

      const stepCandidates = [1, 2, 5, 10].map((multiplier) => multiplier * unit);
      let step = stepCandidates.find((candidate) => candidate >= roughStep) || stepCandidates[stepCandidates.length - 1] * 2;

      min = roundDown(min, step);
      max = roundUp(max, step);

      while ((max - min) / step < 4) {{
        step = Math.max(unit, step / 2);
        if (step % unit !== 0) break;
        min = roundDown(min, step);
        max = roundUp(max, step);
      }}

      const ticks = [];
      for (let value = min; value <= max + step * 0.5; value += step) {{
        ticks.push(value);
      }}

      return {{ min, max, ticks }};
    }}

    function scale(value, dataMin, dataMax, pixelMin, pixelMax) {{
      if (dataMax === dataMin) {{
        return (pixelMin + pixelMax) / 2;
      }}
      const ratio = (value - dataMin) / (dataMax - dataMin);
      return pixelMin + ratio * (pixelMax - pixelMin);
    }}

    function renderRoleButtons() {{
      const container = document.getElementById("roleButtons");
      container.innerHTML = ROLE_ORDER.map((role) => `
        <button type="button" class="role-button ${{role === state.role ? "active" : ""}}" data-role="${{role}}">${{role}}</button>
      `).join("");
    }}

    function renderMetricButtons(containerId, activeKey) {{
      const container = document.getElementById(containerId);
      container.innerHTML = METRICS.map((metric) => `
        <button type="button" class="${{metric.key === activeKey ? "active" : ""}}" data-key="${{metric.key}}">${{metric.label}}</button>
      `).join("");
    }}

    function renderTeamButtons() {{
      const rows = roleRows();
      const container = document.getElementById("teamButtons");
      container.innerHTML = ALL_TEAMS.map((team) => {{
        const count = rows.filter((row) => row.team === team).length;
        const active = state.teams.has(team);
        const color = TEAM_COLORS[team] || "#6b7280";
        return `
          <button type="button" class="team-chip ${{active ? "active" : ""}}" data-team="${{team}}">
            <span class="team-dot" style="background:${{color}};"></span>
            <span>${{team}}</span>
            <span class="team-count">${{count}}</span>
          </button>
        `;
      }}).join("");
    }}

    function renderLegend(rows) {{
      const legend = document.getElementById("legend");
      const presentTeams = ALL_TEAMS.filter((team) => rows.some((row) => row.team === team));
      legend.innerHTML = presentTeams.map((team) => `
        <span class="legend-item">
          <span class="swatch" style="background:${{TEAM_COLORS[team] || "#6b7280"}};"></span>
          <span>${{team}}</span>
        </span>
      `).join("");
    }}

    function renderChart(rows) {{
      const width = 1200;
      const height = 640;
      const margin = {{ top: 30, right: 70, bottom: 84, left: 92 }};
      const plotWidth = width - margin.left - margin.right;
      const plotHeight = height - margin.top - margin.bottom;
      const referenceRows = rows.length ? rows : roleRows();
      const nextChartState = {{
        axis: {{
          x: buildAxis(referenceRows.map((row) => Number(row[state.xMetric]))),
          y: buildAxis(referenceRows.map((row) => Number(row[state.yMetric])))
        }},
        pointMap: new Map(),
        empty: rows.length === 0,
        title: `${{state.role}} ${{metricMeta(state.xMetric).label}} vs ${{metricMeta(state.yMetric).label}}`,
        subtitle: rows.length
          ? `${{rows.length}} players across ${{state.teams.size}} selected teams. Axis bounds snap to clean integers.`
          : `No teams are selected. The chart frame stays visible and uses the full ${{state.role}} data range.`
      }};

      rows.forEach((row) => {{
        nextChartState.pointMap.set(`${{row.team}}::${{row.player}}`, {{
          row,
          x: scale(Number(row[state.xMetric]), nextChartState.axis.x.min, nextChartState.axis.x.max, margin.left, margin.left + plotWidth),
          y: scale(Number(row[state.yMetric]), nextChartState.axis.y.min, nextChartState.axis.y.max, margin.top + plotHeight, margin.top)
        }});
      }});

      if (!previousChartState) {{
        previousChartState = {{ axis: nextChartState.axis, pointMap: new Map(), empty: true }};
      }}

      animationVersion += 1;
      const currentAnimationVersion = animationVersion;

      if (animationFrameId) {{
        cancelAnimationFrame(animationFrameId);
      }}

      const svg = document.getElementById("chart");
      const xMeta = metricMeta(state.xMetric);
      const yMeta = metricMeta(state.yMetric);
      const startChartState = previousChartState;
      const allKeys = new Set([...startChartState.pointMap.keys(), ...nextChartState.pointMap.keys()]);
      const startedAt = performance.now();
      const duration = 320;

      function drawFrame(frameAxis, framePoints, empty) {{
        const grid = [];
        frameAxis.x.ticks.forEach((tick) => {{
          const x = scale(tick, frameAxis.x.min, frameAxis.x.max, margin.left, margin.left + plotWidth);
          grid.push(`<line x1="${{x}}" y1="${{margin.top}}" x2="${{x}}" y2="${{margin.top + plotHeight}}" stroke="#dbe3ec" />`);
          grid.push(`<text x="${{x}}" y="${{height - 28}}" text-anchor="middle" font-family="Arial" font-size="13" font-weight="700" fill="#526176">${{formatTick(tick)}}</text>`);
        }});
        frameAxis.y.ticks.forEach((tick) => {{
          const y = scale(tick, frameAxis.y.min, frameAxis.y.max, margin.top + plotHeight, margin.top);
          grid.push(`<line x1="${{margin.left}}" y1="${{y}}" x2="${{margin.left + plotWidth}}" y2="${{y}}" stroke="#dbe3ec" />`);
          grid.push(`<text x="${{margin.left - 16}}" y="${{y + 5}}" text-anchor="end" font-family="Arial" font-size="13" font-weight="700" fill="#526176">${{formatTick(tick)}}</text>`);
        }});

        const pointsMarkup = framePoints.map((point) => {{
          const color = TEAM_COLORS[point.row.team] || "#6b7280";
          const tooltip = `${{point.row.team}} | ${{point.row.player}} | ${{xMeta.label}} ${{Number(point.row[state.xMetric]).toFixed(2)}} | ${{yMeta.label}} ${{Number(point.row[state.yMetric]).toFixed(2)}}`;
          return `
            <g opacity="${{point.opacity.toFixed(3)}}">
              <circle cx="${{point.x.toFixed(2)}}" cy="${{point.y.toFixed(2)}}" r="8" fill="${{color}}" fill-opacity="0.9" stroke="#ffffff" stroke-width="2">
                <title>${{esc(tooltip)}}</title>
              </circle>
              <text x="${{(point.x + 11).toFixed(2)}}" y="${{(point.y - 11).toFixed(2)}}" font-family="Arial" font-size="12" fill="#1f2937">${{esc(point.row.player)}}</text>
            </g>
          `;
        }}).join("");

        const emptyLabel = empty
          ? `<text x="${{margin.left + plotWidth / 2}}" y="${{margin.top + plotHeight / 2}}" text-anchor="middle" font-family="Arial" font-size="22" font-weight="700" fill="#94a3b8">No team selected</text>`
          : "";

        svg.innerHTML = `
          <rect width="${{width}}" height="${{height}}" fill="#f8fbff"></rect>
          <rect x="${{margin.left}}" y="${{margin.top}}" width="${{plotWidth}}" height="${{plotHeight}}" fill="#ffffff" stroke="#d6dce6"></rect>
          ${{grid.join("")}}
          <text x="${{margin.left + plotWidth / 2}}" y="${{height - 8}}" text-anchor="middle" font-family="Arial" font-size="18" font-weight="700" fill="#1f2937">${{xMeta.title}}</text>
          <text x="28" y="${{margin.top + plotHeight / 2}}" text-anchor="middle" transform="rotate(-90 28 ${{margin.top + plotHeight / 2}})" font-family="Arial" font-size="18" font-weight="700" fill="#1f2937">${{yMeta.title}}</text>
          ${{pointsMarkup}}
          ${{emptyLabel}}
        `;
      }}

      function step(now) {{
        if (currentAnimationVersion !== animationVersion) {{
          return;
        }}

        const t = Math.min(1, (now - startedAt) / duration);
        const eased = 1 - Math.pow(1 - t, 3);
        const frameAxis = {{
          x: {{
            min: startChartState.axis.x.min + ((nextChartState.axis.x.min - startChartState.axis.x.min) * eased),
            max: startChartState.axis.x.max + ((nextChartState.axis.x.max - startChartState.axis.x.max) * eased),
            ticks: t < 0.5 ? startChartState.axis.x.ticks : nextChartState.axis.x.ticks
          }},
          y: {{
            min: startChartState.axis.y.min + ((nextChartState.axis.y.min - startChartState.axis.y.min) * eased),
            max: startChartState.axis.y.max + ((nextChartState.axis.y.max - startChartState.axis.y.max) * eased),
            ticks: t < 0.5 ? startChartState.axis.y.ticks : nextChartState.axis.y.ticks
          }}
        }};

        const framePoints = [];
        allKeys.forEach((key) => {{
          const fromPoint = startChartState.pointMap.get(key);
          const toPoint = nextChartState.pointMap.get(key);
          if (!fromPoint && !toPoint) return;
          const source = fromPoint || toPoint;
          const startX = fromPoint ? fromPoint.x : toPoint.x;
          const startY = fromPoint ? fromPoint.y : toPoint.y;
          const endX = toPoint ? toPoint.x : fromPoint.x;
          const endY = toPoint ? toPoint.y : fromPoint.y;
          const startOpacity = fromPoint ? 1 : 0;
          const endOpacity = toPoint ? 1 : 0;
          framePoints.push({{
            row: source.row,
            x: startX + ((endX - startX) * eased),
            y: startY + ((endY - startY) * eased),
            opacity: startOpacity + ((endOpacity - startOpacity) * eased)
          }});
        }});

        drawFrame(frameAxis, framePoints, nextChartState.empty);
        if (t < 1) {{
          animationFrameId = requestAnimationFrame(step);
        }} else {{
          previousChartState = nextChartState;
          animationFrameId = null;
        }}
      }}

      document.getElementById("pageTitle").textContent = `OWCS Korea 2026 ${{state.role}}`;
      document.getElementById("chartTitle").textContent = nextChartState.title;
      document.getElementById("chartSubtitle").textContent = nextChartState.subtitle;
      document.getElementById("emptyNote").textContent = nextChartState.empty ? "Clear 상태에서도 그래프 위치는 유지됩니다." : "";
      animationFrameId = requestAnimationFrame(step);
    }}

    function render() {{
      renderRoleButtons();
      renderMetricButtons("xMetricButtons", state.xMetric);
      renderMetricButtons("yMetricButtons", state.yMetric);
      renderTeamButtons();
      const rows = filteredRows().sort((a, b) => a.team !== b.team ? a.team.localeCompare(b.team) : a.player.localeCompare(b.player));
      renderChart(rows);
      renderLegend(rows);
    }}

    document.getElementById("roleButtons").addEventListener("click", (event) => {{
      const button = event.target.closest("button[data-role]");
      if (!button) return;
      const nextRole = button.dataset.role;
      if (nextRole === state.role) return;
      state.role = nextRole;
      state.xMetric = DEFAULT_METRIC_PAIR[nextRole].x;
      state.yMetric = DEFAULT_METRIC_PAIR[nextRole].y;
      render();
    }});

    document.getElementById("xMetricButtons").addEventListener("click", (event) => {{
      const button = event.target.closest("button[data-key]");
      if (!button) return;
      const key = button.dataset.key;
      if (key === state.yMetric) return;
      state.xMetric = key;
      render();
    }});

    document.getElementById("yMetricButtons").addEventListener("click", (event) => {{
      const button = event.target.closest("button[data-key]");
      if (!button) return;
      const key = button.dataset.key;
      if (key === state.xMetric) return;
      state.yMetric = key;
      render();
    }});

    document.getElementById("teamButtons").addEventListener("click", (event) => {{
      const button = event.target.closest("button[data-team]");
      if (!button) return;
      const {{ team }} = button.dataset;
      if (state.teams.has(team)) {{
        state.teams.delete(team);
      }} else {{
        state.teams.add(team);
      }}
      render();
    }});

    document.getElementById("showAllTeams").addEventListener("click", () => {{
      state.teams = new Set(ALL_TEAMS);
      render();
    }});

    document.getElementById("clearTeams").addEventListener("click", () => {{
      state.teams = new Set();
      render();
    }});

    render();
  </script>
</body>
</html>
"""


def main() -> None:
    OUTPUT_PATH.write_text(build_html(), encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
