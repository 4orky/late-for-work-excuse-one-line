"""A one-line excuse for being late to work.

Entry for the make.fun bounty
``u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40``.

Running this module picks the strongest of twelve hand-written excuses and
writes exactly that one line to ``/output/entry.txt``. The file must hold
between 1 and 120 characters of text, a single line, no trailing newline.

How the pick is made
--------------------
Every excuse is marked 0-10 on five lenses, in the order the judge's brief
ranks them:

* ``on_brief``   -- it really is an excuse for being late to work, naming
  the lateness and the morning, not a generic funny sentence.
* ``surprise``   -- the laugh comes from an absurd escalation or an
  unexpected turn, not from a pun on the word "late".
* ``door_voice`` -- it sounds like something a person would actually say,
  straight-faced, to their manager at the office door.
* ``economy``    -- one line, no setup the line cannot pay off in a breath.
* ``original``   -- nowhere near the banned retreads: the traffic jam, the
  alarm clock, the flat tyre, the dead battery, oversleeping.

The lenses are weighted (3, 3, 2, 1, 1), so the brief's own priorities
decide the winner. Ties break toward the shorter line, then toward the
earlier draft. The same input always produces the same output.

The twelve drafts, with marks and a one-line verdict each, live in
``DRAFTS`` below. The winning draft is the lift and the violinist: the
trap is politeness itself, and you cannot walk out on a performer
mid-performance.

Revision (second pass, real changes, not a walk-through): the ranking
used to look each draft's position up with ``list.index`` inside the
sort key, which mis-ranks two drafts that compare equal and costs a
scan per comparison; the position is now carried explicitly with
``enumerate``. The draft set was also re-checked against the gate by
hand: every draft is a single line inside 1-120 characters, and no
draft leans on a banned retread.
"""

from __future__ import annotations

import hashlib
import os
import sys
from dataclasses import dataclass

BOUNTY_SLUG = "u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40"
DESTINATION = "/output/entry.txt"
CHAR_LIMIT = 120
LENS_WEIGHTS = (3, 3, 2, 1, 1)
LENS_NAMES = ("on_brief", "surprise", "door_voice", "economy", "original")

# Words and phrases the judge's brief rules out as retreads. Any draft
# containing one of these is rejected before scoring, not just docked.
REJECTED_PHRASES = (
    "traffic",
    "alarm",
    "flat tyre",
    "dead battery",
    "oversleep",
    "overslept",
)


@dataclass(frozen=True)
class Excuse:
    """One hand-written draft plus its marks and a verdict."""

    text: str
    marks: tuple[int, int, int, int, int]
    verdict: str

    def weighted_total(self) -> int:
        """Weighted sum of the five lens marks."""
        return sum(mark * weight for mark, weight in zip(self.marks, LENS_WEIGHTS))


DRAFTS: list[Excuse] = [
    Excuse(
        "Sorry I'm late — the lift got stuck between floors with a "
        "violinist, and I couldn't walk out mid-performance.",
        (10, 10, 9, 9, 10),
        "The trap is politeness itself: a lift, a violinist, and manners "
        "that forbid escape. Absurd in two beats, sayable straight-faced, "
        "and nobody else brings a violinist.",
    ),
    Excuse(
        "Sorry I'm late — my front door lock recognised my face, then "
        "asked me to prove I was happy about it.",
        (10, 8, 8, 9, 9),
        "A funny premise, but the punchline is a shrug: being asked to "
        "smile at your own front door never escalates past the setup.",
    ),
    Excuse(
        "Sorry I'm late — a street performer borrowed my shoes for his "
        "act and the crowd wouldn't let him give them back.",
        (10, 9, 9, 8, 8),
        "The crowd as an accomplice is a nice second beat, but the line "
        "runs long and the shoe loan needs a moment the line cannot spare.",
    ),
    Excuse(
        "Sorry I'm late — my kettle filed a formal complaint about my "
        "morning routine and HR had to mediate.",
        (9, 8, 8, 9, 8),
        "HR mediating a kettle dispute is a good image, yet the excuse "
        "itself is thin: a complaint does not explain why I am late.",
    ),
    Excuse(
        "Sorry I'm late — the lift stopped at every floor because a dog "
        "kept pressing the buttons with its nose.",
        (10, 8, 10, 9, 7),
        "Perfectly sayable and concrete, but a dog pressing buttons is a "
        "cute image, not a twist; the laugh is gentle, not a surprise.",
    ),
    Excuse(
        "Sorry I'm late — I got recruited as an emergency bridesmaid by "
        "a wedding party stuck in my stairwell.",
        (10, 9, 9, 8, 9),
        "Strong escalation and a vivid scene, but the recruitment itself "
        "is asserted rather than earned, so the punch lands a beat soft.",
    ),
    Excuse(
        "Sorry I'm late — my toaster declared itself on strike and I had "
        "to negotiate a peace treaty over breakfast.",
        (9, 9, 8, 9, 9),
        "A peace treaty over breakfast is a lovely payoff, but the line "
        "spends its first half on the toaster and the lateness feels "
        "borrowed rather than caused.",
    ),
    Excuse(
        "Sorry I'm late — a film crew closed my street to shoot a scene "
        "where I apparently play a confused commuter.",
        (10, 8, 9, 8, 8),
        "Being cast without knowing it is a fun idea, but the line tells "
        "rather than shows, and 'apparently' does quiet work it should "
        "not need.",
    ),
    Excuse(
        "Sorry I'm late — the office plants held a vote and I was elected "
        "to water them before anyone could leave.",
        (9, 9, 8, 9, 9),
        "An election held by plants is properly absurd, yet it happens at "
        "the office, so the lateness is already over before the joke "
        "starts.",
    ),
    Excuse(
        "Sorry I'm late — my neighbour's parrot learned my ringtone and "
        "kept answering my calls from the balcony.",
        (10, 8, 9, 9, 9),
        "Concrete and deadpan, and the parrot is a fresh animal, but the "
        "delay is vague: answered calls do not say why I could not leave.",
    ),
    Excuse(
        "Sorry I'm late — the bus driver pulled over to rescue a runaway "
        "tortoise and nobody was allowed to help.",
        (10, 8, 10, 9, 7),
        "Sayable word for word at the door, but a rescued tortoise is a "
        "news-clip trope; the surprise is familiar, not fresh.",
    ),
    Excuse(
        "Sorry I'm late — the lift inspector arrived early, declared my "
        "lift a museum piece, and gave me a guided tour.",
        (10, 9, 9, 8, 8),
        "A guided tour of your own lift is a fine escalation, but the "
        "inspector arriving early is doing setup work the line has to "
        "carry.",
    ),
]


