#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With - make.fun entry.

Writes one line of comedy, at most 120 characters, to entry.txt in the
output directory the harness names (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os
import sys

# The excuse. Setup: waking early feels like a win worth celebrating.
# Turn: the celebration is a bonus nap, and the bonus never ends on time.
EXCUSE = (
    "I woke at six, proud of being early, and rewarded myself with a "
    "bonus nap. The bonus had no snooze limit."
)


def output_dir():
    """Where the harness wants the entry file.

    MAKEFUN_OUTPUT_DIR wins when set (local runs, grader simulation);
    the sandbox default is /output.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 120, "excuse must be 1 to 120 characters"
    target = output_dir()
    try:
        os.makedirs(target, exist_ok=True)
        path = os.path.join(target, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError as error:
        # Never fail the run over a write problem; report and exit clean.
        print(f"could not write entry: {error}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
