# OWCS NA 2026 Team Rosters

## Scope

This file stores the 2026 Stage 1 roster baseline for OWCS NA.

## Field Rule

Each record uses only:

- team_name
- player_id
- position

Real names are intentionally excluded.

## Source Rule

- Baseline team entries are taken from the OWCS NA 2026 Stage 1 Liquipedia participant section.
- DNP tags visible on the source page are not preserved in the simplified final records.
- Players marked as having left the team are excluded from the simplified final records.

## Team Rosters

### Dallas Fuel

- Dallas Fuel / Kronik / DPS
- Dallas Fuel / SeonJun / DPS
- Dallas Fuel / Kellan / Tank
- Dallas Fuel / Cjay / Support
- Dallas Fuel / Lukemino / Support

### Disguised

- Disguised / PGE / DPS
- Disguised / Rokit / DPS
- Disguised / Tred / Tank
- Disguised / Scyle / Support
- Disguised / Lep / Support

### Spacestation Gaming

- Spacestation Gaming / Sugarfree / DPS
- Spacestation Gaming / Lethal / DPS
- Spacestation Gaming / Hawk / Tank
- Spacestation Gaming / Admiral / Support
- Spacestation Gaming / UltraViolet / Support

### Team Liquid

- Team Liquid / TR33 / DPS
- Team Liquid / zeruhh / DPS
- Team Liquid / Infekted / Tank
- Team Liquid / Coluge / Tank
- Team Liquid / Vega / Support
- Team Liquid / Escanor / Support

### LuneX Gaming

- LuneX Gaming / xomba / DPS
- LuneX Gaming / xten / DPS
- LuneX Gaming / Zeb / Tank
- LuneX Gaming / cartifan22 / Tank
- LuneX Gaming / zzz / Support
- LuneX Gaming / NenWhy / Support

### Extinction

- Extinction / pdk / DPS
- Extinction / Ryan / DPS
- Extinction / sniper / Tank
- Extinction / Gorilla / Support
- Extinction / Grapes / Support
- Extinction / scuffed / Support

## Structured Records

```json
[
  { "team_name": "Dallas Fuel", "player_id": "Kronik", "position": "DPS" },
  { "team_name": "Dallas Fuel", "player_id": "SeonJun", "position": "DPS" },
  { "team_name": "Dallas Fuel", "player_id": "Kellan", "position": "Tank" },
  { "team_name": "Dallas Fuel", "player_id": "Cjay", "position": "Support" },
  { "team_name": "Dallas Fuel", "player_id": "Lukemino", "position": "Support" },

  { "team_name": "Disguised", "player_id": "PGE", "position": "DPS" },
  { "team_name": "Disguised", "player_id": "Rokit", "position": "DPS" },
  { "team_name": "Disguised", "player_id": "Tred", "position": "Tank" },
  { "team_name": "Disguised", "player_id": "Scyle", "position": "Support" },
  { "team_name": "Disguised", "player_id": "Lep", "position": "Support" },

  { "team_name": "Spacestation Gaming", "player_id": "Sugarfree", "position": "DPS" },
  { "team_name": "Spacestation Gaming", "player_id": "Lethal", "position": "DPS" },
  { "team_name": "Spacestation Gaming", "player_id": "Hawk", "position": "Tank" },
  { "team_name": "Spacestation Gaming", "player_id": "Admiral", "position": "Support" },
  { "team_name": "Spacestation Gaming", "player_id": "UltraViolet", "position": "Support" },

  { "team_name": "Team Liquid", "player_id": "TR33", "position": "DPS" },
  { "team_name": "Team Liquid", "player_id": "zeruhh", "position": "DPS" },
  { "team_name": "Team Liquid", "player_id": "Infekted", "position": "Tank" },
  { "team_name": "Team Liquid", "player_id": "Coluge", "position": "Tank" },
  { "team_name": "Team Liquid", "player_id": "Vega", "position": "Support" },
  { "team_name": "Team Liquid", "player_id": "Escanor", "position": "Support" },

  { "team_name": "LuneX Gaming", "player_id": "xomba", "position": "DPS" },
  { "team_name": "LuneX Gaming", "player_id": "xten", "position": "DPS" },
  { "team_name": "LuneX Gaming", "player_id": "Zeb", "position": "Tank" },
  { "team_name": "LuneX Gaming", "player_id": "cartifan22", "position": "Tank" },
  { "team_name": "LuneX Gaming", "player_id": "zzz", "position": "Support" },
  { "team_name": "LuneX Gaming", "player_id": "NenWhy", "position": "Support" },

  { "team_name": "Extinction", "player_id": "pdk", "position": "DPS" },
  { "team_name": "Extinction", "player_id": "Ryan", "position": "DPS" },
  { "team_name": "Extinction", "player_id": "sniper", "position": "Tank" },
  { "team_name": "Extinction", "player_id": "Gorilla", "position": "Support" },
  { "team_name": "Extinction", "player_id": "Grapes", "position": "Support" },
  { "team_name": "Extinction", "player_id": "scuffed", "position": "Support" }
]
```

## Notes

- This file is prepared as the NA equivalent of the Korea, Japan, and EMEA roster baselines.
- Disguised DNP players Reyzr and Raikker are excluded from the simplified records.
- Spacestation Gaming DNP players scissors and RhynO are excluded from the simplified records.
- LuneX Gaming DNP player TAP is excluded from the simplified records.
- Team Liquid player Rupal is excluded because Liquipedia notes that he was removed before Stage 1 play.
- Extinction signed the roster of Gorilla's Disciples before Stage 1 play; this file uses the final Stage 1 participant name.
