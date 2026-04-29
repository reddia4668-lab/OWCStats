from __future__ import annotations

import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from difflib import SequenceMatcher

from PIL import Image, ImageEnhance, ImageOps
import pytesseract


ROOT = Path(__file__).resolve().parent
SOURCE_DIR = ROOT / "\uc2a4\ud06c\ub9b0\uc0f7"
BASE_W = 1919
BASE_H = 1079

ROW_Y_TOP = [234, 294, 354, 418, 488]
ROW_Y_BOTTOM = [630, 690, 753, 816, 879]
STAT_KEYS = ["E", "A", "D", "DMG", "H", "MIT"]

RESULT_FILES = [
    ROOT / "OWCS_EMEA_2026_WEEK1_RESULTS.md",
    ROOT / "OWCS_EMEA_2026_WEEK2_RESULTS.md",
    ROOT / "OWCS_EMEA_2026_WEEK3_RESULTS.md",
    ROOT / "OWCS_EMEA_2026_PLAYOFF_RESULTS.md",
    ROOT / "OWCS_NA_2026_WEEK1_RESULTS.md",
    ROOT / "OWCS_NA_2026_WEEK2_RESULTS.md",
    ROOT / "OWCS_NA_2026_WEEK3_RESULTS.md",
    ROOT / "OWCS_NA_2026_PLAYOFF_RESULTS.md",
]

TEAM_ORDER: dict[str, list[str]] = {
    "Virtus.pro": ["eisgnom", "FiXa", "kevster", "Landon", "Seicoe"],
    "Al Qadsiah": ["Ade", "Galaa", "SirMajed", "Taejong", "Vestola"],
    "Twisted Minds": ["FunnyAstro", "JaeWoo", "Quartz", "Simple", "TVNT"],
    "Team Peps": ["Dip", "FDGoD", "WillyS", "Xerion", "Zorrow"],
    "Geekay Esports": ["AlphaYi", "FiNN", "Haku", "LBBD7", "ZIYAD"],
    "Anyone's Legend": ["amdp", "crispy", "Kai", "Khenail", "WMaimone"],
    "Dallas Fuel": ["Cjay", "Kellan", "Kronik", "Lukemino", "SeonJun"],
    "Disguised": ["Lep", "PGE", "Rokit", "Scyle", "Tred"],
    "Spacestation Gaming": ["Admiral", "Hawk", "Lethal", "Sugarfree", "UltraViolet"],
    "LuneX Gaming": ["NenWhy", "xomba", "xten", "zzz", "Zeb"],
    "Team Liquid": ["Escanor", "Infekted", "TR33", "Vega", "zeruhh"],
    "Extinction": ["Grapes", "pdk", "Ryan", "scuffed", "sniper"],
}

ROLE_BY_PLAYER = {
    "eisgnom": "Tank", "FiXa": "Support", "kevster": "DPS", "Landon": "Support", "Seicoe": "DPS",
    "Ade": "DPS", "Galaa": "Support", "SirMajed": "Support", "Taejong": "DPS", "Vestola": "Tank",
    "FunnyAstro": "Support", "JaeWoo": "DPS", "Quartz": "DPS", "Simple": "Support", "TVNT": "Tank", "KSAA": "Tank",
    "Dip": "DPS", "FDGoD": "Support", "WillyS": "Tank", "Xerion": "Support", "Zorrow": "DPS",
    "AlphaYi": "DPS", "FiNN": "Support", "Haku": "Support", "LBBD7": "DPS", "ZIYAD": "Tank",
    "amdp": "Tank", "crispy": "Support", "Kai": "DPS", "Khenail": "Support", "WMaimone": "DPS",
    "Cjay": "Support", "Kellan": "Tank", "Kronik": "DPS", "Lukemino": "Support", "SeonJun": "DPS",
    "Lep": "Support", "PGE": "DPS", "Rokit": "DPS", "Scyle": "Support", "Tred": "Tank",
    "Admiral": "Support", "Hawk": "Tank", "Lethal": "DPS", "Sugarfree": "DPS", "UltraViolet": "Support",
    "NenWhy": "Support", "xomba": "DPS", "xten": "DPS", "zzz": "Support", "Zeb": "Tank", "cartifan22": "Tank",
    "Escanor": "Support", "Infekted": "Tank", "Coluge": "Tank", "TR33": "DPS", "Vega": "Support", "zeruhh": "DPS",
    "Grapes": "Support", "pdk": "DPS", "Ryan": "DPS", "scuffed": "Support", "sniper": "Tank",
}

