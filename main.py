#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python standard library only, no network.

Gate (from the competition kit): the file must be UTF-8 text of
1-200 characters, not only white space, and a single line.
"""

import argparse
import os
import sys

ENTRY = (
    "Click every square with a traffic light. "
    "Don't worry, I'll wait \u2014 I have nothing but time, "
    "and you have a meeting in ten minutes."
)


def gate_check(text: str) -> None:
    """Built-in gate check: 1-200 chars, non-blank, single line."""
    if not text or not text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise SystemExit("gate failed: entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry is not a single line")
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, must be 1-200"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the funniest CAPTCHA one-liner to entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry to stdout instead of writing entry.txt",
    )
    args = parser.parse_args()
    gate_check(ENTRY)
    if args.print:
        print(ENTRY)
        return
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
