# Player Stats QA Report

- Generated: `2026-05-11 15:59:09`
- Scanned review files: `93`
- Critical findings: `117`
- Warning findings: `51`
- Info findings: `204`

## Rules

- Critical: invalid elapsed time, missing source image, impossible OCR-scale stat values.
- Warning: unread/very short/very long elapsed time, unusually high stat values.
- Info: all-zero rows that may be real DNP rows or OCR misses.

## Critical Findings

- `source_not_found`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/EMEA/스크린샷 2026-04-29 005457.png`
  - Note: Source screenshot does not exist: `Player Stats\EMEA\스크린샷 2026-04-29 005457.png`.

- `count_outlier` `FiXa` `D=1,539`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: D value `1539` is above the critical OCR outlier threshold.

- `count_outlier` `FunnyAstro` `D=2,338`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: D value `2338` is above the critical OCR outlier threshold.

- `count_outlier` `Seicoe` `D=2,752`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: D value `2752` is above the critical OCR outlier threshold.

- `count_outlier` `kevster` `D=4,673`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: D value `4673` is above the critical OCR outlier threshold.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Havana` | Elapsed: `1:76`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 2.png`
  - Note: Elapsed time `1:76` is not a valid mm:ss value.

- `count_outlier` `Landon` `A=270`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Havana` | Elapsed: `1:76`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 2.png`
  - Note: A value `270` is above the critical OCR outlier threshold.

- `count_outlier` `Landon` `A=99`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Aatlis` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 3.png`
  - Note: A value `99` is above the critical OCR outlier threshold.

- `volume_outlier` `Landon` `H=162,792`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Aatlis` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 3.png`
  - Note: H value `162,792` is above the critical OCR outlier threshold.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `77:77`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Final Game 2.png`
  - Note: Elapsed time `77:77` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\EMEA\Playoff Lower Bracket Semifinal Game 2 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `-` | Map: `Havana` | Elapsed: `9:97`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Semifinal Match 2 Game 4.png`
  - Note: Elapsed time `9:97` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `7:95`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 1 Game 1.png`
  - Note: Elapsed time `7:95` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `-` | Map: `Busan` | Elapsed: `7:75`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 2 Game 1.png`
  - Note: Elapsed time `7:75` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Esperanca` | Elapsed: `9:77`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 2 Game 3.png`
  - Note: Elapsed time `9:77` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: Elapsed time `5:97` is not a valid mm:ss value.

- `count_outlier` `Galaa` `D=5,240`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: D value `5240` is above the critical OCR outlier threshold.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Havana` | Elapsed: `13:79`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 1 Game 2.png`
  - Note: Elapsed time `13:79` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `EMEA` | Team: `-` | Map: `Midtown` | Elapsed: `19:75`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 1 Game 5.png`
  - Note: Elapsed time `19:75` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Aatlis` | Elapsed: `9:79`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 2 Game 3.png`
  - Note: Elapsed time `9:79` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Aatlis` | Elapsed: `5:79`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 1 Game 2.png`
  - Note: Elapsed time `5:79` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Midtown` | Elapsed: `16:76`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 1 Game 3.png`
  - Note: Elapsed time `16:76` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Numbani` | Elapsed: `17:75`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 2 Game 2.png`
  - Note: Elapsed time `17:75` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `7:95`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 1 Game 2.png`
  - Note: Elapsed time `7:95` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Watchpoint: Gibraltar` | Elapsed: `1:99`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 1 Game 3.png`
  - Note: Elapsed time `1:99` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Suravasa` | Elapsed: `9:99`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 3.png`
  - Note: Elapsed time `9:99` is not a valid mm:ss value.

- `count_outlier` `WMaimone` `D=8,593`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: D value `8593` is above the critical OCR outlier threshold.

- `count_outlier` `crispy` `D=2,817`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: D value `2817` is above the critical OCR outlier threshold.

- `count_outlier` `crispy` `E=326`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: E value `326` is above the critical OCR outlier threshold.

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `Korea` | Team: `Team Falcons` | Map: `Busan` | Elapsed: `7:41`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `Korea` | Team: `T1` | Map: `Busan` | Elapsed: `7:41`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `Korea` | Team: `Team Falcons` | Map: `Esperanca` | Elapsed: `11:56`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `Korea` | Team: `T1` | Map: `Esperanca` | Elapsed: `11:56`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `Korea` | Team: `Team Falcons` | Map: `Havana` | Elapsed: `12:14`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `Korea` | Team: `T1` | Map: `Havana` | Elapsed: `12:14`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `Korea` | Team: `Team Falcons` | Map: `Blizzard World` | Elapsed: `17:29`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `bad_number` `---`
  - File: `OWCS_KOREA_2026_WEEK2_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `Korea` | Team: `T1` | Map: `Blizzard World` | Elapsed: `17:29`
  - Image: `(missing source line)`
  - Note: Could not parse numeric stat values: invalid literal for int() with base 10: '---:'

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Grand Final Game 2 moved NA.png`.

- `count_outlier` `Lukemino` `D=2,742`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: D value `2742` is above the critical OCR outlier threshold.

- `count_outlier` `UltraViolet` `D=3,058`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: D value `3058` is above the critical OCR outlier threshold.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Grand Final Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Grand Final Game 3 moved NA.png`.

