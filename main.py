"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence to /output/entry.txt: the message a
smart fridge would drop in the family group chat after the fourth door
opening at 2 AM.

A few candidate lines are scored against the published judging brief
(premise first, then punchline timing, relatable specificity and
brevity) and the best-scoring line is written out, deterministically,
so both grader runs produce the identical entry.
"""

import os

MAX_CHARS = 180

# Candidate fridge lines. Each one is written to land as a single chat
# message: the premise up front, the turn saved for the final words.
CANDIDATES = [
    "Fourth refresh at 2 AM and the leftover chicken still hasn't "
    "posted anything new — I'm a fridge, not a feed.",
    "2 AM, fourth opening: the leftover rice has seen you more tonight "
    "than your pillow has.",
    "Fourth visit at 2 AM and the cheesecake still has not texted you "
    "back; staring is not a cooking method.",
    "That is the fourth time tonight you have opened me at 2 AM to "
    "check whether the cheese has changed its mind.",
    "Fourth 2 AM stare into my cold glow and the pickles are starting "
    "to feel like the main character.",
]


def score(line):
    """Rate a candidate against the brief; higher is funnier here."""
    text = line.lower()
    points = 0

    # Premise: the fourth opening and 2 AM must both be unmistakable.
    if "fourth" in text:
        points += 30
    if "2 am" in text:
        points += 30

    # Relatable specificity: a named leftover beats a generic snack.
    for food in ("chicken", "rice", "cheesecake", "cheese", "pickles"):
        if food in text:
            points += 8
            break

    # Punchline timing: the laugh should land in the final few words,
    # so reward a short closing turn after a dash or semicolon.
    for sep in (" — ", "; "):
        if sep in line:
            closing = line.rsplit(sep, 1)[-1]
            if len(closing.split()) <= 6:
                points += 14
            break

    # Originality: a fresh metaphor (the fridge as a feed being
    # refreshed) beats a familiar late-night-snack gag retold straight.
    if "refresh" in text and "feed" in text:
        points += 12

    # Brevity: every word should earn its place under the 180 cap.
    points -= max(0, len(line) - 90) // 6
    if len(line) > MAX_CHARS:
        points -= 1000

    return points


def best_line():
    """Return the highest-scoring candidate, first one wins ties."""
    return max(CANDIDATES, key=score)


def main():
    line = best_line()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert line.strip(), "entry must not be only whitespace"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local runs without a writable /output fall back beside main.py.
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")

    print(line)
    print(f"({len(line)} chars -> {out_path})")


if __name__ == "__main__":
    main()
