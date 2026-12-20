"""Funniest One-Line Alarm Clock Review — entry program.

Design notes (gate: one line, <=140 characters):
- The judge brief asks for a review of this exact alarm clock — its snooze
  button, bedside glow, or 6:30 shriek — not a joke about mornings, and it
  explicitly penalises the stock hating-Mondays gag.
- The saturated angles are snooze-button abuse, throwing the clock across
  the room, "five stars, would throw again", and comparing it to an ex.
  All of those could be pasted under any clock ever sold.
- This entry reviews a specific feature instead: the backup battery. The
  recurring pain is real — unplugging the clock (or a blackout) does not
  silence it, it only drops the beep to a battery-powered whisper. That
  gives the twist a mechanical cause the reader recognises, and the closing
  image ("whispering threats") turns a spec-sheet feature into menace.
- "One star:" opens in review grammar, so the line reads as the blurb on
  the product page the brief describes, and 6:30 anchors it to one exact
  clock rather than clocks in the abstract.
- Every clause does work: rating, feature, failed escape, quieter beep,
  punchline. Nothing is padding toward the 140-character cap.
"""

import os

LINE = (
    "One star: its backup battery means unplugging it at 6:30 only made "
    "it beep quieter, like it was whispering threats."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Fail loudly rather than ship a line the gate or brief would reject.

    Checks, in the order the comedy judge weighs them:
    1. Form: non-empty, one line (no newline), within the 140-character cap.
    2. On-subject review grammar: it must open as a star rating and name a
       concrete feature of this exact clock (the backup battery, the 6:30
       beep), not mornings in general.
    3. Twist intact: the failed unplug, the quieter beep, and the whispered
       -threats punchline must all survive any future edit.
    4. Freshness: the stock angles the brief penalises (hating Mondays,
       throwing the clock, snooze abuse) must stay absent.
    """
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "one line only"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    assert line.startswith("One star:"), "must read as a product review"
    for anchor in ("backup battery", "6:30", "whispering threats"):
        assert anchor in line, f"missing specific-detail anchor: {anchor}"
    for stock in ("monday", "snooze", "throw", "ex-girlfriend", "ex-boyfriend"):
        assert stock not in line.lower(), f"stock gag present: {stock}"


def main() -> None:
    validate(LINE)
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
