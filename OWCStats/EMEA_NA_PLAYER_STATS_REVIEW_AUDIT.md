# EMEA/NA Player Stats Review Audit

- Generated: `2026-04-30 08:51:01`
- Regions: `EMEA`, `NA`
- Review files scanned: `42`
- Expected games from result files: `160`
- Games present in stats reviews: `150`
- Player rows scanned: `1500`
- Critical findings: `83`
- Warning findings: `51`
- Info findings: `204`

## Verdict

The EMEA/NA player-stat tables should be treated as unreliable until they are re-extracted or manually corrected.
The dominant failure mode is row-wise OCR column shift: the first count column is sometimes missed, causing damage/healing values to land under deaths or other count columns.

## Region Summary

| Region | Critical | Warning | Info |
| --- | ---: | ---: | ---: |
| EMEA | 38 | 26 | 66 |
| NA | 45 | 25 | 138 |

## Most Common Finding Codes

| Code | Count |
| --- | ---: |
| `all_zero_row` | 204 |
| `elapsed_invalid` | 31 |
| `elapsed_unread` | 26 |
| `count_outlier` | 23 |
| `shifted_row_likely` | 18 |
| `elapsed_low` | 17 |
| `missing_expected_game` | 10 |
| `elapsed_high` | 4 |
| `role_volume_high` | 3 |
| `volume_outlier` | 1 |
| `shifted_or_truncated_row_possible` | 1 |

## Files With Most Critical Findings

| File | Critical Findings |
| --- | ---: |
| `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md` | 9 |
| `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md` | 7 |
| `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md` | 6 |
| `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md` | 6 |
| `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md` | 6 |
| `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md` | 4 |
| `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md` | 4 |
| `NA/OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md` | 4 |
| `EMEA/OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md` | 3 |
| `NA/OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md` | 3 |
| `NA/OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md` | 3 |
| `EMEA/OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md` | 2 |
| `EMEA/OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md` | 2 |
| `EMEA/OWCS_EMEA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md` | 2 |
| `EMEA/OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md` | 2 |
| `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md` | 2 |
| `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md` | 2 |
| `NA/OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md` | 2 |
| `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md` | 1 |
| `EMEA/OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md` | 1 |

## Critical Findings