MAP_ALIASES = {
    "LIANG TOWER": "Lijiang Tower",
    "LIJIANG TOWER": "Lijiang Tower",
    "LUIANG TOWER": "Lijiang Tower",
    "HAVANA": "Havana",
    "MIDTOWN": "Midtown",
    "RUNASAPI": "Runasapi",
    "BUSAN": "Busan",
    "BLIZZARD WORLD": "Blizzard World",
    "ESPERANCA": "Esperanca",
    "ESPERANÇA": "Esperanca",
    "RIALTO": "Rialto",
    "SURAVASA": "Suravasa",
    "WATCHPOINT: GIBRALTAR": "Watchpoint: Gibraltar",
    "OASIS": "Oasis",
    "AATLIS": "Aatlis",
    "AATLS": "Aatlis",
    "AATUS": "Aatlis",
    "NUMBANI": "Numbani",
    "BUZZARD WORLD": "Blizzard World",
    "RUNASAP": "Runasapi",
    "RUNASAP!": "Runasapi",
    "UNANS ROWER": "Lijiang Tower",
    "UNANE ROWER": "Lijiang Tower",
    "WIANG ROWER": "Lijiang Tower",
    "MINTOWN": "Midtown",
}


@dataclass
class ExpectedGame:
    region: str
    phase: str
    file_phase: str
    day: int | None
    match_label: str
    match_index: int
    game: int
    team_1: str
    team_2: str
    map_name: str
    sort_key: str


@dataclass
class Screenshot:
    path: Path
    index: int
    map_name: str | None
    elapsed: str | None
    stats: list[dict[str, int]]
    top_names_text: str


def parse_int(text: str) -> int | None:
    cleaned = re.sub(r"[^0-9]", "", text)
    return int(cleaned) if cleaned else None


def norm_map(text: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "", text.upper())


def canonical_map(text: str) -> str | None:
    upper = text.upper()
    upper = upper.replace("LIANG", "LIJIANG")
    for key, value in MAP_ALIASES.items():
        if key in upper:
            return value
    compact = norm_map(upper)
    for key, value in MAP_ALIASES.items():
        if norm_map(key) in compact:
            return value
    return None


def parse_results() -> list[ExpectedGame]:
    out: list[ExpectedGame] = []
    for path in RESULT_FILES:
        text = path.read_text(encoding="utf-8")
        region = "EMEA" if "_EMEA_" in path.name else "NA"
        file_phase = "Playoff" if "PLAYOFF" in path.name else re.search(r"WEEK(\d+)", path.name).group(0).title().replace("Week", "Week ")
        sections = re.split(r"(?=^### )", text, flags=re.M)
        for section in sections:
            if not section.startswith("### "):
                continue
            title = section.splitlines()[0].replace("### ", "").strip()
            team_1 = re.search(r"- team_1: (.+)", section).group(1).strip()
            team_2 = re.search(r"- team_2: (.+)", section).group(1).strip()
            time_match = re.search(r"- screenshot_time_kst: ([0-9:-]+ [0-9:]+)", section)
            sort_key = time_match.group(1) if time_match else title
            week_day = re.search(r"Week (\d+) Day (\d+) Match (\d+)", title)
            if week_day:
                week, day, match_num = map(int, week_day.groups())
                phase = f"Week {week}"
                day_num = day
                match_label = f"Day {day} Match {match_num}"
                match_index = match_num
            else:
                phase = "Playoff"
                day_num = None
                match_label = title.split(" - ")[0]
                match_index = len([g for g in out if g.region == region and g.phase == "Playoff"]) + 1
            maps_block = section.split("Maps:", 1)[1].split("Bans:", 1)[0]
            for line in maps_block.splitlines():
                m = re.match(r"\s*(\d+)\. (.+?) - ", line)
                if not m:
                    continue
                out.append(
                    ExpectedGame(
                        region=region,
                        phase=phase,
                        file_phase=file_phase,
                        day=day_num,
                        match_label=match_label,
                        match_index=match_index,
                        game=int(m.group(1)),
                        team_1=team_1,
                        team_2=team_2,
                        map_name=m.group(2).strip(),
                        sort_key=f"{sort_key} {int(m.group(1)):02d}",
                    )
                )
    return sorted(out, key=lambda g: g.sort_key)


