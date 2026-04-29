# OWCS EMEA 2026 Team Rosters

## Scope

This file stores the 2026 Stage 1 roster baseline for OWCS EMEA.

## Field Rule

Each record uses only:

- team_name
- player_id
- position

Real names are intentionally excluded.

## Source Rule

- Baseline team entries are taken from the OWCS EMEA 2026 Stage 1 Liquipedia participant section.
- DNP tags visible on the source page are not preserved in the simplified final records.
- Players marked as having left the team are excluded from the simplified final records.

## Team Rosters

### Team Peps

- Team Peps / Zorrow / DPS
- Team Peps / Dip / DPS
- Team Peps / SoOn / DPS
- Team Peps / WillyS / Tank
- Team Peps / FDGoD / Support
- Team Peps / Xerion / Support

### Twisted Minds

- Twisted Minds / Quartz / DPS
- Twisted Minds / Youbi / DPS
- Twisted Minds / JaeWoo / DPS
- Twisted Minds / TVNT / Tank
- Twisted Minds / KSAA / Tank
- Twisted Minds / FunnyAstro / Support
- Twisted Minds / Simple / Support

### Virtus.pro

- Virtus.pro / kevster / DPS
- Virtus.pro / Seicoe / DPS
- Virtus.pro / eisgnom / Tank
- Virtus.pro / FiXa / Support
- Virtus.pro / Landon / Support

### Geekay Esports

- Geekay Esports / LBBD7 / DPS
- Geekay Esports / AlphaYi / DPS
- Geekay Esports / ZIYAD / Tank
- Geekay Esports / Haku / Support
- Geekay Esports / FiNN / Support

### Al Qadsiah

- Al Qadsiah / Ade / DPS
- Al Qadsiah / Taejong / DPS
- Al Qadsiah / Vestola / Tank
- Al Qadsiah / Galaa / Support
- Al Qadsiah / SirMajed / Support

### Anyone's Legend

- Anyone's Legend / Kai / DPS
- Anyone's Legend / WMaimone / DPS
- Anyone's Legend / amdp / Tank
- Anyone's Legend / Tama / Tank
- Anyone's Legend / crispy / Support
- Anyone's Legend / Khenail / Support

## Structured Records

```json
[
  { "team_name": "Team Peps", "player_id": "Zorrow", "position": "DPS" },
  { "team_name": "Team Peps", "player_id": "Dip", "position": "DPS" },
  { "team_name": "Team Peps", "player_id": "SoOn", "position": "DPS" },
  { "team_name": "Team Peps", "player_id": "WillyS", "position": "Tank" },
  { "team_name": "Team Peps", "player_id": "FDGoD", "position": "Support" },
  { "team_name": "Team Peps", "player_id": "Xerion", "position": "Support" },

  { "team_name": "Twisted Minds", "player_id": "Quartz", "position": "DPS" },
  { "team_name": "Twisted Minds", "player_id": "Youbi", "position": "DPS" },
  { "team_name": "Twisted Minds", "player_id": "JaeWoo", "position": "DPS" },
  { "team_name": "Twisted Minds", "player_id": "TVNT", "position": "Tank" },
  { "team_name": "Twisted Minds", "player_id": "KSAA", "position": "Tank" },
  { "team_name": "Twisted Minds", "player_id": "FunnyAstro", "position": "Support" },
  { "team_name": "Twisted Minds", "player_id": "Simple", "position": "Support" },

  { "team_name": "Virtus.pro", "player_id": "kevster", "position": "DPS" },
  { "team_name": "Virtus.pro", "player_id": "Seicoe", "position": "DPS" },
  { "team_name": "Virtus.pro", "player_id": "eisgnom", "position": "Tank" },
  { "team_name": "Virtus.pro", "player_id": "FiXa", "position": "Support" },
  { "team_name": "Virtus.pro", "player_id": "Landon", "position": "Support" },

  { "team_name": "Geekay Esports", "player_id": "LBBD7", "position": "DPS" },
  { "team_name": "Geekay Esports", "player_id": "AlphaYi", "position": "DPS" },
  { "team_name": "Geekay Esports", "player_id": "ZIYAD", "position": "Tank" },
  { "team_name": "Geekay Esports", "player_id": "Haku", "position": "Support" },
  { "team_name": "Geekay Esports", "player_id": "FiNN", "position": "Support" },

  { "team_name": "Al Qadsiah", "player_id": "Ade", "position": "DPS" },
  { "team_name": "Al Qadsiah", "player_id": "Taejong", "position": "DPS" },
  { "team_name": "Al Qadsiah", "player_id": "Vestola", "position": "Tank" },
  { "team_name": "Al Qadsiah", "player_id": "Galaa", "position": "Support" },
  { "team_name": "Al Qadsiah", "player_id": "SirMajed", "position": "Support" },

  { "team_name": "Anyone's Legend", "player_id": "Kai", "position": "DPS" },
  { "team_name": "Anyone's Legend", "player_id": "WMaimone", "position": "DPS" },
  { "team_name": "Anyone's Legend", "player_id": "amdp", "position": "Tank" },
  { "team_name": "Anyone's Legend", "player_id": "Tama", "position": "Tank" },
  { "team_name": "Anyone's Legend", "player_id": "crispy", "position": "Support" },
  { "team_name": "Anyone's Legend", "player_id": "Khenail", "position": "Support" }
]
```

## Notes

- This file is prepared as the EMEA equivalent of the Korea and Japan roster baselines.
- Liquipedia listed SoOn and Youbi with DNP markers on the Stage 1 page; those markers are intentionally omitted from the simplified records.
- If Liquipedia revises a roster retroactively, this file should be updated only with a clearly stated note.
