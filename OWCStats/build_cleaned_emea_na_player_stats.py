from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STAT_KEYS = ("E", "A", "D", "DMG", "H", "MIT")
REOCR_INPUTS = {
    "NA": ROOT / "NA_PLAYER_STATS_REOCR.csv",
    "EMEA": ROOT / "EMEA_PLAYER_STATS_REOCR.csv",
}
OUTPUT_CSV = ROOT / "EMEA_NA_PLAYER_STATS_CLEANED.csv"
OUTPUT_REPORT = ROOT / "EMEA_NA_PLAYER_STATS_CLEANED_REPORT.md"
ELAPSED_REOCR_PATH = ROOT / "EMEA_NA_PLAYER_STATS_ELAPSED_REOCR.csv"
MANUAL_OVERRIDES = {
    (
        "EMEA",
        "OWCS_EMEA_2026_WEEK1_DAY2_MATCH3_STATS_REVIEW.md",
        2,
        "Al Qadsiah",
        "Galaa",
        2,
    ): {"E": 12, "A": 18, "D": 3, "DMG": 5240, "H": 12549, "MIT": 558},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Team Liquid",
        "Escanor",
        1,
    ): {"E": 11, "A": 15, "D": 0, "DMG": 1984, "H": 7702, "MIT": 0},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Team Liquid",
        "Infekted",
        2,
    ): {"E": 12, "A": 0, "D": 0, "DMG": 7313, "H": 1707, "MIT": 5816},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Team Liquid",
        "TR33",
        3,
    ): {"E": 12, "A": 9, "D": 1, "DMG": 5063, "H": 38, "MIT": 0},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Team Liquid",
        "Vega",
        4,
    ): {"E": 12, "A": 11, "D": 1, "DMG": 4707, "H": 3406, "MIT": 78},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Team Liquid",
        "zeruhh",
        5,
    ): {"E": 12, "A": 0, "D": 0, "DMG": 6240, "H": 0, "MIT": 0},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Extinction",
        "Grapes",
        6,
    ): {"E": 1, "A": 1, "D": 7, "DMG": 2904, "H": 2719, "MIT": 119},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Extinction",
        "pdk",
        7,
    ): {"E": 1, "A": 0, "D": 6, "DMG": 5628, "H": 0, "MIT": 39},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Extinction",
        "Ryan",
        8,
    ): {"E": 1, "A": 0, "D": 5, "DMG": 2519, "H": 0, "MIT": 0},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Extinction",
        "scuffed",
        9,
    ): {"E": 1, "A": 1, "D": 4, "DMG": 2094, "H": 5680, "MIT": 0},
    (
        "NA",
        "OWCS_NA_2026_WEEK1_DAY1_MATCH3_STATS_REVIEW.md",
        2,
        "Extinction",
        "sniper",
        10,
    ): {"E": 1, "A": 0, "D": 4, "DMG": 5035, "H": 1183, "MIT": 4640},
}
MANUAL_ELAPSED_OVERRIDES = {
    ("NA", "Week 1 Day 1 Match 3 Game 2.png"): "6:24",
}


def parse_int(value: str | None) -> int | None:
    if value is None:
        return None
    text = str(value).strip().replace(",", "")
    if not text:
        return None
    return int(text)


def plausible(stat: str, value: int | None) -> bool:
    if value is None:
        return False
    if stat in {"E", "A"}:
        return 0 <= value <= 80
    if stat == "D":
        return 0 <= value <= 35
    return 0 <= value <= 100_000


def valid_elapsed(value: str | None) -> bool:
    if value is None:
        return False
    parts = str(value).strip().split(":")
    return len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit() and int(parts[1]) < 60


def load_elapsed_overrides() -> dict[tuple[str, str], str]:
    overrides = dict(MANUAL_ELAPSED_OVERRIDES)
    if not ELAPSED_REOCR_PATH.exists():
        return overrides
    with ELAPSED_REOCR_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            elapsed = row.get("reocr_elapsed", "")
            if valid_elapsed(elapsed):
                overrides[(row["region"], row["source"])] = elapsed
    return overrides


def row_needs_reocr(current: dict[str, int]) -> tuple[bool, str]:
    if any(not plausible(stat, current[stat]) for stat in ("E", "A", "D")):
        return True, "impossible_count"
    if all(current[stat] == 0 for stat in STAT_KEYS):
        return True, "all_zero"
    return False, "kept_current"


