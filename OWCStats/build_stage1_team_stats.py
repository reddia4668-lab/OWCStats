import re
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(r"C:\Users\user\Documents\Playground\OWCStats")
RESULT_FILES = [
    BASE / "OWCS_KOREA_2026_WEEK1_RESULTS.md",
    BASE / "OWCS_KOREA_2026_WEEK2_RESULTS.md",
    BASE / "OWCS_KOREA_2026_WEEK3_RESULTS.md",
    BASE / "OWCS_KOREA_2026_WEEK4_RESULTS.md",
]
OUTPUT_PATH = BASE / "OWCS_KOREA_2026_STAGE1_TEAM_STATS.md"

MAP_NAME_ALIASES = {
    "Watchpoint Gibraltar": "Watchpoint: Gibraltar",
}


def normalize_map_name(name: str) -> str:
    cleaned = re.sub(r"\s+", " ", name.strip())
    return MAP_NAME_ALIASES.get(cleaned, cleaned)


def split_team_and_hero(text: str, teams: tuple[str, str]) -> tuple[str, str]:
    for team in sorted(teams, key=len, reverse=True):
        prefix = f"{team} "
        if text.startswith(prefix):
            return team, text[len(prefix) :].strip()
    raise ValueError(f"Could not split team and hero from '{text}'")


def parse_results_file(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    matches: list[dict] = []
    current_match: dict | None = None
    section = None

    for raw_line in lines:
        line = raw_line.strip()
        if line.startswith("### "):
            if current_match:
                matches.append(current_match)
            current_match = {"maps": [], "bans": []}
            section = None
            continue

        if current_match is None:
            continue

        if line == "Maps:":
            section = "maps"
            continue
        if line == "Bans:":
            section = "bans"
            continue

        field_match = re.match(r"- ([a-z0-9_]+): (.+)", line)
        if field_match:
            key, value = field_match.groups()
            current_match[key] = value.strip()
            continue

        if section == "maps":
            map_match = re.match(r"\d+\.\s+(.+?)\s+-\s+(.+?) win(?:\s+-\s+.+)?$", line)
            if map_match:
                map_name, winner = map_match.groups()
                current_match["maps"].append(
                    {
                        "map_name": normalize_map_name(map_name),
                        "winner": winner.strip(),
                    }
                )
            continue

        if section == "bans":
            ordered_ban_match = re.match(
                r"\d+\.\s+Game \d+ - initial ban: (.+?) / follow-up ban: (.+)$",
                line,
            )
            if ordered_ban_match:
                teams = (current_match["team_1"], current_match["team_2"])
                team_hero_1, team_hero_2 = ordered_ban_match.groups()
                ban_team_1, hero_1 = split_team_and_hero(team_hero_1.strip(), teams)
                ban_team_2, hero_2 = split_team_and_hero(team_hero_2.strip(), teams)
                current_match["bans"].append({"team": ban_team_1.strip(), "hero": hero_1.strip()})
                current_match["bans"].append({"team": ban_team_2.strip(), "hero": hero_2.strip()})
                continue

            visible_ban_match = re.match(
                r"\d+\.\s+Game \d+ - visible bans: (.+?) / (.+?) \(arrow not clearly legible in the supplied result popup\)$",
                line,
            )
            if visible_ban_match:
                teams = (current_match["team_1"], current_match["team_2"])
                team_hero_1, team_hero_2 = visible_ban_match.groups()
                ban_team_1, hero_1 = split_team_and_hero(team_hero_1.strip(), teams)
                ban_team_2, hero_2 = split_team_and_hero(team_hero_2.strip(), teams)
                current_match["bans"].append({"team": ban_team_1.strip(), "hero": hero_1.strip()})
                current_match["bans"].append({"team": ban_team_2.strip(), "hero": hero_2.strip()})
            continue

    if current_match:
        matches.append(current_match)
    return matches


def build_team_stats(matches: list[dict]) -> dict[str, dict]:
    teams = sorted(
        {
            match["team_1"]
            for match in matches
        }
        | {
            match["team_2"]
            for match in matches
        }
    )

    stats: dict[str, dict] = {}
    for team in teams:
        stats[team] = {
            "series_wins": 0,
            "series_losses": 0,
            "map_wins": 0,
            "map_losses": 0,
            "map_stats": defaultdict(lambda: {"wins": 0, "losses": 0}),
            "bans_used": Counter(),
            "bans_received": Counter(),
        }

    for match in matches:
        team_1 = match["team_1"]
        team_2 = match["team_2"]
        winner = match["winner"]
        loser = match["loser"]
        stats[winner]["series_wins"] += 1
        stats[loser]["series_losses"] += 1

        for game_map in match["maps"]:
            map_name = game_map["map_name"]
            map_winner = game_map["winner"]
            map_loser = team_2 if map_winner == team_1 else team_1
            stats[map_winner]["map_wins"] += 1
            stats[map_winner]["map_stats"][map_name]["wins"] += 1
            stats[map_loser]["map_losses"] += 1
            stats[map_loser]["map_stats"][map_name]["losses"] += 1

        for ban in match["bans"]:
            banning_team = ban["team"]
            banned_team = team_2 if banning_team == team_1 else team_1
            hero = ban["hero"]
            stats[banning_team]["bans_used"][hero] += 1
            stats[banned_team]["bans_received"][hero] += 1

    return stats


def format_record(wins: int, losses: int) -> str:
    total = wins + losses
    win_rate = (wins / total * 100) if total else 0.0
    return f"{wins}-{losses} ({win_rate:.1f}%)"


def append_top_counter_section(lines: list[str], title: str, counter: Counter, empty_text: str) -> None:
    lines.extend([f"### {title}", ""])
    if not counter:
        lines.extend([f"- {empty_text}", ""])
        return

    lines.append("| Hero | Count |")
    lines.append("| --- | ---: |")
    for hero, count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:5]:
        lines.append(f"| {hero} | {count} |")
    lines.append("")