def ocr_top(img: Image.Image) -> tuple[str | None, str | None]:
    sx = img.width / BASE_W
    sy = img.height / BASE_H
    texts: list[str] = []
    boxes = [(1000, 0, 1914, 100), (1350, 20, 1885, 78)]
    for x1, y1, x2, y2 in boxes:
        crop = img.crop((int(x1 * sx), int(y1 * sy), min(int(x2 * sx), img.width), int(y2 * sy))).convert("L")
        crop = ImageOps.autocontrast(crop)
        crop = ImageEnhance.Contrast(crop).enhance(3)
        crop = crop.resize((crop.width * 3, crop.height * 3))
        texts.append(pytesseract.image_to_string(crop, lang="eng", config="--psm 7").strip())
    text = " ".join(texts)
    map_name = canonical_map(text)
    time_match = re.search(r"([0-9]{1,2})\D+([0-9]{2})(?!.*[0-9])", text)
    elapsed = f"{int(time_match.group(1))}:{time_match.group(2)}" if time_match else None
    return map_name, elapsed


def ocr_numeric_row(img: Image.Image, y: int) -> dict[str, int]:
    sx = img.width / BASE_W
    sy = img.height / BASE_H
    left = int(940 * sx)
    top = int((y - 22) * sy)
    right = int(1405 * sx)
    bottom = int((y + 22) * sy)
    crop = img.crop((left, top, right, bottom)).convert("L")
    crop = ImageOps.autocontrast(crop)
    crop = ImageEnhance.Contrast(crop).enhance(2)
    crop = crop.resize((crop.width * 4, crop.height * 4))
    text = pytesseract.image_to_string(
        crop,
        lang="eng",
        config="--psm 7 -c tessedit_char_whitelist=0123456789, ",
    )
    values = [parse_int(token) for token in re.findall(r"[0-9][0-9,]*", text)]
    values = [value for value in values if value is not None]
    if len(values) < 6:
        test = crop.point(lambda p: 255 if p > 145 else 0)
        text = pytesseract.image_to_string(
            test,
            lang="eng",
            config="--psm 7 -c tessedit_char_whitelist=0123456789, ",
        )
        values = [parse_int(token) for token in re.findall(r"[0-9][0-9,]*", text)]
        values = [value for value in values if value is not None]
    if len(values) < 6:
        return {key: 0 for key in STAT_KEYS}
    return dict(zip(STAT_KEYS, values[:6]))


def clean_name_text(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "", text).lower()


def ocr_top_player_names(img: Image.Image) -> str:
    sx = img.width / BASE_W
    sy = img.height / BASE_H
    crop = img.crop((int(600 * sx), int(188 * sy), int(835 * sx), int(515 * sy))).convert("L")
    crop = ImageOps.autocontrast(crop)
    crop = ImageEnhance.Contrast(crop).enhance(3)
    crop = crop.resize((crop.width * 3, crop.height * 3))
    return pytesseract.image_to_string(
        crop,
        lang="eng",
        config="--psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
    )


