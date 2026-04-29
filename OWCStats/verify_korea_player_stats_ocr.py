from __future__ import annotations

import csv
import os
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps
import pytesseract


ROOT = Path(__file__).resolve().parent
IMAGE_DIR = ROOT / "Player Stats" / "Korea"
OUT_CSV = ROOT / "korea_player_stats_ocr_validation.csv"
OUT_MD = ROOT / "KOREA_PLAYER_STATS_OCR_VALIDATION.md"

BASE_W = 1919
BASE_H = 1079

ROW_Y_TOP = [234, 294, 354, 418, 488]
ROW_Y_BOTTOM = [630, 690, 753, 816, 879]
COL_X = {
    "E": 1168,
    "A": 1224,
    "D": 1278,
    "DMG": 1365,
    "H": 1460,
    "MIT": 1563,
}

STAT_KEYS = ["E", "A", "D", "DMG", "H", "MIT"]


@dataclass
class PlayerRow:
    section: str
    team: str
    player: str
    role: str
    stats: dict[str, int]


def parse_int(text: str) -> int | None:
    cleaned = re.sub(r"[^0-9]", "", text)
    if not cleaned:
        return None
    return int(cleaned)


def md_int(text: str) -> int:
    return int(text.replace(",", "").strip())


def image_to_review_path(image_name: str) -> Path | None:
    stem = Path(image_name).stem
    m = re.match(r"Week (\d+) Day (\d+) Match (\d+) Game (\d+)$", stem)
    if m:
        week, day, match, _game = m.groups()
        return ROOT / f"OWCS_KOREA_2026_WEEK{week}_DAY{day}_MATCH{match}_STATS_REVIEW.md"

    m = re.match(r"SD Day (\d+) Match (\d+) Game (\d+)$", stem)
    if m:
        day, match, _game = map(int, m.groups())
        global_match = {
            (1, 1): 1,
            (1, 2): 2,
            (2, 1): 3,
            (2, 2): 4,
            (3, 1): 5,
            (3, 2): 6,
        }[(day, match)]
        return ROOT / f"OWCS_KOREA_2026_SEEDING_DECIDER_MATCH{global_match}_STATS_REVIEW.md"

    m = re.match(r"LCQ Day (\d+) Match (\d+) Game (\d+)$", stem)
    if m:
        day, _match, _game = map(int, m.groups())
        return ROOT / f"OWCS_KOREA_2026_LCQ_DAY{day}_MATCH{day}_STATS_REVIEW.md"

    return None


def game_number(image_name: str) -> int | None:
    m = re.search(r"Game (\d+)$", Path(image_name).stem)
    return int(m.group(1)) if m else None


def parse_review(path: Path) -> dict[int, list[PlayerRow]]:
    sections: dict[int, list[PlayerRow]] = {}
    current_game: int | None = None
    current_team: str | None = None
    in_table = False

    for raw in path.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"## (?:Game|Screenshot) (\d+)", raw)
        if heading:
            current_game = int(heading.group(1))
            sections.setdefault(current_game, [])
            current_team = None
            in_table = False
            continue

        team_heading = re.match(r"### (.+)", raw)
        if current_game is not None and team_heading:
            label = team_heading.group(1).strip()
            if not label.lower().startswith(
                ("saved ", "roster ", "overlay ", "cross-check")
            ):
                current_team = label
                in_table = False
            continue

        if current_game is None or current_team is None:
            continue

        if raw.startswith("| Player | Role |"):
            in_table = True
            continue
        if in_table and raw.startswith("|") and set(raw.replace("|", "").replace(":", "").replace("-", "").strip()) == set():
            continue
        if in_table and raw.startswith("|"):
            cells = [c.strip() for c in raw.strip().strip("|").split("|")]
            if len(cells) != 8:
                continue
            player, role, e, a, d, dmg, h, mit = cells
            sections[current_game].append(
                PlayerRow(
                    section=str(current_game),
                    team=current_team,
                    player=player,
                    role=role,
                    stats={
                        "E": md_int(e),
                        "A": md_int(a),
                        "D": md_int(d),
                        "DMG": md_int(dmg),
                        "H": md_int(h),
                        "MIT": md_int(mit),
                    },
                )
            )
            continue
        if in_table and raw.strip() == "":
            in_table = False

    return sections