def load_reocr_rows() -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str, str, str, str], dict[str, object]] = {}
    elapsed_overrides = load_elapsed_overrides()

    for region, path in REOCR_INPUTS.items():
        if not path.exists():
            raise FileNotFoundError(path)
        with path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                key = (
                    row["region"],
                    row["review_file"],
                    row["game"],
                    row["team"],
                    row["player"],
                    row["row"],
                )
                entry = grouped.setdefault(
                    key,
                    {
                        "Region": row["region"],
                        "ReviewFile": row["review_file"],
                        "Game": int(row["game"]),
                        "Source": row["source"],
                        "Map": row["map"],
                        "Elapsed": row["elapsed"],
                        "Team": row["team"],
                        "Player": row["player"],
                        "Role": row["role"],
                        "Row": int(row["row"]),
                        "current": {},
                        "reocr": {},
                        "confidence": {},
                        "status": {},
                    },
                )
                elapsed_key = (row["region"], row["source"])
                if elapsed_key in elapsed_overrides:
                    entry["Elapsed"] = elapsed_overrides[elapsed_key]
                stat = row["stat"]
                entry["current"][stat] = parse_int(row["current_md"])
                entry["reocr"][stat] = parse_int(row["reocr"])
                entry["confidence"][stat] = parse_int(row["confidence"]) or 0
                entry["status"][stat] = row["status"]

    cleaned: list[dict[str, object]] = []
    for entry in grouped.values():
        current = {stat: int(entry["current"].get(stat) or 0) for stat in STAT_KEYS}
        reocr = {stat: entry["reocr"].get(stat) for stat in STAT_KEYS}
        confidence = {stat: int(entry["confidence"].get(stat) or 0) for stat in STAT_KEYS}
        needs_reocr, reason = row_needs_reocr(current)
        override_key = (
            str(entry["Region"]),
            str(entry["ReviewFile"]),
            int(entry["Game"]),
            str(entry["Team"]),
            str(entry["Player"]),
            int(entry["Row"]),
        )

        chosen: dict[str, int] = {}
        replacements = 0
        unresolved: list[str] = []
        if override_key in MANUAL_OVERRIDES:
            chosen = dict(MANUAL_OVERRIDES[override_key])
            replacements = sum(1 for stat in STAT_KEYS if chosen[stat] != current[stat])
            needs_reocr = True
            reason = "manual_image_review"
        else:
            for stat in STAT_KEYS:
                use_reocr = (
                    needs_reocr
                    and plausible(stat, reocr[stat])
                    and (confidence[stat] >= 50 or current[stat] == 0)
                )
                if use_reocr:
                    chosen[stat] = int(reocr[stat])
                    if chosen[stat] != current[stat]:
                        replacements += 1
                else:
                    chosen[stat] = current[stat]

        for stat in STAT_KEYS:
            if not plausible(stat, chosen[stat]):
                unresolved.append(stat)

        cleaned.append(
            {
                "Region": entry["Region"],
                "ReviewFile": entry["ReviewFile"],
                "Game": entry["Game"],
                "Source": entry["Source"],
                "Map": entry["Map"],
                "Elapsed": entry["Elapsed"],
                "Team": entry["Team"],
                "Player": entry["Player"],
                "Role": entry["Role"],
                "Row": entry["Row"],
                "CleanReason": reason,
                "NeedsReOCR": "yes" if needs_reocr else "no",
                "ReplacedCells": replacements,
                "UnresolvedStats": ";".join(unresolved),
                **chosen,
            }
        )

    return sorted(
        cleaned,
        key=lambda item: (
            str(item["Region"]),
            str(item["ReviewFile"]),
            int(item["Game"]),
            int(item["Row"]),
        ),
    )


def write_outputs(rows: list[dict[str, object]]) -> None:
    headers = [
        "Region",
        "ReviewFile",
        "Game",
        "Source",
        "Map",
        "Elapsed",
        "Team",
        "Player",
        "Role",
        "Row",
        "CleanReason",
        "NeedsReOCR",
        "ReplacedCells",
        "UnresolvedStats",
        *STAT_KEYS,
    ]
    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

    by_region: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_region[str(row["Region"])].append(row)

    report = [
        "# EMEA/NA Player Stats Cleaned Dataset",
        "",
        "This dataset keeps existing markdown values unless a player row is clearly contaminated by impossible count values or an all-zero extraction. In those rows, plausible re-OCR cells are applied and unresolved cells are retained only when still plausible.",
        "",
        "| Region | Player rows | Rows cleaned | Cells replaced | Rows unresolved |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for region in sorted(by_region):
        region_rows = by_region[region]
        report.append(
            "| {region} | {rows} | {cleaned} | {cells} | {unresolved} |".format(
                region=region,
                rows=len(region_rows),
                cleaned=sum(1 for row in region_rows if row["NeedsReOCR"] == "yes"),
                cells=sum(int(row["ReplacedCells"]) for row in region_rows),
                unresolved=sum(1 for row in region_rows if row["UnresolvedStats"]),
            )
        )

    report.extend(
        [
            "",
            "## Cleaned Rows",
            "",
            "| Region | Review | Game | Team | Player | Reason | Replaced | Unresolved | Source |",
            "| --- | --- | ---: | --- | --- | --- | ---: | --- | --- |",
        ]
    )
    for row in rows:
        if row["NeedsReOCR"] != "yes" and not row["UnresolvedStats"]:
            continue
        report.append(
            "| {Region} | {ReviewFile} | {Game} | {Team} | {Player} | {CleanReason} | {ReplacedCells} | {UnresolvedStats} | {Source} |".format(
                **row
            )
        )

    OUTPUT_REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")


def main() -> None:
    rows = load_reocr_rows()
    write_outputs(rows)
    print(f"wrote {OUTPUT_CSV.name} and {OUTPUT_REPORT.name}")


if __name__ == "__main__":
    main()
