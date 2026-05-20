from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "KOREA_WITH_ASIA_MATCH_REVIEW_CSV_FIXED"

KOREA_TEAMS = {
    "Crazy Raccoon",
    "T1",
    "Team Falcons",
    "ZETA DIVISION",
}

STAT_KEYS = ("E", "A", "D", "DMG", "H", "MIT")


def slugify(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").lower()
    return slug or "match"


def parse_int(value: str) -> int | None:
    cleaned = value.replace(",", "").strip()
    if not re.fullmatch(r"\d+", cleaned):
        return None
    return int(cleaned)


def parse_elapsed_to_minutes(value: str) -> float | None:
    match = re.fullmatch(r"(\d+):(\d{1,2})", value.strip())
    if not match:
        return None
    seconds = int(match.group(2))
    if seconds >= 60:
        return None
    return int(match.group(1)) + seconds / 60


def event_from_path(path: Path) -> str | None:
    if path.name.startswith("OWCS_KOREA_2026_"):
        return "Korea Stage"
    if path.name.startswith("OWCS_ASIA_2026_"):
        return "Asia Stage"
    return None


def phase_from_path(path: Path, text: str) -> str:
    haystack = f"{path.name}\n{text[:1200]}".lower()
    if "asia_2026_group_stage" in haystack or "group stage" in haystack:
        return "Group Stage"
    if "playoff" in haystack or "grand final" in haystack or "bracket" in haystack:
        return "Playoff"
    if "lcq" in haystack:
        return "LCQ"
    if "seeding" in haystack:
        return "Seeding Decider"
    return "Regular Season"


def match_label(path: Path, text: str) -> str:
    stem = path.stem
    stem = re.sub(r"^OWCS_(KOREA|ASIA)_2026_", "", stem)
    stem = re.sub(r"_STATS_REVIEW$", "", stem)
    label = stem.replace("_", " ").title()
    label = re.sub(r"\bDay(\d+)\b", r"Day \1", label)
    label = re.sub(r"\bMatch(\d+)\b", r"Match \1", label)
    return label


def match_id(event: str, path: Path) -> str:
    event_prefix = "korea" if event == "Korea Stage" else "asia"
    stem = path.stem.lower()
    stem = re.sub(r"^owcs_(korea|asia)_2026_", "", stem)
    stem = re.sub(r"_stats_review$", "", stem)
    return slugify(f"{event_prefix}_{stem}")


def parse_review_file(path: Path) -> list[dict[str, object]]:
    event = event_from_path(path)
    if event is None:
        return []

    text = path.read_text(encoding="utf-8")
    phase = phase_from_path(path, text)
    label = match_label(path, text)
    mid = match_id(event, path)

    rows: list[dict[str, object]] = []
    current_game = 0
    current_map = ""
    current_elapsed = ""
    current_minutes: float | None = None
    current_source = ""
    current_team: str | None = None
    game_row_counter = 0
    in_table = False

    for line in text.splitlines():
        stripped = line.strip()

        game_match = re.match(r"## Game (\d+)", stripped)
        if game_match:
            current_game = int(game_match.group(1))
            current_map = ""
            current_elapsed = ""
            current_minutes = None
            current_source = ""
            current_team = None
            game_row_counter = 0
            in_table = False
            continue

        map_match = re.match(r"- Map: `([^`]+)`", stripped)
        if map_match:
            current_map = map_match.group(1).strip()
            continue

        elapsed_match = re.match(r"- Elapsed time: `([^`]+)`", stripped)
        if elapsed_match:
            current_elapsed = elapsed_match.group(1).strip()
            current_minutes = parse_elapsed_to_minutes(current_elapsed)
            continue

        source_match = re.match(r"- Source screenshot: `([^`]+)`", stripped)
        if source_match:
            current_source = source_match.group(1).strip()
            continue

        team_match = re.match(r"### (.+)", stripped)
        if team_match:
            current_team = team_match.group(1).strip()
            in_table = False
            continue

        if stripped.startswith("| Player | Role |"):
            in_table = current_team is not None and current_game > 0 and current_minutes is not None
            continue

        if in_table and re.match(r"^\|\s*:?-{3,}", stripped):
            continue

        if in_table and stripped.startswith("|"):
            cols = [col.strip() for col in stripped.strip("|").split("|")]
            if len(cols) != 8 or current_team is None or current_minutes is None:
                continue
            player, role, e, a, d, dmg, healing, mit = cols
            parsed = [parse_int(value) for value in (e, a, d, dmg, healing, mit)]
            if any(value is None for value in parsed):
                continue

            game_row_counter += 1
            rows.append(
                {
                    "Event": event,
                    "MatchId": mid,
                    "Match": label,
                    "Phase": phase,
                    "Game": current_game,
                    "Source": current_source,
                    "Map": current_map,
                    "Elapsed": current_elapsed,
                    "Minutes": round(current_minutes, 4),
                    "Team": current_team,
                    "Player": player,
                    "Role": role,
                    "Row": game_row_counter,
                    "E": parsed[0],
                    "A": parsed[1],
                    "D": parsed[2],
                    "DMG": parsed[3],
                    "H": parsed[4],
                    "MIT": parsed[5],
                }
            )
            continue

        if in_table and not stripped.startswith("|"):
            in_table = False

    return rows


def load_rows() -> list[dict[str, object]]:
    paths = sorted(ROOT.glob("OWCS_KOREA_2026_*_STATS_REVIEW.md")) + sorted(ROOT.glob("OWCS_ASIA_2026_*_STATS_REVIEW.md"))
    rows: list[dict[str, object]] = []
    for path in paths:
        match_rows = parse_review_file(path)
        if any(str(row["Team"]) in KOREA_TEAMS for row in match_rows):
            rows.extend(match_rows)
    rows.sort(key=lambda row: (str(row["Event"]), str(row["MatchId"]), int(row["Game"]), int(row["Row"])))
    return rows


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def clear_csvs(path: Path) -> None:
    if path.exists():
        for csv_path in path.rglob("*.csv"):
            csv_path.unlink()


def collapse_repeated_context(rows: list[dict[str, object]], fields: tuple[str, ...]) -> list[dict[str, object]]:
    collapsed: list[dict[str, object]] = []
    seen_games: set[tuple[object, object, object]] = set()
    for row in rows:
        output = dict(row)
        game_key = (row["Event"], row["MatchId"], row["Game"])
        if game_key in seen_games:
            for field in fields:
                output[field] = ""
        else:
            seen_games.add(game_key)
        collapsed.append(output)
    return collapsed


def write_readme() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "README.md").write_text(
        """# Korea With Asia Match Review CSV

Generated from Korea and Asia Stage 1 stats review markdown files.

## Review Format

- `KOREA_WITH_ASIA_review_all_matches.csv` contains full 10-player game rows for matches involving ZETA DIVISION, T1, Team Falcons, or Crazy Raccoon.
- Each `*_review.csv` file contains one match review file.
- Match/game context columns are shown only once per game, following the saved screenshot order.
- Repeated rows for the same game leave `Event` through `Minutes` blank to make visual review easier.
- Internal OCR/source/correction fields are intentionally excluded from these CSVs.
""",
        encoding="utf-8",
    )


