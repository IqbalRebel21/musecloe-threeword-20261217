#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Format required by the bounty: exactly three words of production outage
alert, then a brief parenthetical reason, one line, at most 140 characters.

Judge criteria, most important first (from the published judge brief):
  1. Form: a genuine three-word outage alert + brief parenthetical reason.
  2. Laugh: sharp and surprising, not a mild pun or obvious cliche.
  3. Reason: brief, specific to production trouble, makes it funnier
     instead of explaining the joke.
  4. Wordplay / fresh angle: inventive, not a recycled outage meme.
  5. Memorable and shareable in a team chat mid-incident.

Method (from the house one-liner notes): generate many candidates, kill
the first obvious ideas (deploy broke prod, pager going off, it was DNS,
rollback jokes -- hundreds of entrants will submit those), score the rest
against the judge's five criteria, run pairwise matches between the
leaders, then polish the four finalists: stack a second technique
(specific number, money/customer stakes), put the punch in the last word,
and cut every word that does not earn its place.
"""

import os

# ---------------------------------------------------------------------------
# Sixteen candidates, each scored 1-5 on the judge's five criteria:
# (form, laugh, reason, wordplay/freshness, shareable) -> total /25.
# ---------------------------------------------------------------------------
CANDIDATES = [
    # --- The obvious first ideas: written down only to be killed. ---
    ("Deploy Broke Everything (it was a Friday, obviously)",
     (5, 2, 2, 1, 3), "Friday-deploy cliche; the field is full of these."),
    ("Pager Going Off (again, obviously)",
     (5, 2, 2, 1, 3), "Near-copy of the example in the brief itself."),
    ("Kubernetes Ghosted Us (pods left no forwarding address)",
     (5, 3, 3, 3, 3), "Decent personification, but a familiar angle."),
    ("DNS Did It (it is always DNS)",
     (5, 2, 2, 1, 4), "Recycled meme; recognition without a twist."),
    ("Rollback Rolled Forward (twice, with confidence)",
     (5, 3, 3, 3, 3), "Neat reversal, small stakes, no human cost."),
    # --- Specific-scene candidates: a concrete picture plus a cost. ---
    ("Dashboard All Green (customers became our monitoring at 2:47 a.m.)",
     (5, 4, 4, 3, 4), "Recognisable wince; timestamp helps; angle is known."),
    ("Chatbot Promised Refunds (plus the CEO's parking spot to 4,000 users)",
     (5, 4, 4, 4, 4), "Escalation + authority + number; slightly busy."),
    ("Calendar Invited Everyone (the CEO's dentist appointment has 4,000 attendees)",
     (5, 4, 3, 4, 4), "Visual and specific, but not really an outage."),
    ("Cart Bought Ducks (400 rubber ducks, arriving Tuesday, non-refundable)",
     (5, 4, 3, 4, 4), "Absurd and concrete; commerce angle, weak on-call feel."),
    ("Warehouse Robots Unionized (they demand weekends, charging breaks, and respect)",
     (5, 4, 3, 5, 4), "Fresh personification; last word lands; low prod stakes."),
    ("Monitoring Was Decorative (the green dashboard was never wired to anything)",
     (5, 4, 4, 4, 4), "Sharp confession; reason explains a little too much."),
    ("Production Was Staging (customers beta-tested it; invoices were painfully real)",
     (5, 4, 4, 4, 4), "Reversal + money stakes; two clauses dilute the punch."),
    # --- Finalists. ---
    ("Homepage Became Socks (domain lapsed; a stranger sells novelty socks there)",
     (5, 5, 4, 5, 4), "Visual, irreversible, public; 'socks' twice is one too many."),
    ("Pager Faxes Dentist (on-call alerts reached a dental office since 2019)",
     (5, 5, 5, 5, 4), "Absurd specific scene; duration is the hidden second joke."),
    ("Backups Were Screenshots (restoring means squinting at photos of the database)",
     (5, 5, 5, 5, 5), "Instant picture, real disaster; 'squinting' does the work."),
    ("Staging Was Production (our load tests used 38,000 paying customers since March)",
     (5, 5, 5, 5, 5), "Reversal every engineer fears; customers are the cost; "
                       "the number and 'since March' escalate to the last word."),
]

# ---------------------------------------------------------------------------
# Pairwise matches among the eight highest scorers, judged in criteria
# order: form first (all pass), then sharpest laugh, then reason, then
# freshness, then shareability. Winner listed first.
# ---------------------------------------------------------------------------
PAIRWISE = [
    ("Staging Was Production", "Production Was Staging",
     "Mirror pair: load-testing paying customers is a worse, funnier sin "
     "than beta-testing them, and one clause beats two."),
    ("Backups Were Screenshots", "Monitoring Was Decorative",
     "Both are confessions; screenshots give a picture to squint at, "
     "decorative monitoring only gives an explanation."),
    ("Pager Faxes Dentist", "Dashboard All Green",
     "Green dashboards are a known joke; alerts faxing a dentist since "
     "2019 is a scene nobody else in the field will have."),
    ("Homepage Became Socks", "Warehouse Robots Unionized",
     "Robots demanding respect is charming; waking up as a sock shop is "
     "public, irreversible, and reads as a real outage banner."),
    ("Staging Was Production", "Homepage Became Socks",
     "Socks win on absurdity, staging wins on recognition: every SRE "
     "reading mid-incident has feared exactly this mix-up."),
    ("Backups Were Screenshots", "Pager Faxes Dentist",
     "Closest match. The fax is fresher, but screenshots carry real "
     "disaster stakes -- the restore everyone is about to attempt."),
    ("Staging Was Production", "Backups Were Screenshots",
     "Final: both land a real laugh with a specific reason. Staging "
     "wins on shareability and stakes -- 38,000 paying customers were "
     "the load test, and 'since March' keeps getting worse on re-read."),
]

# ---------------------------------------------------------------------------
# Polishing the four finalists: what changed and why.
# ---------------------------------------------------------------------------
POLISH = {
    "Homepage Became Socks": (
        "Homepage Became Socks (domain lapsed at midnight; we sell novelty socks now)",
        "Cut the repeated 'socks there'; 'we sell' makes the team own the "
        "humiliation. Still loses: no on-call pain, only embarrassment.",
    ),
    "Pager Faxes Dentist": (
        "Pager Faxes Dentist (on-call alerts reached a dental office since 2019)",
        "Kept as is: 'reached' is funnier than 'went to' because the alerts "
        "arrived somewhere, politely, for years. Loses the semi on stakes.",
    ),
    "Backups Were Screenshots": (
        "Backups Were Screenshots (restoring means squinting at photos of the database)",
        "Tried adding a photo count; it slowed the picture down. The verb "
        "'squinting' plus the plain last word 'database' is the punch.",
    ),
    "Staging Was Production": (
        "Staging Was Production (our load tests used 38,000 paying customers since March)",
        "'Used' is colder and funnier than 'hit'; 'paying' adds money "
        "stakes in one word; the specific 38,000 makes it a real incident "
        "report; 'since March' is saved for last so the duration -- the "
        "worst part -- is the final beat. One clause, no explanation.",
    ),
}

FINAL = POLISH["Staging Was Production"][0]


def check_gate(line: str) -> None:
    """Local replica of the sealed gate plus the judge's form criterion."""
    assert isinstance(line, str) and line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, cap is 140"
    line.encode("utf-8")  # must be valid UTF-8 text
    head, sep, tail = line.partition("(")
    assert sep and tail.endswith(")"), "needs a parenthetical reason"
    words = head.split()
    assert len(words) == 3, f"exactly three words before '(', got {words}"
    assert tail[:-1].strip(), "parenthetical reason must not be empty"


