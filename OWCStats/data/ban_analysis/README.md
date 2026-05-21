# OWCS 2026 Stage 1 Ban Analysis CSVs

## Scope

This folder stores ban data parsed from saved result Markdown files for:

- Korea
- Asia
- NA
- EMEA
- China

## Source Files

- Korea: `OWCS_KOREA_2026_*_RESULTS.md`
- Asia: `OWCS_ASIA_2026_STAGE1_RESULTS.md`
- NA: `OWCS_NA_2026_*_RESULTS.md`
- EMEA: `OWCS_EMEA_2026_*_RESULTS.md`
- China: `OWCS_CHINA_2026_STAGE1_RESULTS.md`

## Output Files

Each regional folder contains:

- `ban_events.csv`: one row per actual ban event
- `team_hero_ban_summary.csv`: team + map mode + hero aggregation
- `team_map_mode_ban_summary.csv`: team + map mode total aggregation

The root folder also contains all-region combined versions:

- `all_regions_ban_events.csv`
- `all_regions_team_hero_ban_summary.csv`
- `all_regions_team_map_mode_ban_summary.csv`

## Definitions

- `ban_team`: team that used the ban.
- `banned_hero`: hero named in the result file ban row.
- `received_team`: the opposing team in that game; used to count bans received.
- `bans_made`: number of bans used by the team.
- `bans_received`: number of bans used by the opponent against that team.
- `initial_bans_made`: first ban used by the team in that game.
- `follow_up_bans_made`: second ban used by the team in that game.
- `initial_bans_received`: opponent initial bans counted against the team.
- `follow_up_bans_received`: opponent follow-up bans counted against the team.

## Map Mode Rule

Map mode is joined from `ALL_MAPS.md` by English map name.

Current generated output has no `Unknown` map modes.

## Regeneration

Run:

```powershell
python .\build_ban_analysis_csvs.py
```