def crop_number(img: Image.Image, x: int, y: int, w: int = 92, h: int = 42) -> Image.Image:
    sx = img.width / BASE_W
    sy = img.height / BASE_H
    left = int((x - w / 2) * sx)
    top = int((y - h / 2) * sy)
    right = int((x + w / 2) * sx)
    bottom = int((y + h / 2) * sy)
    crop = img.crop((left, top, right, bottom)).convert("L")
    crop = ImageOps.autocontrast(crop)
    crop = crop.resize((crop.width * 4, crop.height * 4))
    return crop.point(lambda p: 255 if p > 145 else 0)


def ocr_cell(img: Image.Image, x: int, y: int) -> int | None:
    text = pytesseract.image_to_string(
        crop_number(img, x, y),
        lang="eng",
        config="--psm 7 -c tessedit_char_whitelist=0123456789,",
    )
    return parse_int(text)


def ocr_cell_variants(img: Image.Image, x: int, y: int, expected: int | None = None) -> int | None:
    sx = img.width / BASE_W
    sy = img.height / BASE_H
    candidates: list[int] = []
    variants = [
        (70, 38, None, 5),
        (90, 42, None, 5),
        (92, 42, 100, 4),
        (92, 42, 120, 4),
        (92, 42, 145, 4),
        (92, 42, 135, 4),
        (92, 42, 160, 4),
        (92, 42, 200, 4),
    ]
    for w, h, threshold, scale in variants:
        left = int((x - w / 2) * sx)
        top = int((y - h / 2) * sy)
        right = int((x + w / 2) * sx)
        bottom = int((y + h / 2) * sy)
        crop = img.crop((left, top, right, bottom)).convert("L")
        crop = ImageOps.autocontrast(crop)
        crop = ImageEnhance.Contrast(crop).enhance(2.5)
        crop = crop.resize((crop.width * scale, crop.height * scale))
        if threshold is not None:
            crop = crop.point(lambda p, threshold=threshold: 255 if p > threshold else 0)
        text = pytesseract.image_to_string(
            crop,
            lang="eng",
            config="--psm 7 -c tessedit_char_whitelist=0123456789,",
        )
        value = parse_int(text)
        if value is not None:
            candidates.append(value)
            if expected is not None and value == expected:
                return value
    if not candidates:
        return None
    return max(set(candidates), key=candidates.count)


def extract_image_stats(path: Path) -> list[dict[str, int | None]]:
    img = Image.open(path)
    rows: list[dict[str, int | None]] = []
    for y in ROW_Y_TOP + ROW_Y_BOTTOM:
        # OCR whole numeric row at once first; it is much faster than one
        # Tesseract process per cell. Fall back to cell OCR only when parsing
        # does not produce six numeric values.
        sx = img.width / BASE_W
        sy = img.height / BASE_H
        left = int(1125 * sx)
        top = int((y - 22) * sy)
        right = int(1608 * sx)
        bottom = int((y + 22) * sy)
        crop = img.crop((left, top, right, bottom)).convert("L")
        crop = ImageOps.autocontrast(crop).resize((crop.width * 4, crop.height * 4))
        crop = crop.point(lambda p: 255 if p > 145 else 0)
        text = pytesseract.image_to_string(
            crop,
            lang="eng",
            config="--psm 7 -c tessedit_char_whitelist=0123456789, ",
        )
        values = [parse_int(token) for token in re.findall(r"[0-9][0-9,]*", text)]
        values = [value for value in values if value is not None]
        if len(values) >= 6:
            rows.append(dict(zip(STAT_KEYS, values[:6])))
        else:
            rows.append({key: ocr_cell(img, x, y) for key, x in COL_X.items()})
    return rows


def ocr_numeric_row(img: Image.Image, y: int) -> dict[str, int] | None:
    sx = img.width / BASE_W
    sy = img.height / BASE_H
    left = int(1125 * sx)
    top = int((y - 22) * sy)
    right = int(1608 * sx)
    bottom = int((y + 22) * sy)
    crop = img.crop((left, top, right, bottom)).convert("L")
    crop = ImageOps.autocontrast(crop)
    crop = ImageEnhance.Contrast(crop).enhance(2)
    crop = crop.resize((crop.width * 4, crop.height * 4))
    readings: list[list[int]] = []
    for threshold in (None, 100, 120, 145, 180):
        test = crop if threshold is None else crop.point(lambda p, threshold=threshold: 255 if p > threshold else 0)
        text = pytesseract.image_to_string(
            test,
            lang="eng",
            config="--psm 7 -c tessedit_char_whitelist=0123456789, ",
        )
        values = [parse_int(token) for token in re.findall(r"[0-9][0-9,]*", text)]
        values = [value for value in values if value is not None]
        if len(values) >= 6:
            readings.append(values[:6])
    if not readings:
        return None
    # Prefer the modal value per stat across row-level variants.
    merged = []
    for col in range(6):
        vals = [reading[col] for reading in readings]
        merged.append(max(set(vals), key=vals.count))
    return dict(zip(STAT_KEYS, merged))


