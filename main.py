#!/usr/bin/env python3
"""Leave a short, pointed note about a cup that was barely refilled."""

import argparse
from pathlib import Path

ENTRY = (
    "Thank you for the two drops. Not enough coffee to drink, "
    "just enough to identify you. Next time, brew fresh or sign your work."
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write a one-line note calling out a nearly empty coffee pot."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Where to write the note (default: /output/entry.txt).",
    )
    args = parser.parse_args()

    assert ENTRY.isascii(), "entry must be plain ASCII"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must stay on one line"
    assert len(ENTRY) <= 160, "entry must fit within 160 characters"

    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