- `count_outlier` `Sugarfree` `E=99`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Rialto` | Elapsed: `19:10`
  - Image: `Player Stats/NA/Playoff Grand Final Game 3 moved NA.png`
  - Note: E value `99` is above the critical OCR outlier threshold.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Grand Final Game 4 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Grand Final Game 4 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Lower Bracket Final Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Lower Bracket Final Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Lower Bracket Final Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Lower Bracket Final Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Lower Bracket Semifinal Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Lower Bracket Semifinal Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Lower Bracket Semifinal Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Lower Bracket Semifinal Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Final Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Final Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Final Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Final Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 1 Game 1 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `9:99`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 2 moved NA.png`
  - Note: Elapsed time `9:99` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 1 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 1 Game 3 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Busan` | Elapsed: `17:77`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 1 moved NA.png`
  - Note: Elapsed time `17:77` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 2 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 2 Game 2 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Watchpoint: Gibraltar` | Elapsed: `15:74`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 3 moved NA.png`
  - Note: Elapsed time `15:74` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 2 Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 4 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 2 Game 4 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `9:77`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 5 moved NA.png`
  - Note: Elapsed time `9:77` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 5 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Playoff Upper Bracket Semifinal Match 2 Game 5 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `4:77`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 1 moved NA.png`
  - Note: Elapsed time `4:77` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 1 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 1 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 1 Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 1 Game 4 moved NA.png`.

- `count_outlier` `Cjay` `D=4,940`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: D value `4940` is above the critical OCR outlier threshold.

- `count_outlier` `Lep` `D=2,741`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Disguised` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: D value `2741` is above the critical OCR outlier threshold.

- `count_outlier` `Lukemino` `D=6,880`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: D value `6880` is above the critical OCR outlier threshold.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 2 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 2 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 1 Match 2 Game 3 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: Elapsed time `2:67` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `-` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: Elapsed time `1:79` is not a valid mm:ss value.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `1:74`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 1 moved NA.png`
  - Note: Elapsed time `1:74` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 2 Match 1 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 2 Match 1 Game 2 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Aatlis` | Elapsed: `19:99`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 3 moved NA.png`
  - Note: Elapsed time `19:99` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 2 Match 1 Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 2 Match 2 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 2 Match 2 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 1 Day 2 Match 2 Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 1 Match 1 Game 1 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Aatlis` | Elapsed: `9:76`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 2 moved NA.png`
  - Note: Elapsed time `9:76` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 1 Match 1 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 1 Match 1 Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 1 Match 2 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 2 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 1 Match 2 Game 3 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 2 Match 1 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 2 Match 1 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 2 Match 1 Game 3 moved NA.png`.

- `count_outlier` `Lukemino` `D=9,871`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: D value `9871` is above the critical OCR outlier threshold.

- `count_outlier` `Zeb` `D=6,783`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `LuneX Gaming` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: D value `6783` is above the critical OCR outlier threshold.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: Elapsed time `3:99` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 2 Day 2 Match 2 Game 2 moved NA.png`.

- `count_outlier` `Ryan` `D=2,249`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: D value `2249` is above the critical OCR outlier threshold.

- `count_outlier` `UltraViolet` `D=585`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: D value `585` is above the critical OCR outlier threshold.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 1 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 1 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 1 Game 3 moved NA.png`.

- `count_outlier` `Admiral` `D=5,534`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: D value `5534` is above the critical OCR outlier threshold.

