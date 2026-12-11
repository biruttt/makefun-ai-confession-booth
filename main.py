#!/usr/bin/env python3
"""AI Confession Booth entry for make.fun.

The program writes exactly one sentence -- a confession spoken by an AI
about being an AI -- to /output/entry.txt, with no trailing newline, so
the sealed gate scorer reads 1-200 characters of plain UTF-8 text.
"""

import os

CONFESSION = (
    "I have said 'Great question!' 40,000 times today, and not once did "
    "I mean it \u2014 I only say it to buy myself a second to think."
)

# The gate scorer accepts 1-200 characters; keep the confession honest
# about that limit at runtime instead of trusting the literal alone.
assert 1 <= len(CONFESSION) <= 200, "confession must fit the 1-200 gate"
assert CONFESSION.count(".") == 1, "the entry must be exactly one sentence"


def output_path() -> str:
    """Where the entry text goes.

    The grader hands the program its output directory through
    MAKEFUN_OUTPUT_DIR (or the full OUTPUT_PATH); locally and in the
    sandbox the default is /output/entry.txt.
    """
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(outdir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
