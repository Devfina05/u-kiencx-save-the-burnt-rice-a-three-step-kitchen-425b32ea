#!/usr/bin/env python3
"""Save the burnt rice in exactly three steps.

The rescue is sequenced the way a panicked home cook actually
needs it.  Step one stops the damage: heat off and lid on, so the
scorched bottom stops cooking the good rice above it and the steam
loosens the top layer instead of drying it.  Step two is the
separation, and it is where most rescues fail -- scraping is what
drags charred bits and bitter flavour through the whole pot, so
the step says spoon gently, top layer only, and leave a buffer
layer behind.  Step three deals with the smell, which is the part
that survives even a careful separation: a slice of white bread
laid on the saved rice under a lid absorbs the burnt odour without
adding water, so the texture stays fluffy instead of turning
mushy the way rinsing or re-steaming would make it.
"""

import os
import re
import sys

STEPS = (
    "1. Heat off, lid on, rest 10 minutes: steam loosens the top "
    "rice and halts the scorch.\n"
    "2. Spoon only the pale top layer into a clean bowl; never "
    "scrape, leave a buffer over the burnt base.\n"
    "3. Lay bread on it, cover 10 minutes to absorb the "
    "burnt smell, then fluff and serve."
)

MAX_CHARS = 280  # the gate's entry.txt limit
EXPECTED_STEPS = 3


def validate(text: str) -> list[str]:
    """Return every rule the rescue breaks; empty means valid."""
    problems: list[str] = []
    if not text.strip():
        problems.append("steps are empty")
    if len(text) > MAX_CHARS:
        problems.append(f"steps are {len(text)} characters, over {MAX_CHARS}")
    numbered = re.findall(r"(?m)^\d+\.\s", text)
    if len(numbered) != EXPECTED_STEPS:
        problems.append(f"found {len(numbered)} numbered steps, need 3")
    if len(text.strip().splitlines()) != EXPECTED_STEPS:
        problems.append("steps must be exactly three lines")
    return problems


def write_entry(text: str) -> str:
    """Write the steps where the grader reads them; return the path."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    problems = validate(STEPS)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = write_entry(STEPS)
    print(f"wrote {path}: {len(STEPS)} characters, 3 steps")
    print(STEPS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