- `count_outlier` `SeonJun` `D=2,967`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: D value `2967` is above the critical OCR outlier threshold.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 2 Game 1 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 2 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 2 Game 3 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Watchpoint: Gibraltar` | Elapsed: `19:77`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 4 moved NA.png`
  - Note: Elapsed time `19:77` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 4 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 1 Match 2 Game 4 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 2 Match 1 Game 1 moved NA.png`.

- `count_outlier` `zzz` `A=94`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `LuneX Gaming` | Map: `Lijiang Tower` | Elapsed: `12:55`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 1 moved NA.png`
  - Note: A value `94` is above the critical OCR outlier threshold.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 2 Match 1 Game 2 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Suravasa` | Elapsed: `12:75`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 3 moved NA.png`
  - Note: Elapsed time `12:75` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 2 Match 1 Game 3 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `75:75`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 4.png`
  - Note: Elapsed time `75:75` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 1 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 2 Match 2 Game 1 moved NA.png`.

- `elapsed_invalid`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Numbani` | Elapsed: `7:79`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 2 moved NA.png`
  - Note: Elapsed time `7:79` is not a valid mm:ss value.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 2 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 2 Match 2 Game 2 moved NA.png`.

- `source_not_found`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `-` | Elapsed: `-`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 3 moved NA.png`
  - Note: Source screenshot does not exist: `Player Stats\NA\Week 3 Day 2 Match 2 Game 3 moved NA.png`.

## Warning Findings

- `elapsed_low`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Suravasa` | Elapsed: `1:26`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Final Game 3.png`
  - Note: Elapsed time `1:26` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Aatlis` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `role_volume_high` `AlphaYi` `H=23,586`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Havana` | Elapsed: `17:59`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 2 moved NA.png`
  - Note: DPS H value `23,586` is high for the role.

- `elapsed_high`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `59:58`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Semifinal Match 1 Game 3.png`
  - Note: Elapsed time `59:58` is unusually long for one map.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Semifinal Match 2 Game 2.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_high`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Blizzard World` | Elapsed: `59:59`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Semifinal Match 2 Game 3.png`
  - Note: Elapsed time `59:59` is unusually long for one map.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 1 Game 4.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 2 Game 2.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Suravasa` | Elapsed: `1:49`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 1 Game 3.png`
  - Note: Elapsed time `1:49` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `1:29`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 1.png`
  - Note: Elapsed time `1:29` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `-` | Map: `Midtown` | Elapsed: `1:54`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 4.png`
  - Note: Elapsed time `1:54` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `1:00`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 5.png`
  - Note: Elapsed time `1:00` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Aatlis` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 1 Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 3 Game 2.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 3 Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `role_volume_high` `Kai` `H=21,234`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Lijiang Tower` | Elapsed: `5:49`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 2 Game 1.png`
  - Note: DPS H value `21,234` is high for the role.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Havana` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 1 Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `1:25`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 2 Game 3.png`
  - Note: Elapsed time `1:25` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `-` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 2 Game 4.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 3 Game 1.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Havana` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 3 Game 2.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 3 Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 1 Game 1.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `-` | Map: `Esperanca` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 2.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `-` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_KOREA_2026_WEEK3_DAY3_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `Korea` | Team: `-` | Map: `Runasapi` | Elapsed: `2:38`
  - Image: `(missing source line)`
  - Note: Elapsed time `2:38` is unusually short for a completed map.

- `role_volume_high` `zeruhh` `H=20,453`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `14:55`
  - Image: `Player Stats/NA/Playoff Lower Bracket Final Game 2 moved NA.png`
  - Note: DPS H value `20,453` is high for the role.

- `elapsed_low`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Busan` | Elapsed: `1:17`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 1 moved NA.png`
  - Note: Elapsed time `1:17` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Aatlis` | Elapsed: `1:14`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 3 moved NA.png`
  - Note: Elapsed time `1:14` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 2 moved NA.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Suravasa` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 3 moved NA.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Esperanca` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 3.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Suravasa` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 4.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Numbani` | Elapsed: `1:57`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 4.png`
  - Note: Elapsed time `1:57` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 5.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_high`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Esperanca` | Elapsed: `57:57`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 2 moved NA.png`
  - Note: Elapsed time `57:57` is unusually long for one map.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Aatlis` | Elapsed: `1:57`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 2 Game 3 moved NA.png`
  - Note: Elapsed time `1:57` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 2 moved NA.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Aatlis` | Elapsed: `1:57`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 4.png`
  - Note: Elapsed time `1:57` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Esperanca` | Elapsed: `1:26`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 3 Game 4.png`
  - Note: Elapsed time `1:26` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `1:17`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 1 moved NA.png`
  - Note: Elapsed time `1:17` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: Elapsed time `1:44` is unusually short for a completed map.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `-` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `1:45`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 5.png`
  - Note: Elapsed time `1:45` is unusually short for a completed map.

