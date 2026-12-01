"""A one-line invoice for laughs owed to @hammsyyh_.

This tiny program exists for make.fun's "Send X to @hammsyyh_" bounty. It
holds a single funny line — a mock invoice demanding payment in snacks —
and can either sanity-check that line or drop it into a file called
entry.txt for the bounty harness to pick up.

Usage:
    python3 main.py --check      # validate the line, write nothing
    python3 main.py              # write entry.txt into the output folder

The output folder comes from $MAKEFUN_OUTPUT_DIR and falls back to
/output when the variable is not set.
"""

import argparse
import os
import sys

INVOICE_LINE = (
    "Sending @hammsyyh_ a formal invoice for all the laughs owed, "
    "payable in snacks, payable immediately, no extensions granted."
)

MAX_LENGTH = 200


def find_flaws(line):
    """Collect every rule the line breaks; empty list means it is fine."""
    flaws = []
    if not line.strip():
        flaws.append("the line is blank")
        return flaws
    if len(line) > MAX_LENGTH:
        flaws.append("the line is longer than 200 characters")
    if "\n" in line or "\r" in line:
        flaws.append("the line must fit on one line")
    if line != line.strip():
        flaws.append("the line has leading or trailing whitespace")
    if "  " in line:
        flaws.append("the line contains a double space")
    if not line.endswith("."):
        flaws.append("the line must end with a full stop")
    return flaws


def output_folder():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, or /output by default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(folder):
    """Write the line to entry.txt with no trailing newline."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(INVOICE_LINE)
    return path


def build_parser():
    parser = argparse.ArgumentParser(
        description="Validate or emit the invoice line for @hammsyyh_."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the line instead of writing entry.txt",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    flaws = find_flaws(INVOICE_LINE)
    if flaws:
        for flaw in flaws:
            print(f"invalid entry: {flaw}", file=sys.stderr)
        return 1
    if args.check:
        print(f"entry line is valid ({len(INVOICE_LINE)} characters)")
        return 0
    path = write_entry(output_folder())
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