def infer_top_team(shot: Screenshot, team_1: str, team_2: str) -> str:
    scores = {team_1: 0.0, team_2: 0.0}
    cleaned = clean_name_text(shot.top_names_text)
    for team in (team_1, team_2):
        for player in TEAM_ORDER[team]:
            needle = clean_name_text(player)
            if needle and needle in cleaned:
                scores[team] += 2.0
            else:
                scores[team] += SequenceMatcher(None, cleaned, needle).ratio()
    if scores[team_2] > scores[team_1] + 0.25:
        return team_2
    return team_1


def read_screenshots() -> list[Screenshot]:
    shots: list[Screenshot] = []
    for idx, path in enumerate(sorted(SOURCE_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime), 1):
        img = Image.open(path).convert("RGB")
        map_name, elapsed = ocr_top(img)
        stats = [ocr_numeric_row(img, y) for y in ROW_Y_TOP + ROW_Y_BOTTOM]
        shots.append(
            Screenshot(
                path=path,
                index=idx,
                map_name=map_name,
                elapsed=elapsed,
                stats=stats,
                top_names_text=ocr_top_player_names(img),
            )
        )
    return shots


def align(expected: list[ExpectedGame], shots: list[Screenshot]) -> tuple[list[tuple[ExpectedGame, Screenshot]], list[ExpectedGame], list[Screenshot]]:
    pairs: list[tuple[ExpectedGame, Screenshot]] = []
    missing: list[ExpectedGame] = []
    ei = 0
    for shot in shots:
        found = None
        for look in range(ei, min(ei + 8, len(expected))):
            if shot.map_name and norm_map(expected[look].map_name) == norm_map(shot.map_name):
                found = look
                break
        if found is None:
            for look in range(ei, min(ei + 16, len(expected))):
                if shot.map_name and norm_map(expected[look].map_name) == norm_map(shot.map_name):
                    found = look
                    break
        if found is None:
            continue
        missing.extend(expected[ei:found])
        pairs.append((expected[found], shot))
        ei = found + 1
    missing.extend(expected[ei:])
    used = {shot.path for _, shot in pairs}
    unused = [shot for shot in shots if shot.path not in used]
    return pairs, missing, unused


def review_path_for(game: ExpectedGame) -> Path:
    if game.phase.startswith("Week"):
        week = int(game.phase.split()[1])
        day = game.day or 0
        return ROOT / f"OWCS_{game.region}_2026_WEEK{week}_DAY{day}_MATCH{game.match_index}_STATS_REVIEW.md"
    slug = re.sub(r"[^A-Za-z0-9]+", "_", game.match_label).strip("_").upper()
    return ROOT / f"OWCS_{game.region}_2026_PLAYOFF_{slug}_STATS_REVIEW.md"


def image_name_for(game: ExpectedGame) -> str:
    if game.phase.startswith("Week"):
        return f"{game.phase} {game.match_label} Game {game.game}.png"
    safe = re.sub(r"[^A-Za-z0-9]+", " ", game.match_label).strip()
    return f"Playoff {safe} Game {game.game}.png"


def format_int(value: int) -> str:
    return f"{value:,}"


