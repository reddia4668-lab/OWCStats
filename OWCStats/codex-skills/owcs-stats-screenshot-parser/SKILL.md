---
name: owcs-stats-screenshot-parser
description: Parse, classify, rename, and file OWCS match result and player stat screenshots, then update OWCStats result/review/dashboard files. Use when Codex is given Overwatch Champions Series scoreboard screenshots, or when the user says a region name plus Korean trigger phrases like "스크린샷에 경기 결과를 업로드 했음", "스크린샷에 선수 스탯을 업로드 했음", or "스크린샷에 경기 결과 및 선수 스탯을 업로드 했음". Cross-check visible phase, Week, Day, Match, Game, map, teams, and player rows against saved regional schedules, result, map, and roster files for Korea, Japan, Pacific, EMEA, NA, or China.
---

# OWCS Stats Screenshot Parser

Use this skill when the user provides OWCS scoreboard screenshots that show the in-broadcast `GAME DATA` table and wants them turned into structured OWCStats records.

## Auto-Import Trigger

If the user says a region name plus a phrase like `스크린샷에 경기 결과를 업로드 했음`, `스크린샷에 선수 스탯을 업로드 했음`, or `스크린샷에 경기 결과 및 선수 스탯을 업로드 했음`, immediately run the full import workflow for that region.

Normalize region names to folder labels:

- `한국` / `Korea` -> `Korea`
- `일본` / `Japan` -> `Japan`
- `퍼시픽` / `Pacific` -> `Pacific`
- `EMEA` -> `EMEA`
- `북미` / `NA` -> `NA`
- `중국` / `China` -> `China`

Use these default source folders:

- `C:\Users\user\Documents\Playground\OWCStats\스크린샷`
- `C:\Users\user\Documents\Playground\OWCStats\Player Stats\스크린샷`

Move classified images into:

- result screenshots: `C:\Users\user\Documents\Playground\OWCStats\Match Results\{Region}`
- player stat screenshots: `C:\Users\user\Documents\Playground\OWCStats\Player Stats\{Region}`

Do not silently overwrite existing images. If a destination filename exists with different content, keep both by adding a short suffix and report the conflict.

## Batch Import Workflow

1. List all new images in the source folders before moving anything.
2. Classify each image as result popup, broadcast `GAME DATA` table, in-client scoreboard stat table, or ambiguous.
3. Read the visible overlay fields:
   - phase label, if visible (`Regular Season`, `Seeding Decider`, `LCQ`, `Playoff`)
   - `WEEK X DAY Y`
   - `MATCH X GAME Y`
   - map name and elapsed time
   - top team / bottom team names or acronyms
   - result score, MVP, bans, and map outcomes when visible
4. Cross-check those values against the saved OWCStats files for the requested region.
5. Use the saved schedule and result files to confirm the expected matchup and map order before trusting the screenshot label blindly.
6. If a player-stat screenshot has no team logo, team name, or acronym, infer teams from the visible player rows:
   - Extract the five player names on each side.
   - Match each side against the requested region's roster file.
   - Assign a team when at least four players match one roster, or when all five match after applying roster-approved capitalization aliases.
   - Use known schedule pairing, map order, and nearby result screenshots as tie-breakers.
   - If ambiguity remains, do not guess silently; report the unresolved player set and avoid writing final stats for that image until resolved.
7. Rename and move images to the regional folders using canonical filenames:
   - result popup: `{WeekOrPhase} Day {day} Match {match}.png`
   - player stat table: `{WeekOrPhase} Day {day} Match {match} Game {game}.png`
   - use `SD Day ...` for Seeding Decider
   - use `LCQ Day ...` for LCQ
8. Write or update the matching review and result files.
9. Refresh the relevant dashboard or generated summaries.
10. End with an import report listing moved files, updated markdown files, conflicts, unresolved screenshots, and any teams inferred from rosters instead of logos.

## Workflow

1. Open the supplied screenshots and read the visible overlay fields:
   - phase label, if visible (`Regular Season`, `Seeding Decider`, `LCQ`, `Playoff`)
   - `WEEK X DAY Y`
   - `MATCH X GAME Y`
   - map name
   - elapsed time
   - top team / bottom team names or acronyms
2. Cross-check those values against the saved OWCStats files in `C:\Users\user\Documents\Playground\OWCStats`.
3. Use the saved regional schedule and result files to confirm the expected matchup and map order before trusting the screenshot label blindly.
4. Classify the period bucket before writing files:
   - Regular Season: use `Week 1`, `Week 2`, `Week 3`, or `Week 4`.
   - Seeding Decider: use `Seeding Decider`; do not force it into a week.
   - LCQ: use `LCQ`; do not force it into a week.
   - Playoff: use `Playoff`; do not force it into a week.
5. Use the saved roster file to verify the ten observed players, infer missing team labels from player sets when needed, and infer the role labels:
   - shield icon = `Tank`
   - gun icon = `DPS`
   - cross icon = `Support`
