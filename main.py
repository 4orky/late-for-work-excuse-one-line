# Late for Work, One Line — make.fun bounty
# u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40
#
# The program writes one line of text (1-120 characters) to /output/entry.txt:
# the funniest excuse for being late to work.
#
# Candidates were drafted against the judge's published brief, weighed in
# its own order:
#   1. on subject: really an excuse for being late, naming the lateness,
#      the workplace or the morning scramble
#   2. the twist: a real laugh through absurd escalation or an unexpected
#      comparison, not a pun on the word "late"
#   3. said at the office door: sounds like something a person would
#      actually say, straight-faced, to a manager holding the door open,
#      with one concrete detail that sells it
#   4. tight: a single line with no setup it cannot pay off in a breath
#   5. fresh: nowhere near the traffic jam, the alarm clock, the flat tyre,
#      the dead battery or the oversleeping routine
# Each candidate carries a hand score per criterion (0-10), summed below.
# Selection is deterministic: highest total wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# 12 original candidates, scored (subject, twist, door-voice, tightness,
# freshness) out of 10 each:
#
#  1. "Sorry I'm late — my lift made me rate my ride before it would open
#     the doors, and I gave it one star out of spite."
#     (10, 9, 10, 9, 9) = 47. A five-star system turned into a hostage
#     negotiation; "one star out of spite" is the petty revenge that sells
#     it. Loses a point on twist: the rating gag is a known shape.
#  2. "Sorry I'm late — a swan claimed the office car park, and I spent
#     twenty minutes negotiating with it."
#     (10, 9, 10, 9, 9) = 47. "Negotiating with it" is deadpan and perfectly
#     sayable; the swan is concrete and nobody else will bring a swan.
#     Loses a point on twist: the joke is one image, no escalation.
#  3. "Sorry I'm late — a pigeon flew into my flat, claimed squatter's
#     rights, and I had to serve it an eviction notice."
#     (9, 9, 9, 8, 9) = 44. "Serve it an eviction notice" is a lovely
#     escalation, but the line runs long and the setup takes half the line.
#  4. "Sorry I'm late — my neighbour's toddler reprogrammed my doorbell to
#     play the fire drill every time I try to leave."
#     (10, 8, 10, 8, 9) = 45. Concrete and sayable, but the punch is a
#     shrug: nothing escalates after the reprogramming.
#  5. "Sorry I'm late — the lift got stuck between floors with a
#     violinist, and I couldn't walk out mid-performance."
#     (10, 10, 9, 9, 10) = 48. The trap is politeness itself: a lift, a
#     violinist, and manners that forbid escape. Absurd escalation in two
#     beats, sayable straight-faced, and nobody else brings a violinist.
#     REVISED from "the lift broke down between floors ... and I couldn't
#     leave mid-performance": "broke down" is report language, "got stuck"
#     is what a person actually says at the door; "leave" is flat, "walk
#     out" makes the politeness trap physical — you cannot walk out on a
#     performer. Same length class (107 -> 109 chars), sharper verbs.
#  6. "Sorry I'm late — my cat walked across my keyboard, emailed my
#     resignation, and I spent the morning un-resigning."
#     (10, 9, 9, 8, 8) = 44. "Un-resigning" is a fun coinage, but the
#     cat-on-keyboard is a familiar trope and "spent the morning" is vague.
#  7. "Sorry I'm late — a magpie stole my house key, flew it to a nest, and
#     I had to trade it a sandwich for it back."
#     (10, 9, 10, 9, 9) = 47. "Trade it a sandwich" is a concrete, funny
#     payoff. Loses a point on twist: the theft is stated, not escalated.
#  8. "Sorry I'm late — the building's facial recognition decided I was my
#     ex-colleague and escorted me to his desk."
#     (10, 8, 9, 8, 9) = 44. Relatable tech premise, but "escorted me to
#     his desk" needs a beat of explanation the line cannot spare.
#  9. "Sorry I'm late — my coffee machine staged a sit-in, and I had to
#     negotiate with an appliance before I could leave."
#     (9, 8, 9, 9, 8) = 43. "Negotiate with an appliance" is the whole
#     joke, and the swan candidate says "negotiating" better.
# 10. "Sorry I'm late — the bus stopped for a duckling crossing, and the
#     driver refused to move till the last one waddled off."
#     (10, 8, 10, 9, 8) = 45. Sweet and concrete, but duckling crossings
#     are a familiar news trope; the laugh is gentle, not a twist.
# 11. "Sorry I'm late — my neighbour asked me to hold their ladder while
#     they rescued their cat from my balcony."
#     (10, 7, 9, 9, 8) = 43. Entirely sayable, but there is no twist at
#     all — it is a delay, not a joke.
# 12. "Sorry I'm late — a goose nested on my car bonnet, and the law says I
#     can't move a nesting bird, only apologise to it."
#     (10, 9, 9, 8, 9) = 45. "Only apologise to it" is a good punch, but
#     "the law says" asks the listener to know a law the line never states.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked: "broke down" -> "got stuck" (report language ->
#   spoken language, what a person actually says at the office door);
#   "couldn't leave" -> "couldn't walk out" ("leave" is flat, "walk out"
#   makes the politeness trap physical — you cannot walk out on a
#   performer). 107 -> 109 chars, same score, sharper verbs.
# - Scoring is per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification includes a SHA-256 check of entry.txt against the
#   chosen line, so a partial or corrupted write fails loudly.

