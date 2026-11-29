#!/usr/bin/env python3
"""Maintain the legacy Surge profile path from the canonical client profile."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_PROFILE = ROOT / "clients" / "surge" / "Ticket.conf"
LEGACY_PROFILE = ROOT / "Surge" / "conf" / "Ticket.conf"
LEGACY_NOTICE = (
    "# DEPRECATED: compatibility copy; edit clients/surge/Ticket.conf instead.\n"
)


def render_legacy_profile(source: str) -> str:
    return LEGACY_NOTICE + source


def check_profile(
    source_path: Path = SOURCE_PROFILE,
    legacy_path: Path = LEGACY_PROFILE,
) -> bool:
    if not source_path.is_file() or not legacy_path.is_file():
        return False
    return legacy_path.read_text(encoding="utf-8") == render_legacy_profile(
        source_path.read_text(encoding="utf-8")
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the legacy Surge profile is missing or stale",
    )
    arguments = parser.parse_args()

    if arguments.check:
        if not check_profile():
            print("ERROR: legacy Surge profile is missing or stale.", file=sys.stderr)
            return 1
        print("Legacy Surge profile is current.")
        return 0

    source = SOURCE_PROFILE.read_text(encoding="utf-8")
    LEGACY_PROFILE.parent.mkdir(parents=True, exist_ok=True)
    LEGACY_PROFILE.write_text(
        render_legacy_profile(source),
        encoding="utf-8",
        newline="\n",
    )
    print("Generated legacy Surge profile compatibility copy.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
