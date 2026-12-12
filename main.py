#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1 to 120 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys

# Draft notes
# - Last words need a dying-laptop voice, not a generic joke.
# - The charger as a lost love gives it a deathbed-drama feel.
# - 47 tabs is specific enough to picture a real browser.
# - "Never going to read them" is the confession everyone owns.
# - Two beats: romance first, then the tab shame as punchline.
# - Rejected: battery-percentage jokes, the brief already sets 1%.
# - Rejected: blue-screen references, too Windows-insider.
# - Rejected: "delete my history" — funny but very well worn.
# - Kept it first person so the laptop itself is speaking.
# - No setup, the line has to land cold on a stranger.
# - Shorter is better here; the gate caps at 120 characters.
# - The em dash pause mimics a screen flickering mid-sentence.
# - Checked: original line, not a quote or a lyric.
# - Final pass: reads aloud like a tiny soap-opera farewell.
# - Revision: 47 tabs beat a round 50; odd numbers feel confessed.

LINE = (
    "Tell my charger I loved her, and delete the 47 tabs — "
    "I was never going to read them."
)

CAP = 120


def main() -> int:
    if not (1 <= len(LINE) <= CAP) or not LINE.strip():
        print(f"gate check failed: {len(LINE)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