6. Write or update a review file in the established format used by the existing review files.
7. If the supplied material includes result popups, MVP, bans, or map outcomes, update the matching saved result file in the same turn.
8. Every time new stat-table screenshots or result popups are provided, update the relevant dashboard in the same turn. For Korea, update `C:\Users\user\Documents\Playground\OWCStats\owcstats_current_dashboard.html`.
9. Prefer running `python refresh_current_dashboard.py` after writing review files so dashboard period rows are rebuilt from source review files.
10. Treat the dashboard as required output, not an optional follow-up. If the dashboard refresh script cannot run, patch the embedded dashboard data directly and explain why.
11. If the screenshot overlay conflicts with saved match info, call that out explicitly in an `Overlay alignment` note instead of silently rewriting history.
12. Before any dashboard refresh, canonicalize player names against `TEAM_ROSTERS_2026.md` and merge case-only duplicates such as `BLISS/Bliss`, `SKEWED/skewed`, or `shu/Shu` into the roster-approved spelling.
13. Treat case-only name differences as the same player everywhere in downstream views, charts, and aggregates unless the roster file explicitly distinguishes them.

## Definition Of Done

A screenshot/result turn is complete only when all applicable outputs are updated:

- review markdown file
- saved week result file
- `owcstats_current_dashboard.html`
- canonical player dedupe behavior remains intact

For Seeding Decider, LCQ, and Playoff, replace "saved week result file" with the matching phase result file.

## Project Files To Read

Read these files as needed:

- `C:\Users\user\Documents\Playground\OWCStats\OWCS_KOREA_2026_WEEKS_1_TO_4.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_JAPAN_2026_STAGE1_REGULAR_SEASON.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_EMEA_2026_STAGE1_REGULAR_SEASON.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_KOREA_2026_WEEK1_RESULTS.md`
- `C:\Users\user\Documents\Playground\OWCStats\TEAM_ROSTERS_2026.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_JAPAN_2026_TEAM_ROSTERS.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_EMEA_2026_TEAM_ROSTERS.md`
- `C:\Users\user\Documents\Playground\OWCStats\ALL_MAPS.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_SCREENSHOT_IMPORT_WORKFLOW.md`

If needed, inspect an existing review file that matches the target format. The most reliable examples live in:

- `C:\Users\user\Documents\Playground\OWCStats\OWCS_KOREA_2026_WEEK1_DAY1_MATCH1_STATS_REVIEW.md`
- `C:\Users\user\Documents\Playground\OWCStats\OWCS_KOREA_2026_WEEK1_DAY2_MATCH1_STATS_REVIEW.md`

## Output Format

Use this exact section order:

1. Title:
   - Regular Season: `# OWCS Korea 2026 Week X Day Y Match Z Stats Review`
   - Seeding Decider: `# OWCS Korea 2026 Seeding Decider Match Z Stats Review`
   - LCQ: `# OWCS Korea 2026 LCQ {Round Label} Match Z Stats Review`
   - Playoff: `# OWCS Korea 2026 Playoff {Round Label} Stats Review`
2. One-line purpose summary
3. `## Cross-check summary`
4. `### Saved match result reference`
5. `### Roster alignment`
6. `### Overlay alignment`
7. One `## Game N` section per screenshot/game
8. Inside each game section:
   - overlay line
   - map line
   - elapsed time line
   - one `### Team Name` table per team

Each player table must use these columns only:

| Player | Role | E | A | D | DMG | H | MIT |

Keep numbers as integers with comma separators where appropriate.

The downstream dashboard builder will compute per-10 stats and `E/D` automatically.

## Decision Rules

- Prefer the screenshot for player stat values.
- Prefer the saved schedule/results files for expected match order and matchup naming.
- Prefer the roster file for stable team naming and player spelling.
- If team logos/acronyms are absent, infer team identity from visible player names by roster overlap before writing the review file.
- Require strong roster evidence for logo-free team inference: at least four of five visible players matching one team, or all five after canonical-name/case aliasing.
- If a logo-free screenshot still has ambiguous team identity after roster and schedule cross-checks, keep it unresolved and mention the ambiguity in the final import report.
- Regular-season files remain week-based; Seeding Decider, LCQ, and Playoff files are phase-based.
- Use `OWCS_KOREA_2026_SEEDING_DECIDER_RESULTS.md`, `OWCS_KOREA_2026_LCQ_RESULTS.md`, and `OWCS_KOREA_2026_PLAYOFF_RESULTS.md` for non-week result records.
- If the same player appears with different capitalization across screenshots, always keep the roster spelling and merge the stats into one player record.
- Keep player names and team names in English; dashboard localization only changes metric labels.
- If the screenshot uses a longer broadcast team name such as `RODE ONSIDE GAMING`, keep the stored canonical team name in the review file and mention the broadcast variant in the alignment note only if it matters.
- If a player substitution appears between games, record the players exactly as shown and mention the rotation in the roster alignment section.
- Do not invent hidden stats or hero-playtime summaries from the visible hero icon. Treat the shown hero only as a visible-at-capture hint unless the user explicitly asks for hero tracking.

## When A Screenshot Set Is Incomplete

- Still write the file if at least one valid game screenshot is provided.
- Clearly state which games are present.
- Do not fabricate missing games.

## Reference

For the recurring file patterns and existing project conventions, read [references/project-context.md](references/project-context.md).
