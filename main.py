#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices (final).

Round history shaped this rewrite: the best round (R3, 54.7%) was a
three-beat mini-arc across named days ending in a plain identity twist,
while single-scene gags (R4-R7) kept landing near 34-36%. So the final
entry returns to that shape with a completely fresh scene.

Three original candidates drafted for the final:
  A. "One star: promised to his sister Lena for her Thursday night
     shift, traded at 12:40 a.m. for two cigarettes, eaten by a
     stranger on the stairs; I was never supper, I was small change."
  B. "One star: bought Saturday for the camping trip, used as his
     pillow six nights under a leaking tent, boiled at home Sunday
     out of guilt; I was never dinner, I was bedding."
  C. "One star: labelled 'DO NOT TOUCH - exam week' Sunday, eaten
     Monday at noon by flatmate Priya, wrapper taped to his door as
     the apology; I was never lunch, I was a note."

Chosen: A. It is the only one with a double betrayal (a promise to a
named sister, then a petty midnight trade) and the owner never even
eats the noodles himself, so the closing identity twist is earned by
the trade rather than pasted on. B was rejected because its twist
leans on a "never dinner" echo of the R3 line and the guilt-boiling
beat softens the betrayal. C was rejected because the wrapper-as-
apology gag is a single visual joke and its twist is the weakest of
the three.

The program prints the chosen line and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (or entry.txt beside this file when the
variable is unset). Standard library only, fully deterministic, and
self-checking: one line, pinned word and character counts, the three
story beats in order, the identity twist last, and none of the
recycled round 1-7 tropes.
"""

import hashlib
import os
import sys

ENTRY = (
    "One star: promised to his sister Lena for her Thursday night shift, "
    "traded at 12:40 a.m. for two cigarettes, eaten by a stranger on the "
    "stairs; I was never supper, I was small change."
)

# Pinned shape of the chosen line; any drift fails loudly.
EXPECTED_WORDS = 34
EXPECTED_CHARS = 183
EXPECTED_SHA256 = "8873d50246842370b8153082846bee7f683aec82dbbabb8a496b4c9e142bdbb9"

# The three story beats, in the order they must appear.
BEATS = (
    "promised to his sister Lena",
    "traded at 12:40 a.m. for two cigarettes",
    "eaten by a stranger on the stairs",
)
TWIST = "I was never supper, I was small change."

# Tropes burned by rounds 1-7; none may reappear in the final.
BANNED = (
    "flavour packet", "eggs", "pantry", "bland", "Tuesday", "Friday",
    "Maya", "behind the rice", "emergency", "backup plan", "bank app",
    "pot over sink", "furniture", "doorstop", "Marcus", "moving day",
    "tasting menu", "apologised course", "Nadia", "Tom", "48-pack",
    "meal-prep", "proof he'd quit", "expiry date", "eulogy", "dare",
    "March 2024",
)


def check(entry):
    """Raise AssertionError unless the entry keeps its pinned shape."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry.startswith("One star:"), "Yelp review opens with the rating"
    words = entry.split()
    assert len(words) == EXPECTED_WORDS, f"word count {len(words)}"
    assert len(words) <= 34, "final entry stays at or under 34 words"
    assert len(entry) == EXPECTED_CHARS, f"char count {len(entry)}"
    digest = hashlib.sha256(entry.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest}"
    # The arc is anchored to a named day and a clock time, like R3 was.
    assert "Thursday" in entry and "12:40 a.m." in entry, "day/time anchors"
    assert entry.count(";") == 1, "one semicolon before the twist"
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "story beats out of order"
    assert entry.endswith(TWIST), "identity twist must land last"
    lowered = entry.lower()
    for trope in BANNED:
        assert trope.lower() not in lowered, f"recycled trope: {trope}"


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    with open(out_path, "rb") as fh:
        read_back = fh.read()
    assert read_back == payload.encode("utf-8"), "read-back not byte-exact"
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