def validate_image(image_name: str) -> tuple[list[dict[str, str | int | None]], list[str], int, int]:
    image_path = IMAGE_DIR / image_name
    review_path = image_to_review_path(image_name)
    game = game_number(image_name)
    if review_path is None or game is None or not review_path.exists():
        return [], [f"{image_name}: matching review file not found"], 0, 0

    expected_rows = parse_review(review_path).get(game, [])
    if len(expected_rows) != 10:
        return [], [f"{image_name}: expected 10 player rows, got {len(expected_rows)}"], 0, 0

    img = Image.open(image_path)
    row_ys = ROW_Y_TOP + ROW_Y_BOTTOM
    rows_out: list[dict[str, str | int | None]] = []
    checked = 0
    mismatches = 0

    for index, expected in enumerate(expected_rows):
        y = row_ys[index]
        row_reading = ocr_numeric_row(img, y)
        for stat in STAT_KEYS:
            checked += 1
            exp = expected.stats[stat]
            obs = row_reading.get(stat) if row_reading else None
            if obs != exp:
                obs = ocr_cell_variants(img, COL_X[stat], y, exp)
            status = "OK" if obs == exp else "MISMATCH"
            if status != "OK":
                mismatches += 1
            rows_out.append(
                {
                    "image": image_name,
                    "review": review_path.name,
                    "game": game,
                    "row": index + 1,
                    "team": expected.team,
                    "player": expected.player,
                    "stat": stat,
                    "expected_md": exp,
                    "observed_ocr": obs,
                    "status": status,
                }
            )

    return rows_out, [], checked, mismatches


def main() -> int:
    tessdata = Path.home() / "scoop" / "apps" / "tesseract-languages" / "4.1.0" / "tessdata_fast-4.1.0"
    if tessdata.exists():
        os.environ.setdefault("TESSDATA_PREFIX", str(tessdata))

    rows_out: list[dict[str, str | int | None]] = []
    missing: list[str] = []
    mismatch_count = 0
    checked_cells = 0

    image_names = sorted(path.name for path in IMAGE_DIR.glob("*.png"))
    workers = min(6, os.cpu_count() or 2)
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(validate_image, image_name) for image_name in image_names]
        for future in as_completed(futures):
            image_rows, image_missing, checked, mismatches = future.result()
            rows_out.extend(image_rows)
            missing.extend(image_missing)
            checked_cells += checked
            mismatch_count += mismatches

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "image",
                "review",
                "game",
                "row",
                "team",
                "player",
                "stat",
                "expected_md",
                "observed_ocr",
                "status",
            ],
        )
        writer.writeheader()
        writer.writerows(rows_out)

    mismatches = [r for r in rows_out if r["status"] != "OK"]
    lines = [
        "# Korea Player Stats OCR Validation",
        "",
        f"- Images checked: {len(image_names)}",
        f"- Stat cells checked: {checked_cells}",
        f"- OCR mismatches: {mismatch_count}",
        f"- Missing/unmapped items: {len(missing)}",
        "",
    ]
    if missing:
        lines.append("## Missing or unmapped")
        lines.extend(f"- {item}" for item in missing)
        lines.append("")
    if mismatches:
        lines.append("## Mismatches")
        lines.append("| Image | Player | Stat | Saved | OCR |")
        lines.append("| --- | --- | ---: | ---: | ---: |")
        for row in mismatches[:300]:
            lines.append(
                f"| {row['image']} | {row['player']} | {row['stat']} | {row['expected_md']} | {row['observed_ocr']} |"
            )
        if len(mismatches) > 300:
            lines.append(f"| ... | ... | ... | {len(mismatches) - 300} more | ... |")
    else:
        lines.append("No OCR mismatches found.")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT_CSV}")
    print(f"wrote {OUT_MD}")
    print(f"images={len(image_names)} cells={checked_cells} mismatches={mismatch_count} missing={len(missing)}")
    return 1 if mismatch_count or missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
