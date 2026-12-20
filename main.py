#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

The joke is built in three quiet beats:

1. A specific, only-a-houseplant grievance: the owner bought a plastic
   plant for being "lower maintenance" -- praise no living plant can win.
2. A small, concrete demotion: the plastic replacement was given the
   real plant's light by the window. No shouting, just furniture logic.
3. A resigned punchline instead of a complaint: "I understand. I've
   stopped reaching for the window." Reaching for the window is what
   a houseplant visibly does with its whole body, so giving that up
   reads as surrender, not sulking. The plant does not beg for water
   or light; it has accepted the verdict. Anyone who has replaced a
   dying plant with a fake one is meant to feel personally addressed.
"""

import os

# The single line, spoken deadpan. Kept well inside the 1-160 limit so
# the whole grievance lands in one breath.
LINE = (
    "You bought a plastic plant because it was 'lower maintenance,' "
    "then gave it my light. I understand. I've stopped reaching "
    "for the window."
)


def main() -> None:
    """Write the line to entry.txt in the output directory."""
    # Guard the competition contract before writing anything.
    assert 1 <= len(LINE) <= 160, f"line length out of range: {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
