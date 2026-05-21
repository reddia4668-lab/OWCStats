import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "data" / "ban_analysis"


REGION_FILES = {
    "Korea": [
        "OWCS_KOREA_2026_WEEK1_RESULTS.md",
        "OWCS_KOREA_2026_WEEK2_RESULTS.md",
        "OWCS_KOREA_2026_WEEK3_RESULTS.md",
        "OWCS_KOREA_2026_WEEK4_RESULTS.md",
        "OWCS_KOREA_2026_SEEDING_DECIDER_RESULTS.md",
        "OWCS_KOREA_2026_LCQ_RESULTS.md",
        "OWCS_KOREA_2026_PLAYOFF_RESULTS.md",
    ],
    "NA": [
        "OWCS_NA_2026_WEEK1_RESULTS.md",
        "OWCS_NA_2026_WEEK2_RESULTS.md",
        "OWCS_NA_2026_WEEK3_RESULTS.md",
        "OWCS_NA_2026_PLAYOFF_RESULTS.md",
    ],
    "EMEA": [
        "OWCS_EMEA_2026_WEEK1_RESULTS.md",
        "OWCS_EMEA_2026_WEEK2_RESULTS.md",
        "OWCS_EMEA_2026_WEEK3_RESULTS.md",
        "OWCS_EMEA_2026_PLAYOFF_RESULTS.md",
    ],
    "China": [
        "OWCS_CHINA_2026_STAGE1_RESULTS.md",
    ],
    "Asia": [
        "OWCS_ASIA_2026_STAGE1_RESULTS.md",
    ],
}


def slugify(value):
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    return value.strip("_")


def load_map_modes():
    text = (ROOT / "ALL_MAPS.md").read_text(encoding="utf-8", errors="replace")
    modes = {}
    current_map = None
    for line in text.splitlines():
        m = re.search(r'"map_name_en":\s*"([^"]+)"', line)
        if m:
            current_map = m.group(1)
            continue
        m = re.search(r'"map_mode_en":\s*"([^"]+)"', line)
        if m and current_map:
            modes[current_map] = m.group(1)
            current_map = None
    # Broadcast/result-file aliases.
    modes.setdefault("Gibraltar", modes.get("Watchpoint: Gibraltar", "Escort"))
    modes.setdefault("Watchpoint Gibraltar", modes.get("Watchpoint: Gibraltar", "Escort"))
    return modes


def phase_from_file_and_heading(file_name, heading):
    if "PLAYOFF" in file_name or "Playoff" in heading:
        return "Playoff"
    if "SEEDING_DECIDER" in file_name or "Seeding" in heading:
        return "Seeding Decider"
    if "LCQ" in file_name or "LCQ" in heading:
        return "LCQ"
    if "China" in file_name or file_name.startswith("OWCS_CHINA"):
        if "Round Robin" in heading:
            return "Round Robin Stage"
        if "Seeding" in heading:
            return "Seeding Match"
        if "Swiss" in heading:
            return "Swiss Stage"
    week = re.search(r"WEEK(\d+)", file_name)
    if week:
        return f"Week {week.group(1)}"
    return "Regular Season"


def parse_meta(lines):
    meta = {}
    for line in lines:
        m = re.match(r"-\s*([^:]+):\s*(.*)$", line)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
    return meta


def parse_maps(lines):
    maps = {}
    in_maps = False
    for line in lines:
        if line.strip() == "Maps:":
            in_maps = True
            continue
        if line.strip() == "Bans:":
            in_maps = False
        if not in_maps:
            continue
        m = re.match(r"\s*(\d+)\.\s+(.+?)\s+-\s+(.+?)(?:\s+-\s+(.+))?$", line)
        if not m:
            continue
        game = int(m.group(1))
        outcome = m.group(3).strip()
        if outcome.endswith(" win"):
            map_winner = outcome[: -len(" win")].strip()
        elif outcome == "draw":
            map_winner = "draw"
        else:
            map_winner = outcome
        maps[game] = {
            "map": m.group(2).strip(),
            "map_winner": map_winner,
            "map_score": (m.group(4) or "").strip(),
        }
    return maps


def parse_ban_side(text, team_1="", team_2=""):
    text = text.strip()
    for team in sorted([team_1, team_2], key=len, reverse=True):
        if team and text == team:
            return team, ""
        if team and text.startswith(team + " "):
            return team, text[len(team) + 1 :].strip()
    m = re.match(r"(.+?)\s+(.+)$", text)
    if not m:
        return "", text
    return m.group(1).strip(), m.group(2).strip()