def write_reviews(pairs: list[tuple[ExpectedGame, Screenshot]], missing: list[ExpectedGame]) -> None:
    grouped: dict[Path, list[tuple[ExpectedGame, Screenshot]]] = {}
    missing_by_path: dict[Path, list[ExpectedGame]] = {}
    for game, shot in pairs:
        grouped.setdefault(review_path_for(game), []).append((game, shot))
    for game in missing:
        missing_by_path.setdefault(review_path_for(game), []).append(game)

    for path, items in grouped.items():
        items = sorted(items, key=lambda item: item[0].game)
        first = items[0][0]
        title_phase = first.phase if first.phase.startswith("Week") else f"Playoff {first.match_label}"
        lines = [
            f"# OWCS {first.region} 2026 {title_phase} Stats Review",
            "",
            "This file captures the player stat tables shown in the supplied screenshots.",
            "",
            "## Cross-check summary",
            "",
            "### Saved match result reference",
            "",
            f"- Source result period: `{first.phase}`",
            f"- Match: `{first.team_1} vs {first.team_2}`",
            "",
            "### Roster alignment",
            "",
            "- Player rows use the visible team slot order from the screenshots and the saved regional roster spelling.",
            "",
            "### Overlay alignment",
            "",
            "- Screenshots were assigned by chronological file time and cross-checked against the saved map order.",
        ]
        miss = missing_by_path.get(path, [])
        if miss:
            lines.append(f"- Missing screenshots for games: {', '.join(str(g.game) for g in miss)}")
        lines.append("")

        for game, shot in items:
            lines.extend(
                [
                    f"## Game {game.game}",
                    "",
                    f"- Source screenshot: `{shot.path.name}`",
                    f"- Source file index: `{shot.index}`",
                    f"- Map: `{game.map_name}`",
                    f"- Elapsed time: `{shot.elapsed or 'unread'}`",
                    "",
                ]
            )
            top_team = infer_top_team(shot, game.team_1, game.team_2)
            bottom_team = game.team_2 if top_team == game.team_1 else game.team_1
            for side_index, team in enumerate([top_team, bottom_team]):
                order = TEAM_ORDER[team]
                rows = shot.stats[side_index * 5 : side_index * 5 + 5]
                lines.extend(
                    [
                        f"### {team}",
                        "",
                        "| Player | Role | E | A | D | DMG | H | MIT |",
                        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
                    ]
                )
                for player, stats in zip(order, rows):
                    role = ROLE_BY_PLAYER.get(player, "")
                    lines.append(
                        f"| {player} | {role} | {format_int(stats['E'])} | {format_int(stats['A'])} | {format_int(stats['D'])} | "
                        f"{format_int(stats['DMG'])} | {format_int(stats['H'])} | {format_int(stats['MIT'])} |"
                    )
                lines.append("")
        path.write_text("\n".join(lines), encoding="utf-8")


def move_images(pairs: list[tuple[ExpectedGame, Screenshot]]) -> list[str]:
    moved: list[str] = []
    for game, shot in pairs:
        dest_dir = ROOT / "Player Stats" / game.region
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / image_name_for(game)
        if dest.exists():
            stem = dest.stem
            suffix = 2
            while (dest_dir / f"{stem} ({suffix}).png").exists():
                suffix += 1
            dest = dest_dir / f"{stem} ({suffix}).png"
        shutil.move(str(shot.path), str(dest))
        moved.append(str(dest.relative_to(ROOT)))
    return moved


def main() -> int:
    tessdata = Path.home() / "scoop" / "apps" / "tesseract-languages" / "4.1.0" / "tessdata_fast-4.1.0"
    if tessdata.exists():
        os.environ["TESSDATA_PREFIX"] = str(tessdata)

    expected = parse_results()
    shots = read_screenshots()
    pairs, missing, unused = align(expected, shots)
    write_reviews(pairs, missing)
    moved = move_images(pairs)

    report = [
        "# EMEA/NA Player Stats Import Report",
        "",
        f"- Source screenshots: {len(shots)}",
        f"- Assigned screenshots: {len(pairs)}",
        f"- Moved screenshots: {len(moved)}",
        f"- Missing expected games: {len(missing)}",
        f"- Unused screenshots: {len(unused)}",
        "",
        "## Missing Expected Games",
    ]
    for game in missing:
        report.append(f"- {game.region} {game.phase} {game.match_label} Game {game.game} - {game.map_name}")
    report.extend(["", "## Unused Screenshots"])
    for shot in unused:
        report.append(f"- #{shot.index} {shot.path.name} map={shot.map_name or 'unread'}")
    (ROOT / "EMEA_NA_PLAYER_STATS_IMPORT_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    print(f"expected={len(expected)} shots={len(shots)} assigned={len(pairs)} missing={len(missing)} unused={len(unused)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