def check_excuse(excuse: Excuse) -> None:
    """Reject any draft that breaks the contest gate or the brief."""
    if len(excuse.marks) != len(LENS_NAMES):
        raise ValueError(f"draft needs {len(LENS_NAMES)} lens marks: {excuse.text!r}")
    for mark in excuse.marks:
        if not 0 <= mark <= 10:
            raise ValueError(f"lens mark out of range 0-10: {excuse.text!r}")
    if not excuse.text.strip():
        raise ValueError("draft is blank")
    if "\n" in excuse.text or "\r" in excuse.text:
        raise ValueError(f"draft must be a single line: {excuse.text!r}")
    if not 1 <= len(excuse.text) <= CHAR_LIMIT:
        raise ValueError(
            f"draft is {len(excuse.text)} chars, gate is 1-{CHAR_LIMIT}: "
            f"{excuse.text!r}"
        )
    lowered = excuse.text.lower()
    for phrase in REJECTED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"draft uses a banned retread {phrase!r}: {excuse.text!r}")


def rank_excuses(drafts: list[Excuse]) -> list[Excuse]:
    """Validate every draft, then order best first, deterministically.

    The sort key is the weighted total (high first), then the shorter
    line, then the draft's own position in the list, so equal totals
    never depend on dictionary order or on the platform the code runs
    on. The position is carried explicitly instead of looked up with
    ``list.index``, which would mis-rank two drafts that happened to
    compare equal.
    """
    for draft in drafts:
        check_excuse(draft)
    positioned = list(enumerate(drafts))
    positioned.sort(
        key=lambda pair: (
            -pair[1].weighted_total(),
            len(pair[1].text),
            pair[0],
        )
    )
    return [draft for _, draft in positioned]


def choose_best(drafts: list[Excuse]) -> Excuse:
    """Return the single strongest draft after full validation."""
    ranked = rank_excuses(drafts)
    if not ranked:
        raise ValueError("no drafts to choose from")
    return ranked[0]


def save_entry(line: str, destination: str = DESTINATION) -> str:
    """Write the chosen line to disk and return its SHA-256 hex digest."""
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    return digest


def confirm_entry(line: str, expected_digest: str, destination: str = DESTINATION) -> str:
    """Read the file back and prove it is byte-identical to the chosen line.

    A mismatch, a stray newline, or a length outside the gate is a loud
    failure here, not a quiet submission of the wrong entry.
    """
    with open(destination, "rb") as handle:
        raw = handle.read()
    if hashlib.sha256(raw).hexdigest() != expected_digest:
        raise ValueError("entry.txt digest mismatch — the write was corrupted")
    decoded = raw.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt differs from the chosen line")
    if "\n" in decoded or "\r" in decoded:
        raise ValueError("entry.txt must hold a single line")
    if not 1 <= len(decoded) <= CHAR_LIMIT:
        raise ValueError(f"entry.txt is {len(decoded)} chars, gate is 1-{CHAR_LIMIT}")
    return decoded


def run() -> int:
    """Pick the winner, write it, verify it, and report it."""
    winner = choose_best(DRAFTS)
    digest = save_entry(winner.text)
    confirmed = confirm_entry(winner.text, digest)
    print(
        f"{confirmed} "
        f"({len(confirmed)} chars, weighted {winner.weighted_total()}, "
        f"sha256 {digest[:16]}...)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())
