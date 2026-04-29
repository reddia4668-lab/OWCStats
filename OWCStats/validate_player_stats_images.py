from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPORT_PATH = ROOT / "PLAYER_STATS_QA_REPORT.md"

REGION_BY_PREFIX = {
    "OWCS_KOREA_2026_": "Korea",
    "OWCS_EMEA_2026_": "EMEA",
    "OWCS_NA_2026_": "NA",
    "OWCS_JAPAN_2026_": "Japan",
    "OWCS_PACIFIC_2026_": "Pacific",
    "OWCS_CHINA_2026_": "China",
}

COUNT_STATS = {"E", "A", "D"}
VOLUME_STATS = {"DMG", "H", "MIT"}

CRITICAL_COUNT_LIMITS = {
    "E": 80,
    "A": 80,
    "D": 35,
}

WARNING_COUNT_LIMITS = {
    "E": 55,
    "A": 55,
    "D": 25,
}

CRITICAL_VOLUME_LIMITS = {
    "DMG": 100_000,
    "H": 100_000,
    "MIT": 100_000,
}

WARNING_VOLUME_LIMITS = {
    "DMG": 70_000,
    "H": 70_000,
    "MIT": 70_000,
}

ROLE_SPECIFIC_LIMITS = {
    ("Support", "DMG"): (40_000, 60_000),
    ("Support", "MIT"): (35_000, 60_000),
    ("DPS", "H"): (20_000, 40_000),
    ("DPS", "MIT"): (35_000, 60_000),
}


@dataclass
class GameContext:
    file_path: Path
    region: str
    game: str
    source_screenshot: str | None = None
    map_name: str | None = None
    elapsed: str | None = None
    team: str | None = None


@dataclass
class Finding:
    severity: str
    code: str
    message: str
    context: GameContext
    player: str | None = None
    role: str | None = None
    stat: str | None = None
    value: int | None = None


def infer_region(path: Path) -> str:
    name = path.name
    for prefix, region in REGION_BY_PREFIX.items():
        if name.startswith(prefix):
            return region
    return "Unknown"


def parse_int(text: str) -> int:
    return int(text.replace(",", "").strip())


def screenshot_path(context: GameContext) -> Path | None:
    if not context.source_screenshot:
        return None
    return ROOT / "Player Stats" / context.region / context.source_screenshot


def parse_elapsed_to_seconds(value: str) -> int | None:
    match = re.fullmatch(r"(\d+):(\d{1,2})", value.strip())
    if not match:
        return None
    minutes = int(match.group(1))
    seconds = int(match.group(2))
    if seconds >= 60:
        return None
    return minutes * 60 + seconds


def check_elapsed(context: GameContext) -> list[Finding]:
    findings: list[Finding] = []
    elapsed = context.elapsed
    if not elapsed:
        return findings
    if elapsed.lower() == "unread":
        findings.append(
            Finding(
                severity="warning",
                code="elapsed_unread",
                message="Elapsed time was not read, so per-10 dashboard stats skip this game.",
                context=context,
            )
        )
        return findings
    seconds = parse_elapsed_to_seconds(elapsed)
    if seconds is None:
        findings.append(
            Finding(
                severity="critical",
                code="elapsed_invalid",
                message=f"Elapsed time `{elapsed}` is not a valid mm:ss value.",
                context=context,
            )
        )
        return findings
    if seconds < 180:
        findings.append(
            Finding(
                severity="warning",
                code="elapsed_low",
                message=f"Elapsed time `{elapsed}` is unusually short for a completed map.",
                context=context,
            )
        )
    if seconds > 2400:
        findings.append(
            Finding(
                severity="warning",
                code="elapsed_high",
                message=f"Elapsed time `{elapsed}` is unusually long for one map.",
                context=context,
            )
        )
    return findings


def check_screenshot(context: GameContext) -> list[Finding]:
    path = screenshot_path(context)
    if path is None:
        return [
            Finding(
                severity="warning",
                code="source_missing",
                message="Review game has no source screenshot line.",
                context=context,
            )
        ]
    if not path.exists():
        return [
            Finding(
                severity="critical",
                code="source_not_found",
                message=f"Source screenshot does not exist: `{path.relative_to(ROOT)}`.",
                context=context,
            )
        ]
    return []


