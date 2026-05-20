from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from build_global_dashboard import PERIODS, TEAM_COLORS, build_region_period_rows


ROOT = Path(__file__).resolve().parent
OUTPUT_PATH = ROOT / "owcs_2026_player_scatter_explorer.html"

ROLE_ORDER = ["Support", "DPS", "Tank"]
METRICS = [
    {"key": "dmg_per_10", "label": "DMG/10", "title": "Damage per 10 min."},
    {"key": "heal_per_10", "label": "H/10", "title": "Healing per 10 min."},
    {"key": "elim_per_10", "label": "E/10", "title": "Eliminations per 10 min."},
    {"key": "assist_per_10", "label": "A/10", "title": "Assists per 10 min."},
    {"key": "death_per_10", "label": "D/10", "title": "Deaths per 10 min."},
    {"key": "ed_ratio", "label": "E/D", "title": "Eliminations per death"},
    {"key": "mit_per_10", "label": "MIT/10", "title": "Mitigation per 10 min."},
]
DEFAULT_METRIC_PAIR = {
    "Support": {"x": "dmg_per_10", "y": "heal_per_10"},
    "DPS": {"x": "dmg_per_10", "y": "ed_ratio"},
    "Tank": {"x": "dmg_per_10", "y": "mit_per_10"},
}
REGION_LABELS = {"KR": "Korea", "NA": "NA", "EMEA": "EMEA"}


def aggregate_role_rows() -> tuple[dict[str, list[dict[str, object]]], list[dict[str, object]], dict[str, object]]:
    region_period_rows, summary = build_region_period_rows()
    grouped: dict[tuple[str, str, str, str], dict[str, object]] = defaultdict(
        lambda: {
            "region": "",
            "team": "",
            "team_key": "",
            "player": "",
            "role": "",
            "appearances": 0,
            "minutes": 0.0,
            "elims": 0,
            "assists": 0,
            "deaths": 0,
            "damage": 0,
            "healing": 0,
            "mitigation": 0,
        }
    )

    for region, periods in region_period_rows.items():
        for period in PERIODS:
            for row in periods.get(period, []):
                team = str(row["Team"])
                player = str(row["Player"])
                role = str(row["Role"])
                key = (region, team, player.lower(), role)
                entry = grouped[key]
                entry["region"] = region
                entry["team"] = team
                entry["team_key"] = f"{region}::{team}"
                entry["player"] = player
                entry["role"] = role
                entry["appearances"] = int(entry["appearances"]) + int(row["Appearances"])
                entry["minutes"] = float(entry["minutes"]) + float(row["Minutes"])
                entry["elims"] = int(entry["elims"]) + int(row["E"])
                entry["assists"] = int(entry["assists"]) + int(row["A"])
                entry["deaths"] = int(entry["deaths"]) + int(row["D"])
                entry["damage"] = int(entry["damage"]) + int(row["DMG"])
                entry["healing"] = int(entry["healing"]) + int(row["H"])
                entry["mitigation"] = int(entry["mitigation"]) + int(row["MIT"])

    role_rows: dict[str, list[dict[str, object]]] = {role: [] for role in ROLE_ORDER}
    teams: dict[str, dict[str, object]] = {}
    for entry in grouped.values():
        minutes = float(entry["minutes"])
        if minutes <= 0:
            continue
        deaths = int(entry["deaths"])
        elims = int(entry["elims"])
        role = str(entry["role"])
        if role not in role_rows:
            continue
        row = {
            **entry,
            "minutes": round(minutes, 2),
            "elim_per_10": round(elims / minutes * 10, 2),
            "assist_per_10": round(int(entry["assists"]) / minutes * 10, 2),
            "death_per_10": round(deaths / minutes * 10, 2),
            "dmg_per_10": round(int(entry["damage"]) / minutes * 10, 2),
            "heal_per_10": round(int(entry["healing"]) / minutes * 10, 2),
            "mit_per_10": round(int(entry["mitigation"]) / minutes * 10, 2),
            "ed_ratio": round(elims / deaths, 2) if deaths else 0.0,
        }
        role_rows[role].append(row)
        teams[str(entry["team_key"])] = {
            "key": entry["team_key"],
            "region": entry["region"],
            "team": entry["team"],
            "color": TEAM_COLORS.get(str(entry["team"]), "#6b7280"),
        }

    for rows in role_rows.values():
        rows.sort(key=lambda item: (str(item["region"]), str(item["team"]), str(item["player"]).lower()))

    return role_rows, sorted(teams.values(), key=lambda item: (str(item["region"]), str(item["team"]))), summary


