from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
INPUT_CSV = ROOT / "EMEA_NA_PLAYER_STATS_CLEANED.csv"
OUTPUT_DIR = ROOT / "EMEA_NA_MATCH_REVIEW_CSV"
EMEA_REVIEW_OUTPUT_DIR = ROOT / "EMEA_MATCH_REVIEW_CSV"
NA_REVIEW_OUTPUT_DIR = ROOT / "NA_MATCH_REVIEW_CSV"
STAT_KEYS = ("E", "A", "D", "DMG", "H", "MIT")
RATE_KEYS = ("E/10", "A/10", "D/10", "DMG/10", "H/10", "MIT/10")


def parse_int(value: str | None) -> int:
    text = (value or "").replace(",", "").strip()
    return int(text) if text else 0


def parse_minutes(value: str | None) -> float:
    text = (value or "").strip()
    match = re.fullmatch(r"(\d+):(\d{1,2})", text)
    if not match:
        return 0.0
    seconds = int(match.group(2))
    if seconds >= 60:
        return 0.0
    return int(match.group(1)) + seconds / 60.0


def infer_phase(review_file: str) -> str:
    text = review_file.replace("_", " ")
    week_match = re.search(r"WEEK\s*(\d+)", text, re.IGNORECASE)
    if week_match:
        return f"Week {int(week_match.group(1))}"
    if re.search(r"PLAYOFF|PLAY OFF", text, re.IGNORECASE):
        return "Playoff"
    return "Other"


def match_label(review_file: str) -> str:
    label = review_file
    label = re.sub(r"^OWCS_(EMEA|NA)_2026_", "", label)
    label = re.sub(r"_STATS_REVIEW\.md$", "", label)
    label = label.replace("_", " ").title()
    label = re.sub(r"\bWeek(\d+)\b", r"Week \1", label)
    label = re.sub(r"\bDay(\d+)\b", r"Day \1", label)
    label = re.sub(r"\bMatch(\d+)\b", r"Match \1", label)
    return label