def append_map_table(lines: list[str], map_stats: dict[str, dict]) -> None:
    lines.extend(["### Map Win Rates", "", "| Map | Record |", "| --- | --- |"])
    for map_name, record in sorted(
        map_stats.items(),
        key=lambda item: (-(item[1]["wins"] + item[1]["losses"]), item[0]),
    ):
        lines.append(
            f"| {map_name} | {format_record(record['wins'], record['losses'])} |"
        )
    lines.append("")


def build_markdown(matches: list[dict], team_stats: dict[str, dict]) -> str:
    total_matches = len(matches)
    total_maps = sum(len(match["maps"]) for match in matches)
    lines = [
        "# OWCS Korea 2026 Stage 1 Team Stats",
        "",
        "This file summarizes OWCS Korea 2026 Stage 1 regular season Weeks 1 to 4 by team.",
        "",
        "Coverage:",
        f"- Matches: `{total_matches}`",
        f"- Maps: `{total_maps}`",
        f"- Source files: `{', '.join(path.name for path in RESULT_FILES)}`",
        "",
        "Interpretation rules:",
        "- Overall win rate is shown for both series and maps.",
        "- Map win rate is grouped by exact map name after normalizing minor label differences such as `Watchpoint Gibraltar` -> `Watchpoint: Gibraltar`.",
        "- Ban stats separate `bans used` from `bans received`.",
        "- `visible bans` entries from Week 4 are counted because the banning team and hero are still visible even when the arrow order is unclear.",
        "",
        "## Overall Team Table",
        "",
        "| Team | Series Record | Map Record |",
        "| --- | --- | --- |",
    ]

    for team, stats in sorted(
        team_stats.items(),
        key=lambda item: (
            -(item[1]["series_wins"] / (item[1]["series_wins"] + item[1]["series_losses"])),
            -(item[1]["map_wins"] / (item[1]["map_wins"] + item[1]["map_losses"])),
            item[0],
        ),
    ):
        lines.append(
            f"| {team} | {format_record(stats['series_wins'], stats['series_losses'])} | {format_record(stats['map_wins'], stats['map_losses'])} |"
        )

    lines.append("")

    for team in sorted(team_stats):
        stats = team_stats[team]
        lines.extend(
            [
                f"## {team}",
                "",
                f"- Series win rate: `{format_record(stats['series_wins'], stats['series_losses'])}`",
                f"- Map win rate: `{format_record(stats['map_wins'], stats['map_losses'])}`",
                "",
            ]
        )
        append_map_table(lines, stats["map_stats"])
        append_top_counter_section(
            lines,
            "Most Used Bans",
            stats["bans_used"],
            "No confirmed bans recorded.",
        )
        append_top_counter_section(
            lines,
            "Most Received Bans",
            stats["bans_received"],
            "No confirmed bans received recorded.",
        )

    return "\n".join(lines)


def main() -> None:
    matches: list[dict] = []
    for path in RESULT_FILES:
        matches.extend(parse_results_file(path))

    team_stats = build_team_stats(matches)
    OUTPUT_PATH.write_text(build_markdown(matches, team_stats), encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