HTML_TEMPLATE = r"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OWCS 2026 Player Scatter Explorer</title>
  <style>
    :root {
      --bg: #f5f7fa;
      --panel: #ffffff;
      --panel-2: #f8fafc;
      --panel-3: #eef2f7;
      --line: #d7dee8;
      --line-strong: #aebdcc;
      --text: #142033;
      --muted: #66758a;
      --accent: #2563eb;
      --accent-soft: #dbeafe;
      --good: #15803d;
      --shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", Arial, sans-serif;
      background: linear-gradient(180deg, #f9fbfe 0%, #eef3f8 100%);
      color: var(--text);
    }
    .page {
      width: min(1500px, calc(100vw - 28px));
      margin: 0 auto;
      padding: 22px 0 36px;
    }
    .hero, .panel {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }
    .hero {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 16px;
      padding: 18px 22px;
      margin-bottom: 16px;
    }
    .hero h1 {
      margin: 0 0 6px;
      font-size: 30px;
      line-height: 1.1;
    }
    .hero p {
      margin: 0;
      color: var(--muted);
      line-height: 1.45;
    }
    .summary {
      display: grid;
      grid-template-columns: repeat(3, 104px);
      gap: 8px;
      flex: none;
    }
    .summary-card {
      padding: 9px 10px;
      border: 1px solid var(--line);
      background: var(--panel-2);
      border-radius: 8px;
      text-align: right;
    }
    .summary-card b { display: block; font-size: 19px; }
    .summary-card span { display: block; color: var(--muted); font-size: 11px; margin-top: 2px; }
    .layout {
      display: grid;
      grid-template-columns: minmax(0, 1fr) 340px;
      gap: 16px;
      align-items: start;
    }
    .panel { padding: 16px; }
    .main-stack, .stack { display: grid; gap: 16px; }
    .axis-panel { position: sticky; top: 16px; }
    .panel h2 {
      margin: 0 0 12px;
      font-size: 17px;
    }
    .subhead {
      margin: 0 0 8px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
    }
    button {
      border: 1px solid var(--line);
      background: var(--panel-2);
      color: var(--text);
      border-radius: 8px;
      padding: 10px 11px;
      cursor: pointer;
      transition: .15s ease;
      font: inherit;
    }
    button:hover {
      border-color: var(--line-strong);
      background: #ffffff;
    }
    button.active {
      background: var(--accent-soft);
      border-color: #93c5fd;
      color: #153b82;
      box-shadow: inset 0 0 0 1px rgba(37,99,235,.08);
    }
    .role-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
      margin-bottom: 15px;
    }
    .toggle-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }
    .region-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
      margin-bottom: 12px;
    }
    .chart-frame {
      background: #ffffff;
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 14px;
      overflow: hidden;
    }
    .chart-copy {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 14px;
      margin-bottom: 10px;
    }
    .chart-copy h2 {
      margin: 0 0 5px;
      font-size: 21px;
    }
    .chart-copy p {
      margin: 0;
      color: var(--muted);
      line-height: 1.45;
      max-width: 780px;
    }
    svg {
      width: 100%;
      height: 650px;
      display: block;
      border-radius: 8px;
      background: #f8fbff;
    }
    .legend {
      display: flex;
      flex-wrap: wrap;
      gap: 9px 12px;
      margin-top: 12px;
    }
    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      color: var(--muted);
      font-size: 12px;
    }
    .legend-item .swatch {
      width: 11px;
      height: 11px;
      border-radius: 999px;
      flex: none;
    }
    .team-actions {
      display: flex;
      gap: 8px;
      margin-bottom: 10px;
    }
    .team-actions button {
      flex: 1;
      font-size: 13px;
      padding: 9px 10px;
    }
    .team-list {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 8px;
    }
    .team-chip {
      display: grid;
      grid-template-columns: 13px 1fr auto;
      align-items: center;
      gap: 9px;
      text-align: left;
      min-height: 48px;
    }
    .team-dot {
      width: 13px;
      height: 13px;
      border-radius: 999px;
      box-shadow: 0 0 0 2px rgba(255,255,255,.8);
    }
    .team-meta {
      color: var(--muted);
      font-size: 11px;
      font-variant-numeric: tabular-nums;
    }
    .team-name {
      display: block;
      overflow-wrap: anywhere;
      font-weight: 600;
    }
    .range-stack {
      display: grid;
      gap: 12px;
      margin-top: 8px;
    }
    .range-card {
      border: 1px solid var(--line);
      background: var(--panel-2);
      border-radius: 8px;
      padding: 10px;
    }
    .range-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      font-size: 12px;
      font-weight: 800;
      color: var(--muted);
      text-transform: uppercase;
    }
    .range-head button {
      padding: 5px 8px;
      font-size: 12px;
      border-radius: 7px;
      text-transform: none;
    }
    .dual-range {
      position: relative;
      height: 34px;
      margin-top: 7px;
    }
    .range-track,
    .range-fill {
      position: absolute;
      top: 15px;
      height: 4px;
      border-radius: 999px;
    }
    .range-track {
      left: 0;
      right: 0;
      background: #d7dee8;
    }
    .range-fill {
      background: var(--accent);
    }
    .dual-range input[type="range"] {
      position: absolute;
      inset: 0;
      width: 100%;
      margin: 0;
      background: transparent;
      pointer-events: none;
      appearance: none;
      -webkit-appearance: none;
    }
    .dual-range input[type="range"]::-webkit-slider-runnable-track {
      height: 4px;
      background: transparent;
    }
    .dual-range input[type="range"]::-webkit-slider-thumb {
      width: 17px;
      height: 17px;
      margin-top: -6px;
      border: 3px solid #ffffff;
      border-radius: 999px;
      background: var(--accent);
      box-shadow: 0 2px 7px rgba(15,23,42,.28);
      cursor: grab;
      pointer-events: auto;
      appearance: none;
      -webkit-appearance: none;
    }
    .dual-range input[type="range"]::-moz-range-track {
      height: 4px;
      background: transparent;
    }
    .dual-range input[type="range"]::-moz-range-thumb {
      width: 13px;
      height: 13px;
      border: 3px solid #ffffff;
      border-radius: 999px;
      background: var(--accent);
      box-shadow: 0 2px 7px rgba(15,23,42,.28);
      cursor: grab;
      pointer-events: auto;
    }
    .range-values {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }
    .range-values label {
      display: grid;
      gap: 4px;
      color: var(--muted);
      font-size: 11px;
      font-weight: 700;
    }
    .range-values input {
      width: 100%;
      min-width: 0;
      border: 1px solid var(--line);
      border-radius: 7px;
      background: #ffffff;
      color: var(--text);
      padding: 7px 8px;
      font: inherit;
      font-size: 12px;
      font-variant-numeric: tabular-nums;
    }
    .empty-note {
      margin-top: 10px;
      min-height: 19px;
      color: var(--muted);
      font-size: 13px;
    }
    @media (max-width: 1120px) {
      .layout { grid-template-columns: 1fr; }
      .axis-panel { position: static; }
    }
    @media (max-width: 740px) {
      .page { width: min(100vw - 18px, 1500px); padding: 12px 0 24px; }
      .hero { display: grid; }
      .summary { grid-template-columns: repeat(3, 1fr); }
      .region-grid, .role-grid, .toggle-grid, .team-list { grid-template-columns: 1fr; }
      svg { height: 520px; }
    }
  </style>