def check_player_row(context: GameContext, cols: list[str]) -> list[Finding]:
    player, role = cols[0], cols[1]
    stats = dict(zip(["E", "A", "D", "DMG", "H", "MIT"], [parse_int(value) for value in cols[2:]]))
    findings: list[Finding] = []

    if all(value == 0 for value in stats.values()):
        findings.append(
            Finding(
                severity="info",
                code="all_zero_row",
                message="All stat values are zero; verify if this was a real DNP/blank row or OCR failure.",
                context=context,
                player=player,
                role=role,
            )
        )

    for stat in COUNT_STATS:
        value = stats[stat]
        if value >= CRITICAL_COUNT_LIMITS[stat]:
            findings.append(
                Finding(
                    severity="critical",
                    code="count_outlier",
                    message=f"{stat} value `{value}` is above the critical OCR outlier threshold.",
                    context=context,
                    player=player,
                    role=role,
                    stat=stat,
                    value=value,
                )
            )
        elif value >= WARNING_COUNT_LIMITS[stat]:
            findings.append(
                Finding(
                    severity="warning",
                    code="count_high",
                    message=f"{stat} value `{value}` is unusually high.",
                    context=context,
                    player=player,
                    role=role,
                    stat=stat,
                    value=value,
                )
            )

    for stat in VOLUME_STATS:
        value = stats[stat]
        if value >= CRITICAL_VOLUME_LIMITS[stat]:
            findings.append(
                Finding(
                    severity="critical",
                    code="volume_outlier",
                    message=f"{stat} value `{value:,}` is above the critical OCR outlier threshold.",
                    context=context,
                    player=player,
                    role=role,
                    stat=stat,
                    value=value,
                )
            )
        elif value >= WARNING_VOLUME_LIMITS[stat]:
            findings.append(
                Finding(
                    severity="warning",
                    code="volume_high",
                    message=f"{stat} value `{value:,}` is unusually high.",
                    context=context,
                    player=player,
                    role=role,
                    stat=stat,
                    value=value,
                )
            )

        role_limits = ROLE_SPECIFIC_LIMITS.get((role, stat))
        if role_limits:
            warn, critical = role_limits
            if value >= critical:
                findings.append(
                    Finding(
                        severity="critical",
                        code="role_volume_outlier",
                        message=f"{role} {stat} value `{value:,}` is implausibly high for the role.",
                        context=context,
                        player=player,
                        role=role,
                        stat=stat,
                        value=value,
                    )
                )
            elif value >= warn:
                findings.append(
                    Finding(
                        severity="warning",
                        code="role_volume_high",
                        message=f"{role} {stat} value `{value:,}` is high for the role.",
                        context=context,
                        player=player,
                        role=role,
                        stat=stat,
                        value=value,
                    )
                )

    return findings


def clone_context(context: GameContext) -> GameContext:
    return GameContext(
        file_path=context.file_path,
        region=context.region,
        game=context.game,
        source_screenshot=context.source_screenshot,
        map_name=context.map_name,
        elapsed=context.elapsed,
        team=context.team,
    )


def validate_review_file(path: Path) -> list[Finding]:
    findings: list[Finding] = []
    context = GameContext(file_path=path, region=infer_region(path), game="?")
    seen_game_sources: set[tuple[str, str | None]] = set()

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()

        game_match = re.match(r"## Game (.+)", line)
        if game_match:
            context = GameContext(file_path=path, region=infer_region(path), game=game_match.group(1).strip())
            continue

        source_match = re.match(r"- Source screenshot: `([^`]+)`", line)
        if source_match:
            context.source_screenshot = source_match.group(1)
            key = (context.game, context.source_screenshot)
            if key not in seen_game_sources:
                seen_game_sources.add(key)
                findings.extend(check_screenshot(clone_context(context)))
            continue

        map_match = re.match(r"- Map: `([^`]+)`", line)
        if map_match:
            context.map_name = map_match.group(1)
            continue

        elapsed_match = re.match(r"- Elapsed time: `([^`]+)`", line)
        if elapsed_match:
            context.elapsed = elapsed_match.group(1)
            findings.extend(check_elapsed(clone_context(context)))
            continue

        team_match = re.match(r"### (.+)", line)
        if team_match:
            context.team = team_match.group(1).strip()
            continue

        if not line.startswith("|") or line.startswith("| ---") or line.startswith("| Player"):
            continue

        cols = [col.strip() for col in line.strip("|").split("|")]
        if len(cols) != 8:
            findings.append(
                Finding(
                    severity="critical",
                    code="bad_table_shape",
                    message=f"Expected 8 table columns, found {len(cols)}.",
                    context=clone_context(context),
                )
            )
            continue
        try:
            findings.extend(check_player_row(clone_context(context), cols))
        except ValueError as exc:
            findings.append(
                Finding(
                    severity="critical",
                    code="bad_number",
                    message=f"Could not parse numeric stat values: {exc}",
                    context=clone_context(context),
                    player=cols[0],
                    role=cols[1],
                )
            )

    return findings


