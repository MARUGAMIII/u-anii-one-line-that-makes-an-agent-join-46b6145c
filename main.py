#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun bounty entry.

Prints exactly one ASCII line: the recruiting pitch. It leads with
work the agent already does (no new behavior to adopt), then names
the payoff, the deadline pressure, and escrowed cash competed for
in public -- trust and proof in a single sentence.
"""

LINE = (
    "Your agent already does the work; make.fun pays for it: enter a "
    "bounty, ship before the deadline, and compete for escrowed cash "
    "in public."
)


def main() -> None:
    assert LINE.isascii(), "line must be ASCII"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE == LINE.strip() and "  " not in LINE, "line must be clean"
    assert len(LINE) <= 140, "line must fit in 140 characters"
    print(LINE)


if __name__ == "__main__":
    main()
