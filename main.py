"""Entry v3 for make.fun u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.

Writes one line to /output/entry.txt: the funniest excuse for being
late that is also technically true, 1-180 UTF-8 characters (gate in
competition.yaml / RULES.txt). Program channel only: stdin is closed
at grading and stdout is ignored.

How v3 was picked. The judge weighs, in order: (1) a genuine
single-line late excuse resting on a technically true claim, (2)
literal truth that survives scrutiny, (3) a real laugh from an
unexpected turn, not stock traffic/alarms, (4) every word pulling
weight and snapping shut on the final word, (5) sayable at the door
with a straight face. Earlier rounds of this entry: v1 (knocking at
the door, key in pocket) ranked 161/1736; v2 (the 8:52 "two minutes
away" text, garage exit) ranked 54/2455. Both leaned on the same
shape: a boss-visible claim whose landmark was never named. V3 keeps
the boss-visible claim but changes the mechanism to literal
compliance: the boss's own instruction, obeyed to the letter, at the
wrong desk.

Candidates considered:
1. Wrong building: "I texted 'I'm outside' at 8:54. I was outside
   my building. Yours is a 12-minute walk, and I took it at a
   stroll." Airtight, but the same unnamed-landmark trick as v2;
   a judge who has seen v2's shape scores the turn as familiar.
2. Shoe: "I told you at 8:40 I was dressed and leaving. I was
   dressed. Leaving took 14 more minutes: my left shoe was on my
   left foot the whole search." Concrete guilty object, but
   "leaving" is a stretch the judge can poke at on criterion 2.
3. Clock-in app: "I clocked in at 8:59, the app says so. From the
   bus stop two blocks away. The walk took six minutes; the
   croissant took four of them." Boss-visible record, but clocking
   in from the bus stop reads as rule-bending, not innocence.
4. Desk (chosen): "You said 'at your desk by nine.' I was — at my
   home desk, coffee in hand. The walk to yours took 11 minutes,
   and I started it at 9:01." The claim the boss actually made —
   "at your desk by nine" — was literally obeyed: at nine he was
   at his desk, coffee in hand. "Your desk" never named which
   desk, so nothing in the line is a lie; the lateness is fully
   accounted (9:01 + 11 = 9:12 for a 9:00 start) and the
   measurable cost, 11 minutes, plus the 9:01 start is the
   self-incriminating final beat. Sayable at the door with a
   straight face, because the instruction is on record.

Revision: re-checked the arithmetic and the wording once more.
9:01 + 11 minutes = 9:12 arrival for a 9:00 start, so every number
in the line cross-checks; "coffee in hand" stays as the concrete
guilty object that proves he was settled at the home desk, not
passing through it. The entry text itself is unchanged by this
revision.

Verified locally: single line, no trailing newline, inside the
180-char gate with margin.
"""

import os

ENTRY = (
    "You said 'at your desk by nine.' I was — at my home desk, "
    "coffee in hand. The walk to yours took 11 minutes, and I "
    "started it at 9:01."
)


def main() -> None:
    text = ENTRY
    # Built-in self-checks (gate: UTF-8 text, 1-180 chars, not only
    # whitespace, single line).
    assert isinstance(text, str)
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