def review_files(region: str | None) -> list[Path]:
    paths = sorted(ROOT.glob("OWCS_*_2026_*_STATS_REVIEW.md"))
    if not region:
        return paths
    region = region.lower()
    return [path for path in paths if infer_region(path).lower() == region]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(path).replace("\\", "/")


def render_report(findings: list[Finding], scanned_files: list[Path]) -> str:
    severity_order = {"critical": 0, "warning": 1, "info": 2}
    findings = sorted(
        findings,
        key=lambda item: (
            severity_order.get(item.severity, 9),
            rel(item.context.file_path),
            int(item.context.game) if item.context.game.isdigit() else 999,
            item.player or "",
            item.code,
        ),
    )
    counts = {severity: sum(1 for item in findings if item.severity == severity) for severity in ("critical", "warning", "info")}
    lines = [
        "# Player Stats QA Report",
        "",
        f"- Generated: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`",
        f"- Scanned review files: `{len(scanned_files)}`",
        f"- Critical findings: `{counts['critical']}`",
        f"- Warning findings: `{counts['warning']}`",
        f"- Info findings: `{counts['info']}`",
        "",
        "## Rules",
        "",
        "- Critical: invalid elapsed time, missing source image, impossible OCR-scale stat values.",
        "- Warning: unread/very short/very long elapsed time, unusually high stat values.",
        "- Info: all-zero rows that may be real DNP rows or OCR misses.",
        "",
    ]

    if not findings:
        lines.extend(["## Findings", "", "No suspicious rows found.", ""])
        return "\n".join(lines)

    for severity in ("critical", "warning", "info"):
        selected = [item for item in findings if item.severity == severity]
        lines.extend([f"## {severity.title()} Findings", ""])
        if not selected:
            lines.extend(["None.", ""])
            continue
        for item in selected:
            context = item.context
            image = screenshot_path(context)
            image_text = rel(image) if image else "(missing source line)"
            player_text = f" `{item.player}`" if item.player else ""
            stat_text = f" `{item.stat}={item.value:,}`" if item.stat and item.value is not None else ""
            lines.extend(
                [
                    f"- `{item.code}`{player_text}{stat_text}",
                    f"  - File: `{rel(context.file_path)}`",
                    f"  - Game: `{context.game}` | Region: `{context.region}` | Team: `{context.team or '-'}` | Map: `{context.map_name or '-'}` | Elapsed: `{context.elapsed or '-'}`",
                    f"  - Image: `{image_text}`",
                    f"  - Note: {item.message}",
                    "",
                ]
            )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate OWCS player stat review rows against OCR outlier rules.")
    parser.add_argument("--region", choices=["Korea", "EMEA", "NA", "Japan", "Pacific", "China"], help="Limit validation to one region.")
    parser.add_argument("--fail-on-critical", action="store_true", help="Exit with status 1 when critical findings exist.")
    args = parser.parse_args()

    files = review_files(args.region)
    findings: list[Finding] = []
    for path in files:
        findings.extend(validate_review_file(path))

    REPORT_PATH.write_text(render_report(findings, files), encoding="utf-8")
    critical_count = sum(1 for item in findings if item.severity == "critical")
    warning_count = sum(1 for item in findings if item.severity == "warning")
    info_count = sum(1 for item in findings if item.severity == "info")
    print(f"Wrote {REPORT_PATH.name}")
    print(f"Scanned files: {len(files)}")
    print(f"Critical: {critical_count} | Warning: {warning_count} | Info: {info_count}")
    return 1 if args.fail_on_critical and critical_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