- `count_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:86` | Twisted Minds / FunnyAstro: D=2,338 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:86` | Twisted Minds / FunnyAstro: D=2,338 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:97` | Virtus.pro / FiXa: D=1,539 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:97` | Virtus.pro / FiXa: D=1,539 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:100` | Virtus.pro / Seicoe: D=2,752 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:100` | Virtus.pro / Seicoe: D=2,752 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:98` | Virtus.pro / kevster: D=4,673 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 4:98` | Virtus.pro / kevster: D=4,673 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `missing_expected_game` `EMEA/OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 5`: Expected Runasapi from result files, but the stats review has no Game 5.
- `missing_expected_game` `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md Game 4`: Expected Havana from result files, but the stats review has no Game 4.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md Game 2`: Elapsed time `1:76` is not valid mm:ss.
- `count_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md Game 2:71` | Virtus.pro / Landon: A=270 is above critical threshold.
- `count_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md Game 3:98` | Virtus.pro / Landon: A=99 is above critical threshold.
- `volume_outlier` `EMEA/OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md Game 3:98` | Virtus.pro / Landon: H=162,792 is above critical threshold.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md Game 2`: Elapsed time `77:77` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md Game 4`: Elapsed time `9:97` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 1`: Elapsed time `7:95` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md Game 1`: Elapsed time `7:75` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md Game 3`: Elapsed time `9:77` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md Game 2`: Elapsed time `5:97` is not valid mm:ss.
- `missing_expected_game` `EMEA/OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md Game 1`: Expected Oasis from result files, but the stats review has no Game 1.
- `count_outlier` `EMEA/OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md Game 2:33` | Al Qadsiah / Galaa: D=5,240 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md Game 2:33` | Al Qadsiah / Galaa: D=5,240 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md Game 2`: Elapsed time `13:79` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md Game 5`: Elapsed time `19:75` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md Game 3`: Elapsed time `9:79` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md Game 2`: Elapsed time `5:79` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md Game 3`: Elapsed time `16:76` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 2`: Elapsed time `17:75` is not valid mm:ss.
- `missing_expected_game` `EMEA/OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 3`: Expected Esperanca from result files, but the stats review has no Game 3.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md Game 2`: Elapsed time `7:95` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md Game 3`: Elapsed time `1:99` is not valid mm:ss.
- `elapsed_invalid` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 3`: Elapsed time `9:99` is not valid mm:ss.
- `count_outlier` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 4:126` | Anyone's Legend / WMaimone: D=8,593 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 4:126` | Anyone's Legend / WMaimone: D=8,593 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 4:123` | Anyone's Legend / crispy: E=326 is above critical threshold.
- `count_outlier` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 4:123` | Anyone's Legend / crispy: D=2,817 is above critical threshold.
- `shifted_row_likely` `EMEA/OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 4:123` | Anyone's Legend / crispy: D=2,817 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 2:62` | Dallas Fuel / Lukemino: D=2,742 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 2:62` | Dallas Fuel / Lukemino: D=2,742 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 2:73` | Spacestation Gaming / UltraViolet: D=3,058 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 2:73` | Spacestation Gaming / UltraViolet: D=3,058 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 3:99` | Spacestation Gaming / Sugarfree: E=99 is above critical threshold.
- `missing_expected_game` `NA/OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md Game 5`: Expected Esperanca from result files, but the stats review has no Game 5.
- `missing_expected_game` `NA/OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md Game 3`: Expected Aatlis from result files, but the stats review has no Game 3.
- `missing_expected_game` `NA/OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md Game 2`: Expected Havana from result files, but the stats review has no Game 2.
- `missing_expected_game` `NA/OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md Game 5`: Expected Esperanca from result files, but the stats review has no Game 5.
- `elapsed_invalid` `NA/OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md Game 2`: Elapsed time `9:99` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md Game 1`: Elapsed time `17:77` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md Game 3`: Elapsed time `15:74` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md Game 5`: Elapsed time `9:77` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 1`: Elapsed time `4:77` is not valid mm:ss.
- `count_outlier` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 4:112` | Dallas Fuel / Cjay: D=4,940 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 4:112` | Dallas Fuel / Cjay: D=4,940 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 4:115` | Dallas Fuel / Lukemino: D=6,880 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 4:115` | Dallas Fuel / Lukemino: D=6,880 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 4:122` | Disguised / Lep: D=2,741 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md Game 4:122` | Disguised / Lep: D=2,741 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md Game 2`: Elapsed time `2:67` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md Game 5`: Elapsed time `1:79` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md Game 1`: Elapsed time `1:74` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md Game 3`: Elapsed time `19:99` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md Game 2`: Elapsed time `9:76` is not valid mm:ss.
- `missing_expected_game` `NA/OWCS_NA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md Game 1`: Expected Lijiang Tower from result files, but the stats review has no Game 1.
- `count_outlier` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md Game 3:88` | Dallas Fuel / Lukemino: D=9,871 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md Game 3:88` | Dallas Fuel / Lukemino: D=9,871 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md Game 5:153` | LuneX Gaming / Zeb: D=6,783 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md Game 5:153` | LuneX Gaming / Zeb: D=6,783 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `missing_expected_game` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 1`: Expected Lijiang Tower from result files, but the stats review has no Game 1.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 2`: Elapsed time `3:99` is not valid mm:ss.
- `count_outlier` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 2:34` | Extinction / Ryan: D=2,249 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 2:34` | Extinction / Ryan: D=2,249 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 2:46` | Spacestation Gaming / UltraViolet: D=585 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md Game 2:46` | Spacestation Gaming / UltraViolet: D=585 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md Game 3:99` | Dallas Fuel / SeonJun: D=2,967 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md Game 3:99` | Dallas Fuel / SeonJun: D=2,967 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `count_outlier` `NA/OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md Game 3:85` | Spacestation Gaming / Admiral: D=5,534 is above critical threshold.
- `shifted_row_likely` `NA/OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md Game 3:85` | Spacestation Gaming / Admiral: D=5,534 strongly suggests the OCR dropped an early count column and shifted DMG/H/MIT left.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md Game 4`: Elapsed time `19:77` is not valid mm:ss.
- `count_outlier` `NA/OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md Game 1:44` | LuneX Gaming / zzz: A=94 is above critical threshold.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md Game 3`: Elapsed time `12:75` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md Game 4`: Elapsed time `75:75` is not valid mm:ss.
- `elapsed_invalid` `NA/OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md Game 2`: Elapsed time `7:79` is not valid mm:ss.

## Recommended Next Step

1. Do not use current EMEA/NA player stat rows for player rankings or rate dashboards.
2. Re-extract numeric tables from screenshots with fixed per-column crops, not one wide row OCR crop.
3. Keep elapsed time and map labels as separate OCR/manual fields, because invalid values like `7:95` are common.
4. For rows flagged as `shifted_row_likely`, re-read the source PNG manually or mark the row as unknown instead of shifting values automatically.
