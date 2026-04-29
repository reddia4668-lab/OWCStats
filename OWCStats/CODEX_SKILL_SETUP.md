# Codex Skill Setup

The repository includes local copies of OWCStats project skills here:

- `codex-skills/owcs-stats-screenshot-parser/`
- `codex-skills/owcs-region-schedule-builder/`
- `codex-skills/project-continuity-planning/`
- `codex-skills/owcs-player-scatter-charts/`

To install them into Codex on another PC, run:

```powershell
powershell -ExecutionPolicy Bypass -File .\OWCStats\install_owcs_skill.ps1
```

This copies each skill into:

- `%CODEX_HOME%\skills\<skill-name>`
- or `~/.codex/skills/<skill-name>` if `CODEX_HOME` is not set

After that, reopen Codex if needed so the skills are available in the new environment.
