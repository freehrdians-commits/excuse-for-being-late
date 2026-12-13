"""The Funniest Excuse for Being Late - one-line entry.

Writes the chosen excuse to entry.txt in the grader's output folder
(/output, or $MAKEFUN_OUTPUT_DIR when set). The gate wants UTF-8 text of
1 to 200 characters on a single line, so the program checks its own line
against that before writing and fails loudly instead of shipping an
invalid entry. Standard library only.
"""

import os
import sys

LINE = (
    "Sorry I'm late — the revolving door kept returning me to the lobby, "
    "and by the fourth lap I legally worked there."
)


def check(line):
    """Return an error string if the line would fail the gate, else None."""
    if not line.strip():
        return "entry is empty"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if len(line) > 200:
        return f"entry is {len(line)} characters, over the 200 cap"
    return None


def output_dir():
    """The grader's folder, with a local fallback for manual runs."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(wanted, exist_ok=True)
        return wanted
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        fallback = os.path.join(here, "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    problem = check(LINE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
