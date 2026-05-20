# OWCS China 2026 Team Rosters

## Scope

This file stores the 2026 Stage 1 roster baseline for OWCS China Stage 1.

## Field Rule

Each record uses only:

- team_name
- player_id
- position

Real names are intentionally excluded.

## Source Rule

- Primary event participant source: Liquipedia OWCS 2026 China Stage 1.
- Roster cross-check source: OWtics 2026 OWCS China Stage 1 tournament page.
- Player-page role sources were used where the event/tournament page did not clearly expose a role.
- Staff, managers, coaches, and explicit DNP-only entries are excluded from the structured records.
- If a role could not be confidently resolved from the available snippets, `Unknown` is used.

## Team Rosters

### Weibo Gaming

- Weibo Gaming / Leave / DPS
- Weibo Gaming / shy / DPS
- Weibo Gaming / Guxue / Tank
- Weibo Gaming / Sunzo / Tank
- Weibo Gaming / LeeSooMin / Support
- Weibo Gaming / MAKA / Support

### JD Gaming

- JD Gaming / Pineapple / DPS
- JD Gaming / Kaneki / DPS
- JD Gaming / Belosrea / Tank
- JD Gaming / Mewtwo / Support
- JD Gaming / Mmonk / Support

### All Gamers

- All Gamers / Alphari / DPS
- All Gamers / Ezhan / DPS
- All Gamers / Insane / DPS
- All Gamers / LiGe / Tank
- All Gamers / Mag / Tank
- All Gamers / Lengsa / Support
- All Gamers / Recall / Support

### Milk Tea

- Milk Tea / Taimouren / DPS
- Milk Tea / Eileen / DPS
- Milk Tea / feiyang / Tank
- Milk Tea / Hypnos / Support
- Milk Tea / TCC / Support
- Milk Tea / Diya / Flex

### Homie E

- Homie E / Lilko / DPS
- Homie E / Fari / DPS
- Homie E / 9TRIBEZ / Tank
- Homie E / Tiya / Tank
- Homie E / Remedy / Support
- Homie E / Unkn0w / Support

### DEG

- DEG / Limbo / Unknown
- DEG / SkyShow / DPS
- DEG / Wangming / DPS
- DEG / HUYOOuO / Unknown
- DEG / Kano / Unknown
- DEG / Saya / DPS
- DEG / SINCE / Unknown

### Solus Victorem

- Solus Victorem / BABAYAGA / DPS
- Solus Victorem / Littlemoon / Unknown
- Solus Victorem / prot3ct / Tank
- Solus Victorem / A1WAYS / Support
- Solus Victorem / Noy / Support
- Solus Victorem / GhostShadow / Unknown

### Naive Piggy

- Naive Piggy / Wh4le / DPS
- Naive Piggy / LateYoung / Tank
- Naive Piggy / JAYA / Tank
- Naive Piggy / Coldj / Unknown
- Naive Piggy / Sara / Support
- Naive Piggy / Crush / Unknown
- Naive Piggy / JQK / Unknown

## Structured Records

