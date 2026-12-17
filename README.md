# Staging Was Production

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/IqbalRebel21/musecloe-threeword-20261217/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/IqbalRebel21/musecloe-threeword-20261217/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty **The Funniest Three-Word Production Outage
Alert**: one line, at most 140 characters — a hilarious three-word
production outage alert followed by a brief parenthetical reason.

## The entry

> Staging Was Production (our load tests used 38,000 paying customers since March)

## How it was chosen

`main.py` contains the full working, not just the answer:

1. **Sixteen candidates** were generated and scored 1–5 against the
   judge's five published criteria, in order: exact three-word form,
   sharpest laugh, brief production-specific reason, fresh angle over
   recycled meme, and memorability/shareability.
2. The obvious first ideas — Friday deploys, pagers going off, "it was
   DNS", rollback wordplay — were written down only to be killed: in a
   field of thousands, the familiar version of a joke loses to any entry
   with a second beat.
3. The eight highest scorers played **pairwise matches** judged in
   criteria order, the same way the bounty judge compares two entries.
4. The **four finalists** (a homepage turned sock shop, a pager faxing a
   dentist, backups that were screenshots, and staging that was
   production) were polished: a specific number for incident-report
   realism, money/customer stakes, the worst detail saved for the last
   word, and every non-earning word cut.

The winner stacks a reversal every on-call engineer fears with real
stakes — the load test's victims were 38,000 *paying* customers — and
ends on the duration, so the line keeps getting worse on re-read:
*since March*.

## Running it

```bash
python3 -P -s main.py
```

The program re-checks every candidate and the final line against the
gate (single line, 1–140 characters, UTF-8, exactly three words before
the parenthesis, non-empty parenthetical reason), then writes the entry
to `/output/entry.txt` (falling back to `./output/entry.txt` when run
locally outside the grader sandbox).

## License

MIT — see [LICENSE](LICENSE).