def parse_bans(lines, team_1="", team_2=""):
    bans = {}
    for line in lines:
        m = re.match(
            r"\s*(\d+)\.\s+Game\s+(\d+)\s+-\s+initial ban:\s+(.+?)\s*/\s+follow-up ban:\s+(.+)$",
            line,
        )
        if m:
            game = int(m.group(2))
            initial_team, initial_hero = parse_ban_side(m.group(3), team_1, team_2)
            follow_team, follow_hero = parse_ban_side(m.group(4), team_1, team_2)
            bans[game] = {
                "initial_ban_team": initial_team,
                "initial_ban_hero": initial_hero,
                "follow_up_ban_team": follow_team,
                "follow_up_ban_hero": follow_hero,
                "ban_note": "",
            }
            continue
        m = re.match(r"\s*(\d+)\.\s+Game\s+(\d+)\s+-\s+(.+)$", line)
        if m:
            game = int(m.group(2))
            bans[game] = {
                "initial_ban_team": "",
                "initial_ban_hero": "",
                "follow_up_ban_team": "",
                "follow_up_ban_hero": "",
                "ban_note": m.group(3).strip(),
            }
    return bans


def split_sections(text):
    sections = []
    current_heading = None
    current_lines = []
    for line in text.splitlines():
        if line.startswith("### "):
            if current_heading:
                sections.append((current_heading, current_lines))
            current_heading = line[4:].strip()
            current_lines = []
        elif current_heading:
            current_lines.append(line)
    if current_heading:
        sections.append((current_heading, current_lines))
    return sections


def parse_result_file(region, path, map_modes):
    text = path.read_text(encoding="utf-8", errors="replace")
    events = []
    for heading, lines in split_sections(text):
        meta = parse_meta(lines)
        maps = parse_maps(lines)
        team_1 = meta.get("team_1", "")
        team_2 = meta.get("team_2", "")
        bans = parse_bans(lines, team_1, team_2)
        winner = meta.get("winner", "")
        loser = meta.get("loser", "")
        match_id = f"{region.lower()}_{slugify(heading)}"
        phase = meta.get("phase") or phase_from_file_and_heading(path.name, heading)
        event_name = f"OWCS {region} 2026 Stage 1"
        for game, ban in sorted(bans.items()):
            map_info = maps.get(game, {})
            if not map_info and game > 1 and 1 in bans and bans[1].get("ban_note") and (game - 1) in maps:
                map_info = maps.get(game - 1, {})
            map_name = map_info.get("map", "")
            map_mode = map_modes.get(map_name, "Unknown")
            if not ban["initial_ban_team"] and not ban["follow_up_ban_team"]:
                events.append(
                    {
                        "region": region,
                        "event": event_name,
                        "phase": phase,
                        "source_file": path.name,
                        "match_id": match_id,
                        "match_label": heading,
                        "game": game,
                        "map": map_name,
                        "map_mode": map_mode,
                        "map_winner": map_info.get("map_winner", ""),
                        "map_score": map_info.get("map_score", ""),
                        "team_1": team_1,
                        "team_2": team_2,
                        "match_winner": winner,
                        "match_loser": loser,
                        "ban_stage": "",
                        "ban_team": "",
                        "banned_hero": "",
                        "received_team": "",
                        "ban_note": ban["ban_note"],
                    }
                )
                continue
            pairs = [
                ("initial", ban["initial_ban_team"], ban["initial_ban_hero"]),
                ("follow_up", ban["follow_up_ban_team"], ban["follow_up_ban_hero"]),
            ]
            for stage, ban_team, hero in pairs:
                if not ban_team or not hero or hero.lower() in {"unread", "unread hero"}:
                    continue
                received_team = ""
                if team_1 and team_2:
                    if ban_team == team_1:
                        received_team = team_2
                    elif ban_team == team_2:
                        received_team = team_1
                events.append(
                    {
                        "region": region,
                        "event": event_name,
                        "phase": phase,
                        "source_file": path.name,
                        "match_id": match_id,
                        "match_label": heading,
                        "game": game,
                        "map": map_name,
                        "map_mode": map_mode,
                        "map_winner": map_info.get("map_winner", ""),
                        "map_score": map_info.get("map_score", ""),
                        "team_1": team_1,
                        "team_2": team_2,
                        "match_winner": winner,
                        "match_loser": loser,
                        "ban_stage": stage,
                        "ban_team": ban_team,
                        "banned_hero": hero,
                        "received_team": received_team,
                        "ban_note": ban["ban_note"],
                    }
                )
    return events