def slugify(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").lower()
    return slug or "match"


def add_rates(row: dict[str, object], minutes: float) -> None:
    for stat in STAT_KEYS:
        row[stat] = int(row.get(stat, 0) or 0)
    row["Minutes"] = round(minutes, 4)
    for stat, rate_key in zip(STAT_KEYS, RATE_KEYS):
        row[rate_key] = round(int(row[stat]) / minutes * 10, 4) if minutes > 0 else 0.0
    deaths = int(row["D"])
    row["E/D"] = round(int(row["E"]) / deaths, 4) if deaths else 0.0


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def clear_csvs(path: Path) -> None:
    if path.exists():
        for old_csv in path.rglob("*.csv"):
            old_csv.unlink()


def load_rows() -> list[dict[str, object]]:
    if not INPUT_CSV.exists():
        raise FileNotFoundError(INPUT_CSV)

    rows: list[dict[str, object]] = []
    with INPUT_CSV.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for record in reader:
            minutes = parse_minutes(record.get("Elapsed"))
            review_file = str(record["ReviewFile"])
            match_id = slugify(f"{record['Region']}_{review_file.removesuffix('_STATS_REVIEW.md')}")
            row: dict[str, object] = {
                "Region": record["Region"],
                "MatchId": match_id,
                "Match": match_label(review_file),
                "Phase": infer_phase(review_file),
                "ReviewFile": review_file,
                "Game": parse_int(record.get("Game")),
                "Source": record.get("Source", ""),
                "Map": record.get("Map", ""),
                "Elapsed": record.get("Elapsed", ""),
                "Team": record.get("Team", ""),
                "Player": record.get("Player", ""),
                "Role": record.get("Role", ""),
                "Row": parse_int(record.get("Row")),
                "CleanReason": record.get("CleanReason", ""),
                "NeedsReOCR": record.get("NeedsReOCR", ""),
                "ReplacedCells": parse_int(record.get("ReplacedCells")),
                "UnresolvedStats": record.get("UnresolvedStats", ""),
            }
            for stat in STAT_KEYS:
                row[stat] = parse_int(record.get(stat))
            add_rates(row, minutes)
            rows.append(row)
    rows.sort(key=lambda item: (str(item["Region"]), str(item["Match"]), int(item["Game"]), int(item["Row"])))
    return rows


def aggregate_match_wide(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    game_numbers = sorted({int(row["Game"]) for row in rows})
    grouped: dict[tuple[str, str, str], dict[str, object]] = {}

    for row in rows:
        key = (str(row["Team"]), str(row["Player"]).lower(), str(row["Role"]))
        entry = grouped.setdefault(
            key,
            {
                "Team": row["Team"],
                "Player": row["Player"],
                "Role": row["Role"],
                "Games": 0,
                "Minutes": 0.0,
                **{stat: 0 for stat in STAT_KEYS},
            },
        )
        entry["Games"] = int(entry["Games"]) + 1
        entry["Minutes"] = float(entry["Minutes"]) + float(row["Minutes"])
        for stat in STAT_KEYS:
            entry[stat] = int(entry[stat]) + int(row[stat])
        game = int(row["Game"])
        entry[f"G{game}_Map"] = row["Map"]
        entry[f"G{game}_Elapsed"] = row["Elapsed"]
        for stat in STAT_KEYS:
            entry[f"G{game}_{stat}"] = row[stat]

    output = list(grouped.values())
    for entry in output:
        add_rates(entry, float(entry["Minutes"]))
    output.sort(key=lambda item: (str(item["Team"]), str(item["Role"]), str(item["Player"]).lower()))
    return output


def aggregate_team_game(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[int, str], dict[str, object]] = defaultdict(
        lambda: {
            "Game": 0,
            "Source": "",
            "Map": "",
            "Elapsed": "",
            "Team": "",
            "Players": 0,
            "Minutes": 0.0,
            **{stat: 0 for stat in STAT_KEYS},
        }
    )
    for row in rows:
        key = (int(row["Game"]), str(row["Team"]))
        entry = grouped[key]
        entry["Game"] = row["Game"]
        entry["Source"] = row["Source"]
        entry["Map"] = row["Map"]
        entry["Elapsed"] = row["Elapsed"]
        entry["Team"] = row["Team"]
        entry["Players"] = int(entry["Players"]) + 1
        entry["Minutes"] = float(entry["Minutes"]) + float(row["Minutes"])
        for stat in STAT_KEYS:
            entry[stat] = int(entry[stat]) + int(row[stat])

    output = list(grouped.values())
    for entry in output:
        player_minutes = float(entry["Minutes"])
        team_minutes = player_minutes / max(int(entry["Players"]), 1)
        add_rates(entry, team_minutes)
        entry["PlayerMinutes"] = round(player_minutes, 4)
    output.sort(key=lambda item: (int(item["Game"]), str(item["Team"])))
    return output


def collapse_repeated_review_context(
    rows: list[dict[str, object]], context_fields: tuple[str, ...]
) -> list[dict[str, object]]:
    collapsed: list[dict[str, object]] = []
    seen_games: set[tuple[object, object, object]] = set()
    for row in rows:
        output = dict(row)
        game_key = (row["ReviewFile"], row["Game"], row["Source"])
        if game_key in seen_games:
            for field in context_fields:
                output[field] = ""
        else:
            seen_games.add(game_key)
        collapsed.append(output)
    return collapsed


def write_region_review_csvs(rows: list[dict[str, object]], region: str, output_dir: Path) -> None:
    clear_csvs(output_dir)
    region_rows = [row for row in rows if row["Region"] == region]
    by_match: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in region_rows:
        by_match[str(row["MatchId"])].append(row)

    review_context_fields = (
        "Region",
        "MatchId",
        "Match",
        "Phase",
        "ReviewFile",
        "Game",
        "Source",
        "Map",
        "Elapsed",
        "Minutes",
    )
    review_fields = [
        *review_context_fields,
        "Team",
        "Player",
        "Role",
        "Row",
        *STAT_KEYS,
        "CleanReason",
        "NeedsReOCR",
        "ReplacedCells",
        "UnresolvedStats",
    ]

    index_rows: list[dict[str, object]] = []
    write_csv(
        output_dir / f"{region}_review_all_matches.csv",
        collapse_repeated_review_context(region_rows, review_context_fields),
        review_fields,
    )

    for match_id, match_rows in sorted(by_match.items()):
        match = str(match_rows[0]["Match"])
        path = output_dir / f"{slugify(match)}_review.csv"
        write_csv(path, collapse_repeated_review_context(match_rows, review_context_fields), review_fields)
        index_rows.append(
            {
                "MatchId": match_id,
                "Match": match,
                "Phase": match_rows[0]["Phase"],
                "ReviewFile": match_rows[0]["ReviewFile"],
                "Games": len({int(row["Game"]) for row in match_rows}),
                "Teams": " vs ".join(sorted({str(row["Team"]) for row in match_rows})),
                "PlayerRows": len(match_rows),
                "CleanedRows": sum(1 for row in match_rows if row["CleanReason"] != "kept_current"),
                "ReviewCsv": path.relative_to(output_dir).as_posix(),
            }
        )

    write_csv(
        output_dir / "index.csv",
        index_rows,
        ["MatchId", "Match", "Phase", "ReviewFile", "Games", "Teams", "PlayerRows", "CleanedRows", "ReviewCsv"],
    )


def write_review_readme(output_dir: Path, region: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "README.md").write_text(
        f"""# {region} Match Review CSV

Generated from `EMEA_NA_PLAYER_STATS_CLEANED.csv` with:

```powershell
python build_emea_na_match_review_csvs.py
```

## Review Format

- `{region}_review_all_matches.csv` contains all {region} player stat rows.
- Each `*_review.csv` file contains one {region} match.
- Match/game context columns are shown only once per game, on the first player row for that game.
- Repeated rows for the same game leave `Region` through `Minutes` blank to make visual review easier.
- `/10` rate columns are intentionally excluded; only raw stat values are included.
""",
        encoding="utf-8",
    )


def main() -> None:
    clear_csvs(OUTPUT_DIR)

    rows = load_rows()
    by_match: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_match[(str(row["Region"]), str(row["MatchId"]))].append(row)

    long_fields = [
        "Region",
        "MatchId",
        "Match",
        "Phase",
        "ReviewFile",
        "Game",
        "Source",
        "Map",
        "Elapsed",
        "Minutes",
        "Team",
        "Player",
        "Role",
        "Row",
        "CleanReason",
        "NeedsReOCR",
        "ReplacedCells",
        "UnresolvedStats",
        *STAT_KEYS,
        *RATE_KEYS,
        "E/D",
    ]
    write_csv(OUTPUT_DIR / "all_games_long.csv", rows, long_fields)

    index_rows: list[dict[str, object]] = []
    for (region, match_id), match_rows in sorted(by_match.items()):
        match = str(match_rows[0]["Match"])
        phase = str(match_rows[0]["Phase"])
        region_dir = OUTPUT_DIR / region
        stem = slugify(match)
        long_path = region_dir / f"{stem}_games_long.csv"
        wide_path = region_dir / f"{stem}_players_wide.csv"
        team_path = region_dir / f"{stem}_team_game_totals.csv"

        wide_rows = aggregate_match_wide(match_rows)
        team_rows = aggregate_team_game(match_rows)
        game_numbers = sorted({int(row["Game"]) for row in match_rows})
        wide_fields = [
            "Team",
            "Player",
            "Role",
            "Games",
            "Minutes",
            *STAT_KEYS,
            *RATE_KEYS,
            "E/D",
        ]
        for game in game_numbers:
            wide_fields.extend([f"G{game}_Map", f"G{game}_Elapsed", *(f"G{game}_{stat}" for stat in STAT_KEYS)])

        team_fields = [
            "Game",
            "Source",
            "Map",
            "Elapsed",
            "Team",
            "Players",
            "PlayerMinutes",
            "Minutes",
            *STAT_KEYS,
            *RATE_KEYS,
            "E/D",
        ]
        write_csv(long_path, match_rows, long_fields)
        write_csv(wide_path, wide_rows, wide_fields)
        write_csv(team_path, team_rows, team_fields)

        index_rows.append(
            {
                "Region": region,
                "MatchId": match_id,
                "Match": match,
                "Phase": phase,
                "ReviewFile": match_rows[0]["ReviewFile"],
                "Games": len(game_numbers),
                "Teams": " vs ".join(sorted({str(row["Team"]) for row in match_rows})),
                "PlayerRows": len(match_rows),
                "CleanedRows": sum(1 for row in match_rows if row["CleanReason"] != "kept_current"),
                "LongCsv": long_path.relative_to(OUTPUT_DIR).as_posix(),
                "PlayersWideCsv": wide_path.relative_to(OUTPUT_DIR).as_posix(),
                "TeamGameTotalsCsv": team_path.relative_to(OUTPUT_DIR).as_posix(),
            }
        )

    write_csv(
        OUTPUT_DIR / "index.csv",
        index_rows,
        [
            "Region",
            "MatchId",
            "Match",
            "Phase",
            "ReviewFile",
            "Games",
            "Teams",
            "PlayerRows",
            "CleanedRows",
            "LongCsv",
            "PlayersWideCsv",
            "TeamGameTotalsCsv",
        ],
    )
    write_region_review_csvs(rows, "EMEA", EMEA_REVIEW_OUTPUT_DIR)
    write_region_review_csvs(rows, "NA", NA_REVIEW_OUTPUT_DIR)
    write_review_readme(EMEA_REVIEW_OUTPUT_DIR, "EMEA")
    write_review_readme(NA_REVIEW_OUTPUT_DIR, "NA")
    print(f"Wrote {len(index_rows)} matches and {len(rows)} player-game rows to {OUTPUT_DIR}")
    print(f"Wrote EMEA review CSVs to {EMEA_REVIEW_OUTPUT_DIR}")
    print(f"Wrote NA review CSVs to {NA_REVIEW_OUTPUT_DIR}")


if __name__ == "__main__":
    main()
