# OWCS Screenshot Import Workflow

## Purpose

This workflow defines how to handle future OWCS result popup and `GAME DATA` screenshots when the user only provides images.

The goal is that Codex can infer the match context from the screenshots, write the right review/result files, and refresh the dashboard without the user having to manually label every image.

## Auto-Import Trigger

When the user says a region name plus a phrase like `스크린샷에 경기 결과를 업로드 했음`, `스크린샷에 선수 스탯을 업로드 했음`, or `스크린샷에 경기 결과 및 선수 스탯을 업로드 했음`, immediately run the full import workflow for that region.

Default source folders:

- New mixed screenshots: `C:\Users\user\Documents\Playground\OWCStats\스크린샷`
- New player-stat screenshots, if the user placed them there: `C:\Users\user\Documents\Playground\OWCStats\Player Stats\스크린샷`

Default destination folders:

- Match result screenshots: `C:\Users\user\Documents\Playground\OWCStats\Match Results\{Region}`
- Player stat screenshots: `C:\Users\user\Documents\Playground\OWCStats\Player Stats\{Region}`

Supported region labels and folder names:

- `Korea`
- `Japan`
- `Pacific`
- `EMEA`
- `NA`
- `China`

If the user writes the region in Korean or common shorthand, normalize it to the folder name before moving files: `한국` -> `Korea`, `일본` -> `Japan`, `퍼시픽` -> `Pacific`, `북미`/`NA` -> `NA`, `중국` -> `China`.

## Auto-Import Procedure

1. List the new screenshots in the source folders before moving anything.
2. For each image, classify it as:
   - result popup / match result
   - `GAME DATA` player stat table
   - in-client scoreboard player stat table
   - ambiguous / unsupported
3. Read the visible overlay and image content:
   - phase / week / day / match / game
   - map and elapsed time
   - teams, score, MVP, bans, and map results for result screenshots
   - player rows and stat columns for stat screenshots
4. Cross-check against the known schedule and roster files for the requested region before deciding the final filename.
5. If a player-stat image does not show team logos, team names, or acronyms, infer each side by roster:
   - Extract the five visible player names on each side.
   - Compare each five-player set against the requested region's roster file.
   - Assign the team when at least four visible players match one roster, or when all five match after applying known capitalization/canonical-name aliases.
   - If two teams remain plausible, use the known schedule, opponent pairing, map order, and nearby result screenshots to resolve it.
   - If ambiguity remains, do not guess silently; keep the screenshot in the source folder or use an `UNRESOLVED` suffix and report exactly which player set could not be assigned.
6. Move or rename images into the correct regional destination folder using the canonical pattern:
   - result popup: `{PhaseOrWeek} Day {day} Match {match}.png`
   - player stat table: `{PhaseOrWeek} Day {day} Match {match} Game {game}.png`
   - for Seeding Decider use `SD Day ...`
   - for LCQ use `LCQ Day ...`
7. If the image filename and visible overlay disagree, prefer the overlay plus schedule cross-check, and document the conflict in the review file.
8. Update the matching result markdown file and/or stats review markdown file.
9. Refresh dashboards or generated summaries that are derived from the updated markdown.
10. End with a concise import report listing:
   - files moved/renamed
   - result records updated
   - stats review files updated
   - ambiguous screenshots needing human review
   - any overlay/schedule conflicts
   - any teams inferred from player rosters rather than logos

Never overwrite a destination image with different content silently. If a destination path already exists, compare size and visually inspect when necessary; if it is not the same image, create a suffixed filename and report the conflict.

## Phase Buckets

Use these period buckets for dashboard aggregation:

- `Week 1`
- `Week 2`
- `Week 3`
- `Week 4`
- `Seeding Decider`
- `LCQ`
- `Playoff`

Regular-season matches stay week-based. Seeding Decider, LCQ, and Playoff matches are not week-based and must never be forced into `Week 4` or another regular-season bucket.

## Context Inference Rules

When screenshots are provided, infer context in this order:

1. Read visible overlay labels such as `WEEK X DAY Y`, `MATCH N GAME M`, map name, elapsed time, result score, MVP, and bans.
2. Use team logos/acronyms plus visible player rows to identify the two teams.
3. If team logos/acronyms are missing, identify teams from the visible player names by matching each side against the requested region's roster file.
4. Cross-check regular-season matches against the region schedule file, such as `OWCS_KOREA_2026_WEEKS_1_TO_4.md`, `OWCS_JAPAN_2026_STAGE1_REGULAR_SEASON.md`, `OWCS_EMEA_2026_STAGE1_REGULAR_SEASON.md`, or the matching saved schedule for the requested region.
5. For post-regular-season phases, use the phase label, bracket label, date, broadcast match number, result popup, and teams to infer whether the bucket is `Seeding Decider`, `LCQ`, or `Playoff`.
6. If the screenshot includes only a broadcast match number, use nearby result screenshots and team pairing to resolve the phase before writing files.
7. If two phases could plausibly match, write an `Overlay alignment` note and keep the import in the more explicit visible phase label.

## File Naming

Regular season:

- Review file: `OWCS_KOREA_2026_WEEK{week}_DAY{day}_MATCH{match}_STATS_REVIEW.md`
- Result file: `OWCS_KOREA_2026_WEEK{week}_RESULTS.md`

Seeding Decider:

- Review file: `OWCS_KOREA_2026_SEEDING_DECIDER_MATCH{match}_STATS_REVIEW.md`
- Result file: `OWCS_KOREA_2026_SEEDING_DECIDER_RESULTS.md`

LCQ:

- Review file: `OWCS_KOREA_2026_LCQ_{round_or_day}_MATCH{match}_STATS_REVIEW.md`
- Result file: `OWCS_KOREA_2026_LCQ_RESULTS.md`

Playoff:

- Review file: `OWCS_KOREA_2026_PLAYOFF_{round_label}_STATS_REVIEW.md`
- Result file: `OWCS_KOREA_2026_PLAYOFF_RESULTS.md`

Use uppercase ASCII labels in filenames. Use spaces and natural bracket names inside the markdown title and body.

## Review File Titles

Regular season:

- `# OWCS Korea 2026 Week X Day Y Match Z Stats Review`

Seeding Decider:

- `# OWCS Korea 2026 Seeding Decider Match Z Stats Review`

LCQ:

- `# OWCS Korea 2026 LCQ {Round Label} Match Z Stats Review`

Playoff:

- `# OWCS Korea 2026 Playoff {Round Label} Stats Review`

## Dashboard Refresh

After writing or updating any review file, run:

```powershell
python refresh_current_dashboard.py
```

The script scans every `OWCS_KOREA_2026_*_STATS_REVIEW.md` file, infers its period bucket from the filename/title, canonicalizes player names against `TEAM_ROSTERS_2026.md`, aggregates the rows, and updates `owcstats_current_dashboard.html`.

## Result Popup Handling

If result popup screenshots are included, update the matching result file in the same turn.

Record:

- teams
- winner and loser
- series score
- MVP
- maps and map scores
- bans
- any visible broadcast slot number

For Seeding Decider, LCQ, and Playoff, store results in their phase-specific result files instead of week result files.

## Incomplete Image Sets

If the image set is incomplete, still create the review file from the visible games and state which games are present.

Do not invent missing maps, scores, players, bans, or hidden stats.
