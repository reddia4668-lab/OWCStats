# EMEA/NA Match Review CSV

Generated from `EMEA_NA_PLAYER_STATS_CLEANED.csv` with:

```powershell
python build_emea_na_match_review_csvs.py
```

## Files

- `index.csv`: match-level index with region, teams, game count, cleaned row count, and per-match CSV paths.
- `all_games_long.csv`: all EMEA/NA player-game rows in one chart-friendly table.
- `<region>/*_games_long.csv`: one row per player per game for a single match.
- `<region>/*_players_wide.csv`: one row per player, with total stats/rates and per-game stat columns.
- `<region>/*_team_game_totals.csv`: one row per team per game, useful for quick team comparison charts.

## Rate Columns

`E/10`, `A/10`, `D/10`, `DMG/10`, `H/10`, and `MIT/10` are calculated from elapsed map time. `PlayerMinutes` in team totals is the accumulated player time for the five-player team row.