```json
[
  { "team_name": "Weibo Gaming", "player_id": "Leave", "position": "DPS" },
  { "team_name": "Weibo Gaming", "player_id": "shy", "position": "DPS" },
  { "team_name": "Weibo Gaming", "player_id": "Guxue", "position": "Tank" },
  { "team_name": "Weibo Gaming", "player_id": "Sunzo", "position": "Tank" },
  { "team_name": "Weibo Gaming", "player_id": "LeeSooMin", "position": "Support" },
  { "team_name": "Weibo Gaming", "player_id": "MAKA", "position": "Support" },

  { "team_name": "JD Gaming", "player_id": "Pineapple", "position": "DPS" },
  { "team_name": "JD Gaming", "player_id": "Kaneki", "position": "DPS" },
  { "team_name": "JD Gaming", "player_id": "Belosrea", "position": "Tank" },
  { "team_name": "JD Gaming", "player_id": "Mewtwo", "position": "Support" },
  { "team_name": "JD Gaming", "player_id": "Mmonk", "position": "Support" },

  { "team_name": "All Gamers", "player_id": "Alphari", "position": "DPS" },
  { "team_name": "All Gamers", "player_id": "Ezhan", "position": "DPS" },
  { "team_name": "All Gamers", "player_id": "Insane", "position": "DPS" },
  { "team_name": "All Gamers", "player_id": "LiGe", "position": "Tank" },
  { "team_name": "All Gamers", "player_id": "Mag", "position": "Tank" },
  { "team_name": "All Gamers", "player_id": "Lengsa", "position": "Support" },
  { "team_name": "All Gamers", "player_id": "Recall", "position": "Support" },

  { "team_name": "Milk Tea", "player_id": "Taimouren", "position": "DPS" },
  { "team_name": "Milk Tea", "player_id": "Eileen", "position": "DPS" },
  { "team_name": "Milk Tea", "player_id": "feiyang", "position": "Tank" },
  { "team_name": "Milk Tea", "player_id": "Hypnos", "position": "Support" },
  { "team_name": "Milk Tea", "player_id": "TCC", "position": "Support" },
  { "team_name": "Milk Tea", "player_id": "Diya", "position": "Flex" },

  { "team_name": "Homie E", "player_id": "Lilko", "position": "DPS" },
  { "team_name": "Homie E", "player_id": "Fari", "position": "DPS" },
  { "team_name": "Homie E", "player_id": "9TRIBEZ", "position": "Tank" },
  { "team_name": "Homie E", "player_id": "Tiya", "position": "Tank" },
  { "team_name": "Homie E", "player_id": "Remedy", "position": "Support" },
  { "team_name": "Homie E", "player_id": "Unkn0w", "position": "Support" },

  { "team_name": "DEG", "player_id": "Limbo", "position": "Unknown" },
  { "team_name": "DEG", "player_id": "SkyShow", "position": "DPS" },
  { "team_name": "DEG", "player_id": "Wangming", "position": "DPS" },
  { "team_name": "DEG", "player_id": "HUYOOuO", "position": "Unknown" },
  { "team_name": "DEG", "player_id": "Kano", "position": "Unknown" },
  { "team_name": "DEG", "player_id": "Saya", "position": "DPS" },
  { "team_name": "DEG", "player_id": "SINCE", "position": "Unknown" },

  { "team_name": "Solus Victorem", "player_id": "BABAYAGA", "position": "DPS" },
  { "team_name": "Solus Victorem", "player_id": "Littlemoon", "position": "Unknown" },
  { "team_name": "Solus Victorem", "player_id": "prot3ct", "position": "Tank" },
  { "team_name": "Solus Victorem", "player_id": "A1WAYS", "position": "Support" },
  { "team_name": "Solus Victorem", "player_id": "Noy", "position": "Support" },
  { "team_name": "Solus Victorem", "player_id": "GhostShadow", "position": "Unknown" },

  { "team_name": "Naive Piggy", "player_id": "Wh4le", "position": "DPS" },
  { "team_name": "Naive Piggy", "player_id": "LateYoung", "position": "Tank" },
  { "team_name": "Naive Piggy", "player_id": "JAYA", "position": "Tank" },
  { "team_name": "Naive Piggy", "player_id": "Coldj", "position": "Unknown" },
  { "team_name": "Naive Piggy", "player_id": "Sara", "position": "Support" },
  { "team_name": "Naive Piggy", "player_id": "Crush", "position": "Unknown" },
  { "team_name": "Naive Piggy", "player_id": "JQK", "position": "Unknown" }
]
```

## Notes

- `All Gamers Global` in third-party match listings is normalized to `All Gamers`.
- `DEGDEG`, `DD`, and `DEG` are normalized to `DEG`.
- `WBG`, `JDG`, `AG`, `AGG`, `MT`, `HE`, `SV`, and `NP` are abbreviations used by source pages; this file stores canonical full names.
- Some DEG, Solus Victorem, and Naive Piggy role fields remain `Unknown` until player stat screenshots or a stronger role source confirms them.
