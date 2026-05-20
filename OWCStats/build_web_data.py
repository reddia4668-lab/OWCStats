from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent
WEB_DIR = ROOT / "web_data"

STAT_FIELDS = ("e", "a", "d", "dmg", "h", "mit")
PLAYER_GAME_FIELDS = [
    "region",
    "subregion",
    "event",
    "phase",
    "match_id",
    "match",
    "game",
    "map",
    "elapsed",
    "minutes",
    "team",
    "player",
    "role",
    "row",
    *STAT_FIELDS,
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def copy_tree(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination)


def normalize_number(value: str) -> str:
    return (value or "").replace(",", "").strip()


def normalize_emea_na_row(row: dict[str, str]) -> dict[str, object]:
    region = row["Region"].strip()
    return {
        "region": region,
        "subregion": region,
        "event": f"OWCS {region} 2026 Stage 1",
        "phase": row["Phase"],
        "match_id": row["MatchId"],
        "match": row["Match"],
        "game": normalize_number(row["Game"]),
        "map": row["Map"],
        "elapsed": row["Elapsed"],
        "minutes": normalize_number(row["Minutes"]),
        "team": row["Team"],
        "player": row["Player"],
        "role": row["Role"],
        "row": normalize_number(row["Row"]),
        "e": normalize_number(row["E"]),
        "a": normalize_number(row["A"]),
        "d": normalize_number(row["D"]),
        "dmg": normalize_number(row["DMG"]),
        "h": normalize_number(row["H"]),
        "mit": normalize_number(row["MIT"]),
    }


def normalize_korea_row(row: dict[str, str]) -> dict[str, object]:
    current_region = "Asia"
    current_subregion = "Korea"
    event = "OWCS Korea 2026 Stage 1" if row["Event"] == "Korea Stage" else "OWCS Asia 2026 Stage 1"
    return {
        "region": current_region,
        "subregion": current_subregion,
        "event": event,
        "phase": row["Phase"],
        "match_id": row["MatchId"],
        "match": row["Match"],
        "game": normalize_number(row["Game"]),
        "map": row["Map"],
        "elapsed": row["Elapsed"],
        "minutes": normalize_number(row["Minutes"]),
        "team": row["Team"],
        "player": row["Player"],
        "role": row["Role"],
        "row": normalize_number(row["Row"]),
        "e": normalize_number(row["E"]),
        "a": normalize_number(row["A"]),
        "d": normalize_number(row["D"]),
        "dmg": normalize_number(row["DMG"]),
        "h": normalize_number(row["H"]),
        "mit": normalize_number(row["MIT"]),
    }


def load_korea_rows() -> list[dict[str, object]]:
    source = ROOT / "KOREA_WITH_ASIA_MATCH_REVIEW_CSV_FIXED" / "KOREA_WITH_ASIA_review_all_matches.csv"
    rows = read_csv(source)
    context: dict[str, str] = {}
    output: list[dict[str, object]] = []

    for row in rows:
        for field in ("Event", "MatchId", "Match", "Phase", "Game", "Source", "Map", "Elapsed", "Minutes"):
            if row.get(field):
                context[field] = row[field]
            else:
                row[field] = context.get(field, "")
        output.append(normalize_korea_row(row))
    return output


def load_emea_na_rows() -> list[dict[str, object]]:
    source = ROOT / "EMEA_NA_MATCH_REVIEW_CSV" / "all_games_long.csv"
    rows = read_csv(source)
    return [normalize_emea_na_row(row) for row in rows]


def build_manifest(player_rows: list[dict[str, object]]) -> dict[str, object]:
    regions = sorted({str(row["region"]) for row in player_rows})
    events = sorted({str(row["event"]) for row in player_rows})
    teams = sorted({str(row["team"]) for row in player_rows})
    players = sorted({str(row["player"]) for row in player_rows})
    return {
        "version": 1,
        "regions": regions,
        "events": events,
        "counts": {
            "player_game_rows": len(player_rows),
            "teams": len(teams),
            "players": len(players),
        },
        "files": {
            "player_game_stats": "player_game_stats.csv",
            "korea_review_csv": "review_csv/korea_with_asia",
            "emea_review_csv": "review_csv/emea",
            "na_review_csv": "review_csv/na",
        },
    }


def main() -> None:
    WEB_DIR.mkdir(parents=True, exist_ok=True)
    review_dir = WEB_DIR / "review_csv"
    review_dir.mkdir(parents=True, exist_ok=True)

    copy_tree(ROOT / "KOREA_WITH_ASIA_MATCH_REVIEW_CSV_FIXED", review_dir / "korea_with_asia")
    copy_tree(ROOT / "EMEA_MATCH_REVIEW_CSV", review_dir / "emea")
    copy_tree(ROOT / "NA_MATCH_REVIEW_CSV", review_dir / "na")

    player_rows = load_korea_rows() + load_emea_na_rows()
    player_rows.sort(
        key=lambda row: (
            str(row["region"]),
            str(row["subregion"]),
            str(row["event"]),
            str(row["match_id"]),
            int(row["game"] or 0),
            int(row["row"] or 0),
        )
    )
    write_csv(WEB_DIR / "player_game_stats.csv", player_rows, PLAYER_GAME_FIELDS)

    manifest = build_manifest(player_rows)
    (WEB_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"player_game_rows={len(player_rows)}")
    print(f"regions={','.join(manifest['regions'])}")
    print(f"output={WEB_DIR}")


if __name__ == "__main__":
    main()
