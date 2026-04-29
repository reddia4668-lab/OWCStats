# Korea Player Stats Verification Summary

Verification date: 2026-04-28

## Scope

- Image folder checked: `Player Stats/Korea`
- Images found: 157
- Saved stat review files mapped: 157 / 157
- Numeric stat cells attempted by OCR: 9,420

## Result

The saved player stat review files are present for every Korea player-stat image in the folder.

The OCR pass produced 657 mismatch candidates, but manual review of the largest mismatch clusters showed they are not player-stat transcription errors. The biggest clusters came from image/layout alignment issues:

- `Week 3 Day 2 Match 1 Game 2.png` visually shows `MATCH 22 GAME 3 / Havana 15:21`.
- `Week 3 Day 2 Match 1 Game 3.png` visually shows `MATCH 22 GAME 2 / Esperanca 4:10`.
- `Week 3 Day 1 Match 3 Game 5.png` is an in-client scoreboard capture, not the standard OWCS broadcast `GAME DATA` layout, so the OCR coordinates are not applicable.
- Several lower-count OCR candidates are false positives caused by small white digits, dark backgrounds, zero values, or cropped-width broadcasts.

## Manual Spot Checks

The following high-risk mismatch groups were manually opened and compared against their saved review rows:

- `Week 2 Day 3 Match 3 Game 4.png`: saved stats match the visible player rows; OCR mismatch came from team/table order and row-position assumptions.
- `Week 3 Day 1 Match 3 Game 5.png`: saved stats match the visible in-client scoreboard values for Crazy Raccoon and T1.
- `Week 3 Day 2 Match 1 Game 2.png` and `Game 3.png`: saved review file values are correct, but the two PNG filenames are swapped relative to the visible overlay game numbers.
- `Week 2 Day 1 Match 3 Game 1.png`: saved stats match the visible Crazy Raccoon vs ONSIDE GAMING rows.
- `Week 4 Day 3 Match 2 Game 1.png`: saved stats match the visible RODE ONSIDE GAMING vs Team Falcons rows; OCR mismatch came from horizontal crop/coordinate drift.

## Follow-up

No saved player-stat review file needed a stat-value edit from this verification pass.

Recommended cleanup:

- Rename or note the swapped source images:
  - `Week 3 Day 2 Match 1 Game 2.png` currently contains Game 3.
  - `Week 3 Day 2 Match 1 Game 3.png` currently contains Game 2.
- Treat `korea_player_stats_ocr_validation.csv` as an OCR candidate log, not a final error list.