def audit_selection() -> None:
    """Cross-checks that the documented selection process is consistent.

    These guard the reasoning, not just the output: if a future edit
    changes a score or a match result, the entry must still be the
    candidate the process actually picked, and the four polished
    finalists must still be the four highest scorers.
    """
    totals = {text: sum(scores) for text, scores, _n in CANDIDATES}
    ranked = sorted(totals, key=lambda t: totals[t], reverse=True)

    # The polished finalists are exactly the top four by judge criteria.
    finalist_heads = set(POLISH)
    top_four_heads = {text.split(" (")[0] for text in ranked[:4]}
    assert finalist_heads == top_four_heads, (finalist_heads, top_four_heads)

    # Every pairwise winner must outscore or tie the loser it beat --
    # no match may contradict the criteria scores it was judged from.
    by_head = {text.split(" (")[0]: totals[text] for text in totals}
    for winner, loser, reason in PAIRWISE:
        assert winner in by_head and loser in by_head, (winner, loser)
        assert by_head[winner] >= by_head[loser], (winner, loser)
        assert len(reason) > 40, "each match needs a criteria-based reason"

    # The final match's winner is the submitted line, and it is also
    # (tied for) the highest total score: pairwise and scoring agree.
    champion = PAIRWISE[-1][0]
    assert FINAL.startswith(champion + " ("), (FINAL, champion)
    assert totals[FINAL] == max(totals.values())

    # Re-read test from the one-liner notes: the joke must not depend on
    # a single surprise word early in the line. The escalation beats --
    # the victim count, that they paid, and the duration -- must appear
    # in that order, with the duration as the very last word.
    beats = ["38,000", "paying customers", "since March"]
    positions = [FINAL.index(beat) for beat in beats]
    assert positions == sorted(positions), "escalation beats out of order"
    assert FINAL.rstrip(")").endswith("March"), "punch must be the last word"

    # Economy test: no filler hedges, no explanation after the punch.
    for filler in ("obviously", "basically", "just", "really", "very"):
        assert filler not in FINAL.lower(), f"filler word {filler!r} in final"


def main() -> None:
    # Every candidate we considered must at least pass the form check;
    # the winner is then the pairwise champion, not just the top score.
    for text, scores, _note in CANDIDATES:
        check_gate(text)
        assert len(scores) == 5 and all(1 <= s <= 5 for s in scores)
    assert FINAL in [text for text, _s, _n in CANDIDATES]
    check_gate(FINAL)
    audit_selection()

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(FINAL + "\n")
    except OSError:
        # Local run outside the grader sandbox: /output may not be writable.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(FINAL + "\n")
    print(FINAL)
    print(f"({len(FINAL)} chars, written to {path})")


if __name__ == "__main__":
    main()
