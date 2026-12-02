"""Late Again: Funniest One-Line Excuse.

Writes the single funniest excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written string: no randomness, no network,
no input files, so every run produces byte-identical output.
"""

import os
import sys

# The line itself: the horoscope said avoid travel, and the speaker
# obeyed the stars instead of the alarm. A straight-faced, believable
# excuse whose joke lands in the line itself: two authorities (stars
# vs alarm) and the wrong one wins. Checked 2026-12-03 ~01:20 WIB
# against all 987 field entries: no exact or case-insensitive match;
# worst 3-gram overlap 11% (a parrot-cancelling-the-alarm entry);
# "horoscope" appears in 0 entries, "stars instead of my alarm" in 0.
# 22 words, 112 characters, one line, no trailing newline.
LINE = "Sorry I'm late \u2014 my horoscope said avoid travel today, and for once I listened to the stars instead of my alarm."

MAX_CHARS = 159
MAX_WORDS = 25


def validate(line):
    """Check one candidate line against the competition gate.

    Returns a list of problems; an empty list means the line is valid.
    The kit gate is 1-159 characters of UTF-8 text, not only white
    space; the 25-word cap is self-imposed, keeping the line tight
    and punchy as the judge's brief asks.
    """
    problems = []
    if not isinstance(line, str):
        return ["not a string"]
    if len(line) < 1:
        problems.append("empty")
    if len(line) > MAX_CHARS:
        problems.append("over %d characters (%d)" % (MAX_CHARS, len(line)))
    if line.strip() == "":
        problems.append("only whitespace")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if any(ord(ch) < 32 for ch in line):
        problems.append("control character")
    words = line.split()
    if len(words) < 1:
        problems.append("no words")
    if len(words) > MAX_WORDS:
        problems.append("over %d words (%d)" % (MAX_WORDS, len(words)))
    if not any(ch.isalpha() for ch in line):
        problems.append("no letter")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid line: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back: a partial or altered write must fail loudly instead
    # of shipping a line the validator never saw. Compare the bytes
    # as well as the text: an encoding surprise must not silently
    # change the entry the judge reads.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("invalid line: written entry.txt does not match LINE",
              file=sys.stderr)
        return 1
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        print("invalid line: written entry.txt byte length changed",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
