#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — writes one line to /output/entry.txt.

Deterministic, no network, no randomness: the chosen line is embedded
below as a literal and written verbatim. One line of advice for someone
starting over: take the suitcase, leave the furniture — the concrete
image carries the advice, and the second half reframes a fresh start
from a new place into a decision about which weight you refuse to
carry twice. The turn lands on "refuse": starting over is a choice
about what not to drag with you, not a change of scenery.
"""

from pathlib import Path

TEXT = (
    "Take the suitcase, leave the furniture: a fresh start is not a new "
    "room, it is deciding which weight you refuse to carry twice."
)


def main() -> None:
    # Gate: 1 to 200 Unicode code points, not only whitespace.
    assert 1 <= len(TEXT) <= 200, f"text is {len(TEXT)} code points"
    assert TEXT.strip(), "text must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
