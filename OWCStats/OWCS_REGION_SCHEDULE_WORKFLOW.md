# OWCS Region Schedule Workflow

## Purpose

This document defines the repeatable process for adding a new OWCS 2026 region to OWCStats.

Use it when the user asks to prepare another region such as Japan, Pacific, EMEA, North America, or China.

The expected output is a pair of project files:

- `OWCS_<REGION>_2026_TEAM_ROSTERS.md`
- `OWCS_<REGION>_2026_STAGE1_REGULAR_SEASON.md`

If the region has playoff matches on the same Liquipedia event page, include them in the schedule file after the regular season section.

## Inputs

Minimum input from the user:

- Region name
- Relevant Liquipedia event page, regular season page, or both

Useful optional input:

- Whether to include playoff schedules immediately
- Whether to preserve source time zone or convert to KST
- Whether to include already-known results

Default assumptions:

- Preserve the source event time zone.
- Record schedules first and leave results empty until the user provides verified results or stat screenshots.
- Use English team and player names exactly as the project stores them.

## Source Policy

Liquipedia is the primary source for:

- event name
- team names
- regular season schedule
- playoff bracket and seed order
- match format
- date range
- time zone
- roster baseline

If source snippets are incomplete, search the connected team pages, player pages, match pages, and Liquipedia match listing snippets.

Do not guess missing values. If a time, player role, or matchup cannot be confirmed, write it as unverified or unknown and explain the gap in the Notes section.

## Step 1 - Read Existing Project Patterns

Before writing a new region, inspect the current baseline files:

- `OWCS_KOREA_2026_WEEKS_1_TO_4.md`
- `TEAM_ROSTERS_2026.md`
- `OWCS_JAPAN_2026_STAGE1_REGULAR_SEASON.md`
- `OWCS_JAPAN_2026_TEAM_ROSTERS.md`
- `MATCH_INFO_FORMAT.md`

Match their simple markdown style:

- short metadata section
- `verified` labels
- week/day headings for regular season
- playoff section after result tracking
- no match results unless explicitly verified for this task
- roster records with only `team_name`, `player_id`, and `position`

## Step 2 - Confirm Region Metadata

Capture these fields:

- series_name
- tournament_name
- stage
- phase
- region
- subregion
- format_type
- regular season match format
- playoff match format, if applicable
- timezone
- date range
- source page URLs

Use `Asia` as the region for Korea, Japan, Pacific, and China event pages when Liquipedia places the event under Asia.

## Step 3 - Build Participant List

Create the participant list from the event page.

For each team, preserve canonical project spelling:

- `ENTER FORCE.36`, not shortened forms like `E36`
- `Please Not Hero Ban`, not shortened forms like `PNHB`
- `Tokyo Ta1yo's`, including punctuation

If Liquipedia uses acronyms in a match listing, expand them to the full team names in the project file.

## Step 4 - Build Roster File

Create `OWCS_<REGION>_2026_TEAM_ROSTERS.md`.

Required sections:

- title
- Scope
- Field Rule
- Source Rule
- Team Rosters
- Structured Records
- Notes

Roster rules:

- store only `team_name`, `player_id`, and `position`
- exclude real names
- exclude players marked as having left the team
- do not preserve DNP tags in the simplified records
- keep player ID capitalization as shown by the most reliable Liquipedia source
- if a role is not visible, mark it as `Unknown` instead of inferring from memory

Markdown roster line format:

```text
- Team Name / player_id / Role
```

Structured record format:

```json
{ "team_name": "Team Name", "player_id": "player_id", "position": "Role" }
```

## Step 5 - Build Regular Season Schedule

Create `OWCS_<REGION>_2026_STAGE1_REGULAR_SEASON.md`.

Required sections:

- title
- Purpose
- Verification Labels
- Core Tournament Metadata
- Participants
- Week sections
- Result Tracking
- Notes

Match line format:

```text
- Match N - verified - HH:MM TZ: Team A vs Team B
```

If time is unavailable:

```text
- Match N - verified matchup, time unverified: Team A vs Team B
```

If only the slot is known:

```text
- Match N - unverified matchup, verified time - HH:MM TZ: TBD vs TBD
```

## Step 6 - Add Playoffs When Available

Append playoff information after `Result Tracking`.

Required playoff sections:

- Regional Playoffs
- Playoff Format
- Playoff Seeding
- Playoff Schedule
- Playoff Notes

Capture:

- playoff date range
- bracket type
- playoff match format
- advancement or qualification rule
- seed list
- semifinals
- third-place match, if present
- grand final

Use this line format:

```text
- Match 1 - verified - HH:MM TZ: Team A vs Team B
- Third Place Match - verified matchup, verified time - HH:MM TZ: Team A vs Team B
- Grand Final - verified matchup, time unverified from accessible snippets: Team A vs Team B
```

Do not infer final-day matchups from bracket logic unless the semifinal outcomes or final placements are visible from a reliable source. If inferred from standings or bracket structure, label the note clearly.

## Step 7 - Result Handling

For schedule setup tasks, do not add results by default.

Only add results if:

- the user asks for results, or
- the task explicitly says to capture completed match outcomes, or
- the result is already part of the user's supplied data for this turn

When results are not added, include:

```text
Results are intentionally not stored in this file yet.

This file is meant to be the baseline schedule that later result and stat files will attach to.
```

## Step 8 - Validation Checklist

Before finishing, verify:

- every participant appears in the roster file
- every participant appears in the schedule participants list
- team names are spelled consistently across roster and schedule files
- regular season match count matches the event format
- playoff seed names match team names exactly
- unconfirmed data is labeled instead of guessed
- the new files are the only region files changed unless the user requested broader updates

Use `git status --short` to confirm which files were changed.

## Definition Of Done

A region schedule setup is complete when:

- roster file exists
- regular season schedule file exists
- playoff section exists if the user requested playoffs or the event page includes a clear playoff bracket
- uncertainty is explicitly documented
- no unrelated user changes were reverted
- final response names the created files and any remaining unknowns