def main() -> None:
    clear_csvs(OUTPUT_DIR)
    rows = load_rows()
    context_fields = ("Event", "MatchId", "Match", "Phase", "Game", "Source", "Map", "Elapsed", "Minutes")
    fieldnames = [
        *context_fields,
        "Team",
        "Player",
        "Role",
        "Row",
        *STAT_KEYS,
    ]

    by_match: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_match[str(row["MatchId"])].append(row)

    write_csv(
        OUTPUT_DIR / "KOREA_WITH_ASIA_review_all_matches.csv",
        collapse_repeated_context(rows, context_fields),
        fieldnames,
    )

    index_rows: list[dict[str, object]] = []
    for mid, match_rows in sorted(by_match.items()):
        match = str(match_rows[0]["Match"])
        event = str(match_rows[0]["Event"])
        phase = str(match_rows[0]["Phase"])
        output_name = f"{mid}_review.csv"
        output_path = OUTPUT_DIR / output_name
        write_csv(output_path, collapse_repeated_context(match_rows, context_fields), fieldnames)
        index_rows.append(
            {
                "MatchId": mid,
                "Event": event,
                "Match": match,
                "Phase": phase,
                "Games": len({int(row["Game"]) for row in match_rows}),
                "Teams": " vs ".join(sorted({str(row["Team"]) for row in match_rows})),
                "PlayerRows": len(match_rows),
                "CompleteGames": sum(
                    1
                    for game in {int(row["Game"]) for row in match_rows}
                    if sum(1 for row in match_rows if int(row["Game"]) == game) == 10
                ),
                "ReviewCsv": output_name,
            }
        )

    write_csv(
        OUTPUT_DIR / "index.csv",
        index_rows,
        ["MatchId", "Event", "Match", "Phase", "Games", "Teams", "PlayerRows", "CompleteGames", "ReviewCsv"],
    )
    write_readme()
    print(f"matches={len(index_rows)}")
    print(f"player_rows={len(rows)}")
    print(f"output={OUTPUT_DIR.name}")


if __name__ == "__main__":
    main()