def write_csv(path, rows, fieldnames):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_summaries(events):
    hero_rows = defaultdict(lambda: {
        "bans_made": 0,
        "bans_received": 0,
        "initial_bans_made": 0,
        "follow_up_bans_made": 0,
        "initial_bans_received": 0,
        "follow_up_bans_received": 0,
    })
    mode_rows = defaultdict(lambda: {
        "bans_made": 0,
        "bans_received": 0,
        "initial_bans_made": 0,
        "follow_up_bans_made": 0,
        "initial_bans_received": 0,
        "follow_up_bans_received": 0,
    })
    for event in events:
        hero = event["banned_hero"]
        if not hero:
            continue
        region = event["region"]
        event_name = event["event"]
        mode = event["map_mode"]
        stage = event["ban_stage"]
        ban_team = event["ban_team"]
        received_team = event["received_team"]
        if ban_team:
            key = (region, event_name, ban_team, mode, hero)
            hero_rows[key]["bans_made"] += 1
            hero_rows[key][f"{stage}_bans_made"] += 1
            mkey = (region, event_name, ban_team, mode)
            mode_rows[mkey]["bans_made"] += 1
            mode_rows[mkey][f"{stage}_bans_made"] += 1
        if received_team:
            key = (region, event_name, received_team, mode, hero)
            hero_rows[key]["bans_received"] += 1
            hero_rows[key][f"{stage}_bans_received"] += 1
            mkey = (region, event_name, received_team, mode)
            mode_rows[mkey]["bans_received"] += 1
            mode_rows[mkey][f"{stage}_bans_received"] += 1

    hero_summary = []
    for (region, event_name, team, mode, hero), counts in hero_rows.items():
        hero_summary.append({
            "region": region,
            "event": event_name,
            "team": team,
            "map_mode": mode,
            "hero": hero,
            **counts,
        })
    hero_summary.sort(key=lambda r: (r["region"], r["team"], r["map_mode"], -r["bans_made"], -r["bans_received"], r["hero"]))

    mode_summary = []
    for (region, event_name, team, mode), counts in mode_rows.items():
        mode_summary.append({
            "region": region,
            "event": event_name,
            "team": team,
            "map_mode": mode,
            **counts,
        })
    mode_summary.sort(key=lambda r: (r["region"], r["team"], r["map_mode"]))
    return hero_summary, mode_summary


def main():
    map_modes = load_map_modes()
    all_events = []
    for region, files in REGION_FILES.items():
        region_events = []
        for file_name in files:
            path = ROOT / file_name
            if path.exists():
                region_events.extend(parse_result_file(region, path, map_modes))
        all_events.extend(region_events)

        hero_summary, mode_summary = build_summaries(region_events)
        region_dir = OUT_DIR / region
        write_csv(region_dir / "ban_events.csv", region_events, BAN_EVENT_FIELDS)
        write_csv(region_dir / "team_hero_ban_summary.csv", hero_summary, TEAM_HERO_FIELDS)
        write_csv(region_dir / "team_map_mode_ban_summary.csv", mode_summary, TEAM_MODE_FIELDS)

    hero_summary, mode_summary = build_summaries(all_events)
    write_csv(OUT_DIR / "all_regions_ban_events.csv", all_events, BAN_EVENT_FIELDS)
    write_csv(OUT_DIR / "all_regions_team_hero_ban_summary.csv", hero_summary, TEAM_HERO_FIELDS)
    write_csv(OUT_DIR / "all_regions_team_map_mode_ban_summary.csv", mode_summary, TEAM_MODE_FIELDS)

    print(f"events={len(all_events)}")
    for region in REGION_FILES:
        count = sum(1 for row in all_events if row["region"] == region)
        print(f"{region}={count}")
    unknown_maps = sorted({row["map"] for row in all_events if row["map_mode"] == "Unknown" and row["map"]})
    print("unknown_maps=" + (", ".join(unknown_maps) if unknown_maps else "none"))


BAN_EVENT_FIELDS = [
    "region",
    "event",
    "phase",
    "source_file",
    "match_id",
    "match_label",
    "game",
    "map",
    "map_mode",
    "map_winner",
    "map_score",
    "team_1",
    "team_2",
    "match_winner",
    "match_loser",
    "ban_stage",
    "ban_team",
    "banned_hero",
    "received_team",
    "ban_note",
]

TEAM_HERO_FIELDS = [
    "region",
    "event",
    "team",
    "map_mode",
    "hero",
    "bans_made",
    "bans_received",
    "initial_bans_made",
    "follow_up_bans_made",
    "initial_bans_received",
    "follow_up_bans_received",
]

TEAM_MODE_FIELDS = [
    "region",
    "event",
    "team",
    "map_mode",
    "bans_made",
    "bans_received",
    "initial_bans_made",
    "follow_up_bans_made",
    "initial_bans_received",
    "follow_up_bans_received",
]


if __name__ == "__main__":
    main()