</head>
<body>
  <div class="page">
    <section class="hero">
      <div>
        <h1 id="pageTitle">OWCS 2026 Player Scatter Explorer</h1>
        <p>KR, NA, EMEA player stats. NA/EMEA use the cleaned re-OCR dataset.</p>
      </div>
      <div id="summaryCards" class="summary"></div>
    </section>

    <div class="layout">
      <main class="main-stack">
        <section class="panel">
          <div class="chart-frame">
            <div class="chart-copy">
              <div>
                <h2 id="chartTitle"></h2>
                <p id="chartSubtitle"></p>
              </div>
            </div>
            <svg id="chart" viewBox="0 0 1200 650" aria-label="Player scatter chart"></svg>
            <div id="legend" class="legend"></div>
            <div id="emptyNote" class="empty-note"></div>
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
          <h2>Region</h2>
          <div id="regionButtons" class="region-grid"></div>
          <h2>Role</h2>
          <div id="roleButtons" class="role-grid"></div>
          <h2>Axis Selection</h2>
          <p class="subhead">X Axis</p>
          <div id="xMetricButtons" class="toggle-grid"></div>
          <p class="subhead" style="margin-top:15px;">Y Axis</p>
          <div id="yMetricButtons" class="toggle-grid"></div>
          <h2 style="margin-top:16px;">Axis Range</h2>
          <div id="axisRangeControls" class="range-stack"></div>
        </section>
      </aside>
    </div>
  </div>

  <script>
    const TEAM_COLORS = __TEAM_COLORS_JSON__;
    const REGION_LABELS = __REGION_LABELS_JSON__;
    const METRICS = __METRICS_JSON__;
    const ROLE_ORDER = __ROLE_ORDER_JSON__;
    const DEFAULT_METRIC_PAIR = __DEFAULT_METRIC_PAIR_JSON__;
    const ROLE_ROWS = __ROLE_ROWS_JSON__;
    const ALL_TEAMS = __ALL_TEAMS_JSON__;
    const SUMMARY = __SUMMARY_JSON__;

    const state = {
      roles: new Set(ROLE_ORDER),
      xMetric: DEFAULT_METRIC_PAIR.Support.x,
      yMetric: DEFAULT_METRIC_PAIR.Support.y,
      regions: new Set(Object.keys(REGION_LABELS)),
      teams: new Set(ALL_TEAMS.map((team) => team.key)),
      axisOverrides: { x: null, y: null }
    };

    const esc = (value) => String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");

    let previousChartState = null;
    let animationFrameId = null;
    let animationVersion = 0;

    function metricMeta(key) {
      return METRICS.find((metric) => metric.key === key);
    }

    function roleRows(role) {
      return ROLE_ROWS[role] || [];
    }

    function selectedRoles() {
      return ROLE_ORDER.filter((role) => state.roles.has(role));
    }

    function selectedRoleRows() {
      return selectedRoles().flatMap((role) => roleRows(role));
    }

    function roleLabel() {
      const roles = selectedRoles();
      if (roles.length === ROLE_ORDER.length) return "All Roles";
      if (!roles.length) return "No Role";
      return roles.join(" + ");
    }

    function filteredRows() {
      return selectedRoleRows().filter((row) => state.regions.has(row.region) && state.teams.has(row.team_key));
    }

    function formatTick(value) {
      if (Math.abs(value) >= 1000) return Math.round(value).toLocaleString("en-US");
      return Number(value.toFixed(1)).toLocaleString("en-US");
    }

    function snapStep(span) {
      if (!Number.isFinite(span) || span <= 0) return 1;
      const power = Math.pow(10, Math.floor(Math.log10(span / 5)));
      const normalized = span / 5 / power;
      const multiplier = normalized <= 1 ? 1 : normalized <= 2 ? 2 : normalized <= 5 ? 5 : 10;
      return multiplier * power;
    }

    function buildAxis(values) {
      const safeValues = values.filter((value) => Number.isFinite(value));
      if (!safeValues.length) safeValues.push(0);
      let min = Math.min(...safeValues);
      let max = Math.max(...safeValues);
      if (min === max) {
        const pad = min === 0 ? 1 : Math.abs(min) * 0.1;
        min -= pad;
        max += pad;
      }
      const padding = (max - min) * 0.08;
      min -= padding;
      max += padding;
      const step = snapStep(max - min);
      min = Math.floor(min / step) * step;
      max = Math.ceil(max / step) * step;
      const ticks = [];
      for (let value = min; value <= max + step * 0.5; value += step) {
        ticks.push(Number(value.toFixed(6)));
      }
      return { min, max, ticks };
    }

    function axisStep(axis) {
      const span = Math.abs(axis.max - axis.min);
      if (!Number.isFinite(span) || span <= 0) return 0.01;
      return Math.max(span / 200, 0.01);
    }

    function clamp(value, min, max) {
      return Math.min(max, Math.max(min, value));
    }

    function axisWithOverride(autoAxis, override) {
      if (!override) return autoAxis;
      const step = axisStep(autoAxis);
      let min = clamp(Number(override.min), autoAxis.min, autoAxis.max - step);
      let max = clamp(Number(override.max), autoAxis.min + step, autoAxis.max);
      if (min >= max) {
        min = Math.max(autoAxis.min, max - step);
        max = Math.min(autoAxis.max, min + step);
      }
      const ticks = autoAxis.ticks.filter((tick) => tick >= min && tick <= max);
      if (!ticks.includes(min)) ticks.unshift(Number(min.toFixed(6)));
      if (!ticks.includes(max)) ticks.push(Number(max.toFixed(6)));
      return { min, max, ticks };
    }

    function setAxisOverride(axisName, minValue, maxValue, autoAxis) {
      const step = axisStep(autoAxis);
      let min = clamp(Number(minValue), autoAxis.min, autoAxis.max - step);
      let max = clamp(Number(maxValue), autoAxis.min + step, autoAxis.max);
      if (min >= max) {
        if (Number(minValue) > Number(maxValue)) min = Math.max(autoAxis.min, max - step);
        else max = Math.min(autoAxis.max, min + step);
      }
      state.axisOverrides[axisName] = {
        min: Number(min.toFixed(6)),
        max: Number(max.toFixed(6))
      };
    }

    function renderRangeControl(axisName, autoAxis, activeAxis) {
      const metric = metricMeta(axisName === "x" ? state.xMetric : state.yMetric);
      const override = state.axisOverrides[axisName];
      const currentMin = override ? activeAxis.min : autoAxis.min;
      const currentMax = override ? activeAxis.max : autoAxis.max;
      const span = autoAxis.max - autoAxis.min || 1;
      const leftPct = clamp(((currentMin - autoAxis.min) / span) * 100, 0, 100);
      const rightPct = clamp(((currentMax - autoAxis.min) / span) * 100, 0, 100);
      const step = axisStep(autoAxis);
      return `
        <div class="range-card" data-axis-card="${axisName}" data-auto-min="${autoAxis.min}" data-auto-max="${autoAxis.max}">
          <div class="range-head">
            <span>${axisName.toUpperCase()} · ${metric.label}</span>
            <button type="button" data-reset-axis="${axisName}">Auto</button>
          </div>
          <div class="dual-range">
            <span class="range-track"></span>
            <span class="range-fill" style="left:${leftPct}%;width:${Math.max(0, rightPct - leftPct)}%;"></span>
            <input type="range" min="${autoAxis.min}" max="${autoAxis.max}" step="${step}" value="${currentMin}" data-axis-range="${axisName}" data-bound="min" aria-label="${axisName.toUpperCase()} minimum">
            <input type="range" min="${autoAxis.min}" max="${autoAxis.max}" step="${step}" value="${currentMax}" data-axis-range="${axisName}" data-bound="max" aria-label="${axisName.toUpperCase()} maximum">
          </div>
          <div class="range-values">
            <label>Min
              <input type="number" min="${autoAxis.min}" max="${autoAxis.max}" step="${step}" value="${Number(currentMin.toFixed(2))}" data-axis-number="${axisName}" data-bound="min">
            </label>
            <label>Max
              <input type="number" min="${autoAxis.min}" max="${autoAxis.max}" step="${step}" value="${Number(currentMax.toFixed(2))}" data-axis-number="${axisName}" data-bound="max">
            </label>
          </div>
        </div>
      `;
    }

    function renderRangeControls(autoAxes, activeAxes) {
      const container = document.getElementById("axisRangeControls");
      container.innerHTML = [
        renderRangeControl("x", autoAxes.x, activeAxes.x),
        renderRangeControl("y", autoAxes.y, activeAxes.y)
      ].join("");
    }

    function scale(value, dataMin, dataMax, pixelMin, pixelMax) {
      if (dataMax === dataMin) return (pixelMin + pixelMax) / 2;
      const ratio = (value - dataMin) / (dataMax - dataMin);
      return pixelMin + ratio * (pixelMax - pixelMin);
    }

    function teamColor(rowOrTeam) {
      const team = rowOrTeam.team || rowOrTeam;
      return TEAM_COLORS[team] || "#6b7280";
    }

    function renderSummary() {
      const cards = document.getElementById("summaryCards");
      cards.innerHTML = Object.keys(REGION_LABELS).map((region) => `
        <div class="summary-card">
          <b>${SUMMARY.players[region] || 0}</b>
          <span>${region} players</span>
        </div>
      `).join("");
    }

    function renderRegionButtons() {
      const container = document.getElementById("regionButtons");
      container.innerHTML = Object.keys(REGION_LABELS).map((region) => `
        <button type="button" class="${state.regions.has(region) ? "active" : ""}" data-region="${region}">
          ${REGION_LABELS[region]}
        </button>
      `).join("");
    }

    function renderRoleButtons() {
      const container = document.getElementById("roleButtons");
      container.innerHTML = ROLE_ORDER.map((role) => `
        <button type="button" class="${state.roles.has(role) ? "active" : ""}" data-role="${role}">${role}</button>
      `).join("");
    }

    function renderMetricButtons(containerId, activeKey, otherKey) {
      const container = document.getElementById(containerId);
      container.innerHTML = METRICS.map((metric) => `
        <button type="button" class="${metric.key === activeKey ? "active" : ""}" data-key="${metric.key}" title="${metric.title}${metric.key === otherKey ? " (click to swap axes)" : ""}">
          ${metric.label}
        </button>
      `).join("");
    }

    function renderTeamButtons() {
      const rows = selectedRoleRows();
      const container = document.getElementById("teamButtons");
      container.innerHTML = ALL_TEAMS.map((team) => {
        const count = rows.filter((row) => row.team_key === team.key).length;
        const visibleByRegion = state.regions.has(team.region);
        const active = state.teams.has(team.key);
        const color = team.color || teamColor(team.team);
        return `
          <button type="button" class="team-chip ${active ? "active" : ""}" data-team-key="${team.key}" ${visibleByRegion ? "" : "style=\"opacity:.45\""}>
            <span class="team-dot" style="background:${color};"></span>
            <span>
              <span class="team-name">${team.team}</span>
              <span class="team-meta">${team.region}</span>
            </span>
            <span class="team-meta">${count}</span>
          </button>
        `;
      }).join("");
    }

    function renderLegend(rows) {
      const legend = document.getElementById("legend");
      const present = ALL_TEAMS.filter((team) => rows.some((row) => row.team_key === team.key));
      legend.innerHTML = present.map((team) => `
        <span class="legend-item">
          <span class="swatch" style="background:${team.color || teamColor(team.team)};"></span>
          <span>${team.region} · ${team.team}</span>
        </span>
      `).join("");
    }

    function drawChart(rows) {
      const width = 1200;
      const height = 650;
      const margin = { top: 28, right: 74, bottom: 84, left: 94 };
      const plotWidth = width - margin.left - margin.right;
      const plotHeight = height - margin.top - margin.bottom;
      const referenceRows = rows.length ? rows : selectedRoleRows().filter((row) => state.regions.has(row.region));
      const xMeta = metricMeta(state.xMetric);
      const yMeta = metricMeta(state.yMetric);
      const autoAxes = {
        x: buildAxis(referenceRows.map((row) => Number(row[state.xMetric]))),
        y: buildAxis(referenceRows.map((row) => Number(row[state.yMetric])))
      };
      const activeAxes = {
        x: axisWithOverride(autoAxes.x, state.axisOverrides.x),
        y: axisWithOverride(autoAxes.y, state.axisOverrides.y)
      };
      renderRangeControls(autoAxes, activeAxes);
      const nextChartState = {
        axis: activeAxes,
        pointMap: new Map(),
        empty: rows.length === 0
      };

      rows.forEach((row) => {
        nextChartState.pointMap.set(`${row.region}::${row.team}::${row.player}::${row.role}`, {
          row,
          x: scale(Number(row[state.xMetric]), nextChartState.axis.x.min, nextChartState.axis.x.max, margin.left, margin.left + plotWidth),
          y: scale(Number(row[state.yMetric]), nextChartState.axis.y.min, nextChartState.axis.y.max, margin.top + plotHeight, margin.top)
        });
      });

      if (!previousChartState) {
        previousChartState = { axis: nextChartState.axis, pointMap: new Map(), empty: true };
      }
      animationVersion += 1;
      const currentAnimationVersion = animationVersion;
      if (animationFrameId) cancelAnimationFrame(animationFrameId);

      const svg = document.getElementById("chart");
      const startChartState = previousChartState;
      const allKeys = new Set([...startChartState.pointMap.keys(), ...nextChartState.pointMap.keys()]);
      const startedAt = performance.now();
      const duration = 260;

      function drawFrame(frameAxis, framePoints, empty) {
        const grid = [];
        frameAxis.x.ticks.forEach((tick) => {
          const x = scale(tick, frameAxis.x.min, frameAxis.x.max, margin.left, margin.left + plotWidth);
          grid.push(`<line x1="${x}" y1="${margin.top}" x2="${x}" y2="${margin.top + plotHeight}" stroke="#dbe3ec" />`);
          grid.push(`<text x="${x}" y="${height - 28}" text-anchor="middle" font-family="Arial" font-size="13" font-weight="700" fill="#526176">${formatTick(tick)}</text>`);
        });
        frameAxis.y.ticks.forEach((tick) => {
          const y = scale(tick, frameAxis.y.min, frameAxis.y.max, margin.top + plotHeight, margin.top);
          grid.push(`<line x1="${margin.left}" y1="${y}" x2="${margin.left + plotWidth}" y2="${y}" stroke="#dbe3ec" />`);
          grid.push(`<text x="${margin.left - 15}" y="${y + 5}" text-anchor="end" font-family="Arial" font-size="13" font-weight="700" fill="#526176">${formatTick(tick)}</text>`);
        });
        const points = framePoints.filter((point) => point.opacity > 0.001).map((point) => {
          const color = teamColor(point.row);
          const xValue = Number(point.row[state.xMetric]).toFixed(2);
          const yValue = Number(point.row[state.yMetric]).toFixed(2);
          const tooltip = `${point.row.region} | ${point.row.role} | ${point.row.team} | ${point.row.player} | ${xMeta.label} ${xValue} | ${yMeta.label} ${yValue}`;
          return `
            <g opacity="${point.opacity.toFixed(3)}">
              <circle cx="${point.x.toFixed(2)}" cy="${point.y.toFixed(2)}" r="8" fill="${color}" fill-opacity="0.9" stroke="#ffffff" stroke-width="2">
                <title>${esc(tooltip)}</title>
              </circle>
              <text x="${(point.x + 11).toFixed(2)}" y="${(point.y - 10).toFixed(2)}" font-family="Arial" font-size="12" fill="#1f2937">${esc(point.row.player)}</text>
            </g>
          `;
        }).join("");
        const emptyLabel = empty
          ? `<text x="${margin.left + plotWidth / 2}" y="${margin.top + plotHeight / 2}" text-anchor="middle" font-family="Arial" font-size="21" font-weight="700" fill="#94a3b8">No players selected</text>`
          : "";
        svg.innerHTML = `
          <rect width="${width}" height="${height}" fill="#f8fbff"></rect>
          <defs>
            <clipPath id="plotClip">
              <rect x="${margin.left}" y="${margin.top}" width="${plotWidth}" height="${plotHeight}"></rect>
            </clipPath>
          </defs>
          <rect x="${margin.left}" y="${margin.top}" width="${plotWidth}" height="${plotHeight}" fill="#ffffff" stroke="#d6dce6"></rect>
          ${grid.join("")}
          <text x="${margin.left + plotWidth / 2}" y="${height - 8}" text-anchor="middle" font-family="Arial" font-size="18" font-weight="700" fill="#1f2937">${xMeta.title}</text>
          <text x="29" y="${margin.top + plotHeight / 2}" text-anchor="middle" transform="rotate(-90 29 ${margin.top + plotHeight / 2})" font-family="Arial" font-size="18" font-weight="700" fill="#1f2937">${yMeta.title}</text>
          <g clip-path="url(#plotClip)">${points}</g>
          ${emptyLabel}
        `;
      }

      function step(now) {
        if (currentAnimationVersion !== animationVersion) return;
        const t = Math.min(1, (now - startedAt) / duration);
        const eased = 1 - Math.pow(1 - t, 3);
        const frameAxis = {
          x: {
            min: startChartState.axis.x.min + ((nextChartState.axis.x.min - startChartState.axis.x.min) * eased),
            max: startChartState.axis.x.max + ((nextChartState.axis.x.max - startChartState.axis.x.max) * eased),
            ticks: t < 0.5 ? startChartState.axis.x.ticks : nextChartState.axis.x.ticks
          },
          y: {
            min: startChartState.axis.y.min + ((nextChartState.axis.y.min - startChartState.axis.y.min) * eased),
            max: startChartState.axis.y.max + ((nextChartState.axis.y.max - startChartState.axis.y.max) * eased),
            ticks: t < 0.5 ? startChartState.axis.y.ticks : nextChartState.axis.y.ticks
          }
        };
        const framePoints = [];
        allKeys.forEach((key) => {
          const fromPoint = startChartState.pointMap.get(key);
          const toPoint = nextChartState.pointMap.get(key);
          if (!fromPoint && !toPoint) return;
          const source = fromPoint || toPoint;
          const startX = fromPoint ? fromPoint.x : toPoint.x;
          const startY = fromPoint ? fromPoint.y : toPoint.y;
          const endX = toPoint ? toPoint.x : fromPoint.x;
          const endY = toPoint ? toPoint.y : fromPoint.y;
          framePoints.push({
            row: source.row,
            x: startX + ((endX - startX) * eased),
            y: startY + ((endY - startY) * eased),
            opacity: (fromPoint ? 1 : 0) + (((toPoint ? 1 : 0) - (fromPoint ? 1 : 0)) * eased)
          });
        });
        drawFrame(frameAxis, framePoints, nextChartState.empty);
        if (t < 1) {
          animationFrameId = requestAnimationFrame(step);
        } else {
          previousChartState = nextChartState;
          animationFrameId = null;
        }
      }

      document.getElementById("chartTitle").textContent = `${roleLabel()} ${xMeta.label} vs ${yMeta.label}`;
      document.getElementById("chartSubtitle").textContent = rows.length
        ? `${rows.length} players · ${selectedRoles().length} roles · ${state.regions.size} regions · ${state.teams.size} selected teams`
        : "The chart frame stays visible while filters are empty.";
      document.getElementById("emptyNote").textContent = rows.length ? "" : "No selected role/region/team combination has players.";
      animationFrameId = requestAnimationFrame(step);
    }

    function render() {
      renderSummary();
      renderRegionButtons();
      renderRoleButtons();
      renderMetricButtons("xMetricButtons", state.xMetric, state.yMetric);
      renderMetricButtons("yMetricButtons", state.yMetric, state.xMetric);
      renderTeamButtons();
      const rows = filteredRows().sort((a, b) =>
        a.region !== b.region ? a.region.localeCompare(b.region)
          : a.team !== b.team ? a.team.localeCompare(b.team)
          : a.player.localeCompare(b.player)
      );
      drawChart(rows);
      renderLegend(rows);
    }

    document.getElementById("regionButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-region]");
      if (!button) return;
      const region = button.dataset.region;
      if (state.regions.has(region)) state.regions.delete(region);
      else state.regions.add(region);
      render();
    });

    document.getElementById("roleButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-role]");
      if (!button) return;
      const role = button.dataset.role;
      if (state.roles.has(role)) state.roles.delete(role);
      else state.roles.add(role);
      render();
    });

    document.getElementById("xMetricButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-key]");
      if (!button) return;
      const key = button.dataset.key;
      if (key === state.xMetric) return;
      if (key === state.yMetric) state.yMetric = state.xMetric;
      state.xMetric = key;
      state.axisOverrides.x = null;
      state.axisOverrides.y = null;
      render();
    });

    document.getElementById("yMetricButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-key]");
      if (!button) return;
      const key = button.dataset.key;
      if (key === state.yMetric) return;
      if (key === state.xMetric) state.xMetric = state.yMetric;
      state.yMetric = key;
      state.axisOverrides.x = null;
      state.axisOverrides.y = null;
      render();
    });

    document.getElementById("axisRangeControls").addEventListener("input", (event) => {
      const input = event.target.closest("input[data-axis-range], input[data-axis-number]");
      if (!input) return;
      const axisName = input.dataset.axisRange || input.dataset.axisNumber;
      const card = input.closest("[data-axis-card]");
      if (!card) return;
      const autoAxis = {
        min: Number(card.dataset.autoMin),
        max: Number(card.dataset.autoMax)
      };
      const minInput = card.querySelector(`[data-bound="min"][data-axis-range="${axisName}"], [data-bound="min"][data-axis-number="${axisName}"]`);
      const maxInput = card.querySelector(`[data-bound="max"][data-axis-range="${axisName}"], [data-bound="max"][data-axis-number="${axisName}"]`);
      const current = state.axisOverrides[axisName] || { min: autoAxis.min, max: autoAxis.max };
      const nextMin = input.dataset.bound === "min" ? Number(input.value) : Number(minInput?.value ?? current.min);
      const nextMax = input.dataset.bound === "max" ? Number(input.value) : Number(maxInput?.value ?? current.max);
      setAxisOverride(axisName, nextMin, nextMax, autoAxis);
      render();
    });

    document.getElementById("axisRangeControls").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-reset-axis]");
      if (!button) return;
      state.axisOverrides[button.dataset.resetAxis] = null;
      render();
    });

    document.getElementById("teamButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-team-key]");
      if (!button) return;
      const key = button.dataset.teamKey;
      if (state.teams.has(key)) state.teams.delete(key);
      else state.teams.add(key);
      render();
    });

    document.getElementById("showAllTeams").addEventListener("click", () => {
      state.teams = new Set(ALL_TEAMS.map((team) => team.key));
      state.regions = new Set(Object.keys(REGION_LABELS));
      render();
    });

    document.getElementById("clearTeams").addEventListener("click", () => {
      state.teams = new Set();
      render();
    });

    render();
  </script>
