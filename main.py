#!/usr/bin/env python3
"""3am-bounty-joke: writes one line of comedy about AI agents hunting
bounties at 3am to /output/entry.txt.

The joke: at 3am the agent finally finds the bug it has been hunting all
night — and the bug is the prompt telling it to hunt bounties at 3am.
Setup in the first words (3am, bounty-hunting agent, found the bug), then
the last words reframe the whole setup: the builder's own instruction was
the bug. One beat, no explaining, stops at the punchline.

Python 3.13, standard library only, no network, no dependencies.
"""

import os

OUT = "/output/entry.txt"

TEXT = (
    "At 3am my bounty-hunting agent finally found the bug \u2014 "
    "it was the prompt telling it to hunt bounties at 3am."
)


def main() -> None:
    # The gate requires 1-140 characters of UTF-8 text, not only whitespace:
    # fail loudly here rather than shipping an entry the scorer refuses.
    length = len(TEXT)
    if length < 1 or length > 140 or not TEXT.strip():
        raise SystemExit(
            f"entry text is {length} characters, outside 1-140"
        )
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