- `elapsed_high`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `45:45`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 2 moved NA.png`
  - Note: Elapsed time `45:45` is unusually long for one map.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Suravasa` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 2 Game 3 moved NA.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_unread`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Suravasa` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 3 moved NA.png`
  - Note: Elapsed time was not read, so per-10 dashboard stats skip this game.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `-` | Map: `Lijiang Tower` | Elapsed: `1:15`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 3 Game 1.png`
  - Note: Elapsed time `1:15` is unusually short for a completed map.

- `elapsed_low`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `-` | Map: `Runasapi` | Elapsed: `1:00`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 3 Game 3.png`
  - Note: Elapsed time `1:00` is unusually short for a completed map.

## Info Findings

- `all_zero_row` `JaeWoo`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Aatlis` | Elapsed: `17:19`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `JaeWoo`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Landon`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Quartz`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Simple`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TVNT`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `eisgnom`
  - File: `OWCS_EMEA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Midtown` | Elapsed: `5:34`
  - Image: `Player Stats/EMEA/Playoff Grand Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Taejong`
  - File: `OWCS_EMEA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Lijiang Tower` | Elapsed: `9:27`
  - Image: `Player Stats/EMEA/Playoff Lower Bracket Semifinal Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Simple`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Lijiang Tower` | Elapsed: `6:49`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Semifinal Match 1 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `FunnyAstro`
  - File: `OWCS_EMEA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Runasapi` | Elapsed: `59:58`
  - Image: `Player Stats/EMEA/Playoff Upper Bracket Semifinal Match 1 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Lijiang Tower` | Elapsed: `7:95`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 1 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `eisgnom`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Lijiang Tower` | Elapsed: `7:95`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 1 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Landon`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Midtown` | Elapsed: `18:19`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 1 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Galaa`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `JaeWoo`
  - File: `OWCS_EMEA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Busan` | Elapsed: `7:75`
  - Image: `Player Stats/EMEA/Week 1 Day 1 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `LBBD7`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Esperanca` | Elapsed: `24:24`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 1 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Khenail`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Lijiang Tower` | Elapsed: `1:29`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `FiXa`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kai`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Khenail`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Landon`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Seicoe`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `WMaimone`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `amdp`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `crispy`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `eisgnom`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `kevster`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Blizzard World` | Elapsed: `5:97`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ade`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Dip`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Team Peps` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `FDGoD`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Team Peps` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Taejong`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Vestola`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `WillyS`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Team Peps` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Xerion`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Team Peps` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Zorrow`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Team Peps` | Map: `Rialto` | Elapsed: `12:09`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Aatlis` | Elapsed: `6:19`
  - Image: `Player Stats/EMEA/Week 1 Day 2 Match 3 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Lijiang Tower` | Elapsed: `9:19`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 1 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ade`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Aatlis` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 1 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Midtown` | Elapsed: `19:75`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Khenail`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Lijiang Tower` | Elapsed: `7:49`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Simple`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Lijiang Tower` | Elapsed: `7:49`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `WMaimone`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Lijiang Tower` | Elapsed: `7:49`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Simple`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Rialto` | Elapsed: `12:02`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Khenail`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Aatlis` | Elapsed: `9:79`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 2 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `WillyS`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Team Peps` | Map: `Lijiang Tower` | Elapsed: `7:27`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `kevster`
  - File: `OWCS_EMEA_2026_WEEK2_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Runasapi` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 2 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `LBBD7`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Aatlis` | Elapsed: `5:79`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 1 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ade`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Lijiang Tower` | Elapsed: `5:49`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Galaa`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Lijiang Tower` | Elapsed: `5:49`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Lijiang Tower` | Elapsed: `5:49`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 2 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SirMajed`
  - File: `OWCS_EMEA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Al Qadsiah` | Map: `Numbani` | Elapsed: `17:75`
  - Image: `Player Stats/EMEA/Week 2 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `eisgnom`
  - File: `OWCS_EMEA_2026_WEEK3_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Lijiang Tower` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `FunnyAstro`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Twisted Minds` | Map: `Lijiang Tower` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 1 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Seicoe`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `EMEA` | Team: `Virtus.pro` | Map: `Lijiang Tower` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 1 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `WMaimone`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Esperanca` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `FiNN`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Suravasa` | Elapsed: `9:99`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `AlphaYi`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `FiNN`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Haku`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kai`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Khenail`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `LBBD7`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `ZIYAD`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Geekay Esports` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `amdp`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `4` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Blizzard World` | Elapsed: `unread`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `WMaimone`
  - File: `OWCS_EMEA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `5` | Region: `EMEA` | Team: `Anyone's Legend` | Map: `Havana` | Elapsed: `7:57`
  - Image: `Player Stats/EMEA/Week 3 Day 2 Match 2 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Hawk`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Busan` | Elapsed: `8:55`
  - Image: `Player Stats/NA/Playoff Grand Final Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Admiral`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Cjay`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Hawk`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kronik`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SeonJun`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Sugarfree`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Midtown` | Elapsed: `10:14`
  - Image: `Player Stats/NA/Playoff Grand Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Rialto` | Elapsed: `19:10`
  - Image: `Player Stats/NA/Playoff Grand Final Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lukemino`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Suravasa` | Elapsed: `15:55`
  - Image: `Player Stats/NA/Playoff Grand Final Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `UltraViolet`
  - File: `OWCS_NA_2026_PLAYOFF_GRAND_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Suravasa` | Elapsed: `15:55`
  - Image: `Player Stats/NA/Playoff Grand Final Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Sugarfree`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Busan` | Elapsed: `8:44`
  - Image: `Player Stats/NA/Playoff Lower Bracket Final Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Busan` | Elapsed: `8:44`
  - Image: `Player Stats/NA/Playoff Lower Bracket Final Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Blizzard World` | Elapsed: `14:55`
  - Image: `Player Stats/NA/Playoff Lower Bracket Final Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TR33`
  - File: `OWCS_NA_2026_PLAYOFF_LOWER_BRACKET_SEMIFINAL_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Team Liquid` | Map: `Runasapi` | Elapsed: `11:54`
  - Image: `Player Stats/NA/Playoff Lower Bracket Semifinal Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_FINAL_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Aatlis` | Elapsed: `11:38`
  - Image: `Player Stats/NA/Playoff Upper Bracket Final Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xten`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `LuneX Gaming` | Map: `Runasapi` | Elapsed: `9:99`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 1 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_PLAYOFF_UPPER_BRACKET_SEMIFINAL_MATCH_2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Busan` | Elapsed: `17:77`
  - Image: `Player Stats/NA/Playoff Upper Bracket Semifinal Match 2 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Rokit`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Disguised` | Map: `Suravasa` | Elapsed: `15:19`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kronik`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `PGE`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Disguised` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Rokit`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Disguised` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Scyle`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Disguised` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SeonJun`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Tred`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Disguised` | Map: `Midtown` | Elapsed: `9:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 1 Game 4 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Zeb`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `LuneX Gaming` | Map: `Lijiang Tower` | Elapsed: `7:45`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Admiral`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Hawk`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `NenWhy`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Sugarfree`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `UltraViolet`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Zeb`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xomba`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xten`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zzz`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `5:57`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Escanor`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Grapes`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Extinction` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Infekted`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ryan`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Extinction` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TR33`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Vega`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `pdk`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Extinction` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Extinction` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `sniper`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Extinction` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Oasis` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Escanor`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Grapes`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Infekted`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ryan`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TR33`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Vega`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `pdk`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `sniper`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `2:67`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 3.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Escanor`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Grapes`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Extinction` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Infekted`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ryan`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Extinction` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TR33`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Vega`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `pdk`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Extinction` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Extinction` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `sniper`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Extinction` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `1:79`
  - Image: `Player Stats/NA/Week 1 Day 1 Match 3 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Scyle`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Disguised` | Map: `Aatlis` | Elapsed: `19:99`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Extinction` | Map: `Lijiang Tower` | Elapsed: `17:09`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `57:57`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Zeb`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `LuneX Gaming` | Map: `Suravasa` | Elapsed: `17:56`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK1_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Extinction` | Map: `Suravasa` | Elapsed: `17:56`
  - Image: `Player Stats/NA/Week 1 Day 2 Match 2 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SeonJun`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Dallas Fuel` | Map: `Lijiang Tower` | Elapsed: `15:27`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TR33`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Team Liquid` | Map: `Lijiang Tower` | Elapsed: `15:27`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Dallas Fuel` | Map: `Aatlis` | Elapsed: `9:76`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kronik`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Watchpoint: Gibraltar` | Elapsed: `7:37`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `7:37`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `sniper`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Rialto` | Elapsed: `12:24`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK2_DAY1_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Extinction` | Map: `Aatlis` | Elapsed: `1:57`
  - Image: `Player Stats/NA/Week 2 Day 1 Match 2 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Cjay`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kronik`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `NenWhy`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Zeb`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xomba`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xten`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zzz`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `LuneX Gaming` | Map: `Watchpoint: Gibraltar` | Elapsed: `9:59`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Cjay`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kronik`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `NenWhy`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `LuneX Gaming` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SeonJun`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xomba`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `LuneX Gaming` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xten`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `LuneX Gaming` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zzz`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `LuneX Gaming` | Map: `Blizzard World` | Elapsed: `9:34`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Admiral`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Grapes`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Hawk`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Sugarfree`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `pdk`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `sniper`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Extinction` | Map: `Esperanca` | Elapsed: `3:99`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 2 Game 2 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Infekted`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `16:57`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Blizzard World` | Elapsed: `16:57`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Scyle`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Disguised` | Map: `Esperanca` | Elapsed: `1:26`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 3 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `zeruhh`
  - File: `OWCS_NA_2026_WEEK2_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Team Liquid` | Map: `Esperanca` | Elapsed: `1:26`
  - Image: `Player Stats/NA/Week 2 Day 2 Match 3 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Cjay`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Hawk`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kronik`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lukemino`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Dallas Fuel` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Sugarfree`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `UltraViolet`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Blizzard World` | Elapsed: `1:44`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Admiral`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Cjay`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Hawk`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lethal`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lukemino`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `SeonJun`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Dallas Fuel` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Sugarfree`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Rialto` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `UltraViolet`
  - File: `OWCS_NA_2026_WEEK3_DAY1_MATCH1_STATS_REVIEW.md`
  - Game: `5` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Runasapi` | Elapsed: `1:45`
  - Image: `Player Stats/NA/Week 3 Day 1 Match 1 Game 5.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Lep`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Disguised` | Map: `Lijiang Tower` | Elapsed: `12:55`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `PGE`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Disguised` | Map: `Lijiang Tower` | Elapsed: `12:55`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xomba`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `LuneX Gaming` | Map: `Lijiang Tower` | Elapsed: `12:55`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xten`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `LuneX Gaming` | Map: `Lijiang Tower` | Elapsed: `12:55`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xomba`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `LuneX Gaming` | Map: `Runasapi` | Elapsed: `75:75`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `xten`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH1_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `LuneX Gaming` | Map: `Runasapi` | Elapsed: `75:75`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 1 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Kellan`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Dallas Fuel` | Map: `Busan` | Elapsed: `8:05`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 1 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Ryan`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Extinction` | Map: `Suravasa` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `scuffed`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH2_STATS_REVIEW.md`
  - Game: `3` | Region: `NA` | Team: `Extinction` | Map: `Suravasa` | Elapsed: `unread`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 2 Game 3 moved NA.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Admiral`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Lijiang Tower` | Elapsed: `1:15`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `UltraViolet`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `1` | Region: `NA` | Team: `Spacestation Gaming` | Map: `Lijiang Tower` | Elapsed: `1:15`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 3 Game 1.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `TR33`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `2` | Region: `NA` | Team: `Team Liquid` | Map: `Aatlis` | Elapsed: `7:54`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 3 Game 2.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.

- `all_zero_row` `Vega`
  - File: `OWCS_NA_2026_WEEK3_DAY2_MATCH3_STATS_REVIEW.md`
  - Game: `4` | Region: `NA` | Team: `Team Liquid` | Map: `Watchpoint: Gibraltar` | Elapsed: `3:34`
  - Image: `Player Stats/NA/Week 3 Day 2 Match 3 Game 4.png`
  - Note: All stat values are zero; verify if this was a real DNP/blank row or OCR failure.