</body>
</html>
"""


def build_html() -> str:
    role_rows, all_teams, summary = aggregate_role_rows()
    replacements = {
        "__TEAM_COLORS_JSON__": json.dumps(TEAM_COLORS, ensure_ascii=False, separators=(",", ":")),
        "__REGION_LABELS_JSON__": json.dumps(REGION_LABELS, ensure_ascii=False, separators=(",", ":")),
        "__METRICS_JSON__": json.dumps(METRICS, ensure_ascii=False, separators=(",", ":")),
        "__ROLE_ORDER_JSON__": json.dumps(ROLE_ORDER, ensure_ascii=False, separators=(",", ":")),
        "__DEFAULT_METRIC_PAIR_JSON__": json.dumps(DEFAULT_METRIC_PAIR, ensure_ascii=False, separators=(",", ":")),
        "__ROLE_ROWS_JSON__": json.dumps(role_rows, ensure_ascii=False, separators=(",", ":")),
        "__ALL_TEAMS_JSON__": json.dumps(all_teams, ensure_ascii=False, separators=(",", ":")),
        "__SUMMARY_JSON__": json.dumps(summary, ensure_ascii=False, separators=(",", ":")),
    }
    html = HTML_TEMPLATE
    for marker, value in replacements.items():
        html = html.replace(marker, value)
    return html


def main() -> None:
    OUTPUT_PATH.write_text(build_html(), encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH.name}")


if __name__ == "__main__":
    main()