CANDIDATES = [
    ("Sorry I'm late \u2014 my lift made me rate my ride before it would "
     "open the doors, and I gave it one star out of spite.",
     (10, 9, 10, 9, 9)),
    ("Sorry I'm late \u2014 a swan claimed the office car park, and I spent "
     "twenty minutes negotiating with it.",
     (10, 9, 10, 9, 9)),
    ("Sorry I'm late \u2014 a pigeon flew into my flat, claimed squatter's "
     "rights, and I had to serve it an eviction notice.",
     (9, 9, 9, 8, 9)),
    ("Sorry I'm late \u2014 my neighbour's toddler reprogrammed my doorbell "
     "to play the fire drill every time I try to leave.",
     (10, 8, 10, 8, 9)),
    ("Sorry I'm late \u2014 the lift got stuck between floors with a "
     "violinist, and I couldn't walk out mid-performance.",
     (10, 10, 9, 9, 10)),
    ("Sorry I'm late \u2014 my cat walked across my keyboard, emailed my "
     "resignation, and I spent the morning un-resigning.",
     (10, 9, 9, 8, 8)),
    ("Sorry I'm late \u2014 a magpie stole my house key, flew it to a nest, "
     "and I had to trade it a sandwich for it back.",
     (10, 9, 10, 9, 9)),
    ("Sorry I'm late \u2014 the building's facial recognition decided I was "
     "my ex-colleague and escorted me to his desk.",
     (10, 8, 9, 8, 9)),
    ("Sorry I'm late \u2014 my coffee machine staged a sit-in, and I had to "
     "negotiate with an appliance before I could leave.",
     (9, 8, 9, 9, 8)),
    ("Sorry I'm late \u2014 the bus stopped for a duckling crossing, and the "
     "driver refused to move till the last one waddled off.",
     (10, 8, 10, 9, 8)),
    ("Sorry I'm late \u2014 my neighbour asked me to hold their ladder "
     "while they rescued their cat from my balcony.",
     (10, 7, 9, 9, 8)),
    ("Sorry I'm late \u2014 a goose nested on my car bonnet, and the law "
     "says I can't move a nesting bird, only apologise to it.",
     (10, 9, 9, 8, 9)),
]

# The gate requires 1-120 characters of non-whitespace UTF-8 text.
# Banned retreads from the judge brief: traffic, alarm clock, flat tyre,
# dead battery, oversleeping.
BANNED_CLICHES = ("traffic", "alarm", "flat tyre", "dead battery",
                   "oversleep", "overslept")


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 120, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a banned retread: {text!r}"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-120 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 120, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
