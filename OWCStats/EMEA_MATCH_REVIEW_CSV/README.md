# EMEA Match Review CSV

Generated from `EMEA_NA_PLAYER_STATS_CLEANED.csv` with:

```powershell
python build_emea_na_match_review_csvs.py
```

## Review Format

- `EMEA_review_all_matches.csv` contains all EMEA player stat rows.
- Each `*_review.csv` file contains one EMEA match.
- Match/game context columns are shown only once per game, on the first player row for that game.
- Repeated rows for the same game leave `Region` through `Minutes` blank to make visual review easier.
- `/10` rate columns are intentionally excluded; only raw stat values are included.
