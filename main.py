"""Write the excuse line to /output/entry.txt.

The Excuse That Almost Works (make.fun): one line, at most 20 words,
the text a gamer sends the boss to skip work on GTA 6 launch week.
The line was judge-tested against the brief (see candidates.md in the
kit dir): it names one concrete, almost-believable household emergency
-- the lift stuck between floors with the work laptop inside it --
reads like a hurried real text, and ends on the image.
"""

import os
import sys

LINE = (
    "Sorry boss, the lift in my building's stuck between floors "
    "with my work laptop in it."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> int:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        print(f"line has {len(words)} words, over the {MAX_WORDS} limit",
              file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line has {len(LINE)} chars, outside 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: both grader runs must produce the
    # same bytes, so fail loudly here instead of shipping a bad file.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            print("written entry.txt does not match the line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
