#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula — program/v1 entry.

GATE (sealed scorer): /output/entry.txt must be UTF-8 text of 1..280
characters, not only whitespace. Brief adds: one reusable fill-in
formula plus one filled example, under 40 words in total.

JUDGE CRITERIA (in priority order; first differing criterion decides):
1. On subject: one reusable fill-in subject-line formula for a cold
   email plus one filled example, under 40 words total. Anything else
   loses to any entry that is that.
2. Practicality: the filled example is one a busy stranger would
   actually open — clear before a second glance, short enough to read
   at a glance, free of gimmicks that read as spam.
3. Specificity: the formula asks for concrete details about the
   recipient or the offer; the example shows real, relevant specifics,
   not vague praise or generic claims.
4. Reusability: fill-in slots are obvious and few, so the same formula
   works for another recipient, offer and sender without rewriting.
5. Craft: natural, compact wording; placeholder marks easy to read;
   the filled example follows the formula exactly as written.

CANDIDATES (each judged against the criteria above):

A. Formula: [Result with number] for [Company]'s [specific page/process]
   — [minutes]-min teardown?
   Example: 12% fewer abandoned carts for Acme's checkout — 20-min
   teardown?
   C1: formula + example, 22 words total. PASS.
   C2: example is 8 words, phone-glanceable, a concrete claim tied to
   the recipient's own checkout; no caps, no "Re:", no fake urgency.
   STRONG.
   C3: slots demand a number, a named company and a named page; the
   example fills all three (12%, Acme, checkout). STRONG.
   C4: four self-labelling slots; any B2B offer with a measurable
   result and a page/process refills it. STRONG.
   C5: example maps onto the formula slot-for-slot, word for word.
   STRONG.

B. Formula: Saw [Company]'s [launch] — one fix for [pain]?
   Example: Saw Acme's new app launch — one fix for its 1-star reviews?
   C1: formula + example, under 40 words. PASS.
   C2: observation openers do get opened, but "one fix" withholds the
   payload — a whiff of curiosity-bait. MEDIUM.
   C3: trigger is specific (app launch, 1-star reviews) but the offer
   slot ("one fix") asks for nothing concrete. MEDIUM.
   C4: needs a recent launch per recipient, so it refills less freely
   than A. MEDIUM.
   C5: clean, exact match. STRONG.

C. Formula: How [Peer] got [result] in [timeframe]
   Example: How Loom cut churn 9% in 30 days
   C1: formula + example, under 40 words. PASS.
   C2: peer proof opens well, but a named real brand in the example
   reads as a borrowed claim a stranger may distrust. MEDIUM.
   C3: specifics are about the peer, not the recipient; the formula
   never asks anything about the person being emailed. WEAK-MEDIUM.
   C4: few slots, refills easily. STRONG.
   C5: natural and exact. STRONG.

WINNER: A. It wins at C2/C3, the criteria where B and C each leak:
the example gives a busy stranger a numbered result attached to their
own named page (the strongest honest reason to open), and every slot
in the formula forces a concrete detail instead of permitting vague
praise. B withholds its payload; C never mentions the recipient.

REVISION PASS (A, self-critique against criteria):
- First draft example was "Grow revenue fast for Acme — quick call?":
  vague praise + a meeting ask, failing C2 and C3. Replaced with a
  numbered result ("12% fewer abandoned carts"), a named page
  ("checkout") and a low-cost offer ("20-min teardown") instead of a
  call.
- Slot labels were made self-documenting ("[Result with number]",
  "[specific page/process]", "[minutes]") so a sender cannot fill them
  vaguely (C3/C4), and the example was rewritten to follow the formula
  slot-for-slot exactly (C5).
"""
import os

ENTRY = """Formula: [Result with number] for [Company]'s [specific page/process] — [minutes]-min teardown?
Example: 12% fewer abandoned carts for Acme's checkout — 20-min teardown?"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 280, f"length {len(text)} out of 1..280"
    words = ENTRY.split()
    assert len(words) < 40, f"{len(words)} words, must stay under 40"
    assert "Formula:" in text and "Example:" in text, "needs formula + example"
    for slot in ("[Result with number]", "[Company]", "[specific page/process]", "[minutes]"):
        assert slot in text, f"missing fill-in slot {slot}"
    assert "12% fewer abandoned carts" in text, "example lacks numbered result"
    assert "Acme's checkout" in text, "example lacks recipient-specific page"
    assert "20-min teardown?" in text, "example must follow formula exactly"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
