---
name: owcs-region-schedule-builder
description: Use when the user asks to prepare OWCS regional team rosters, regular season schedules, or playoff schedules for a new region such as Japan, Pacific, EMEA, North America, or China, following the OWCStats Korea/Japan file structure.
---

# OWCS Region Schedule Builder

Use this skill when the user asks to organize another OWCS region's participants, rosters, regular season schedule, or playoff schedule.

## Core Workflow

1. Read the local workflow reference:
   - `C:\Users\user\Documents\Playground\OWCStats\OWCS_REGION_SCHEDULE_WORKFLOW.md`
2. Inspect current examples before writing:
   - `OWCS_KOREA_2026_WEEKS_1_TO_4.md`
   - `TEAM_ROSTERS_2026.md`
   - `OWCS_JAPAN_2026_STAGE1_REGULAR_SEASON.md`
   - `OWCS_JAPAN_2026_TEAM_ROSTERS.md`
   - `MATCH_INFO_FORMAT.md`
3. Use Liquipedia as the primary source for the event page, regular season page, roster/team pages, and playoff bracket.
4. Create or update these files for the requested region:
   - `OWCS_<REGION>_2026_TEAM_ROSTERS.md`
   - `OWCS_<REGION>_2026_STAGE1_REGULAR_SEASON.md`
5. Include playoffs in the schedule file when the user asks for playoffs or the event page clearly includes a playoff bracket.

## Data Rules

- Preserve source event time zone unless the user asks for conversion.
- Store schedules before results; leave results empty unless the user supplied or requested results.
- Use `verified`, `unverified`, or `time unverified` labels rather than guessing.
- Expand team acronyms into canonical full team names.
- Keep player records limited to `team_name`, `player_id`, and `position`.
- Exclude real names, DNP tags, and players marked as left.
- If a role cannot be confirmed, use `Unknown`.

## Output Shape

Roster files must include:

- Scope
- Field Rule
- Source Rule
- Team Rosters
- Structured Records
- Notes

Schedule files must include:

- Purpose
- Verification Labels
- Core Tournament Metadata
- Participants
- Week sections
- Result Tracking
- Regional Playoffs, when applicable
- Notes

## Validation

Before finalizing:

- ensure all participant names are consistent between roster and schedule files
- check that match counts fit the visible event format
- check playoff seeds and matchups against the source
- leave uncertain values explicitly labeled
- run `git status --short` and mention only files touched for this task

## Final Response

State:

- which files were created or updated
- whether playoffs were included
- which values remain unknown or unverified
- that no unrelated existing changes were reverted
