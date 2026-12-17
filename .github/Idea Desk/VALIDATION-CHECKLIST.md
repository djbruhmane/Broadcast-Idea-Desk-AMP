# VALIDATION CHECKLIST — daily card and portal run

Baseline: the 2026-11-29 card is a **structural** baseline, not a text
baseline. Compare sections, fields, receipts, and counts. Do not diff wording.

## Daily card

- [ ] Card filename is `YYYY-MM-DD.md`, using the machine date from step 0.
- [ ] Card is under 700 words (count with a script, not by eye).
- [ ] Required sections are present: `THE READ`, `LEVER 1` (and optionally
      `LEVER 2`), `1 BET`, `1 KILL`, `1 QUESTION`.
- [ ] One or two levers, never three.
- [ ] Every lever has all five fields: `Receipt`, `Why`, `Do`, `Energy`, `Cost`.
- [ ] Every idea has a verbatim quote, one timestamp, and a VOD id/title.
- [ ] Every quote occurs as a contiguous span in the cited transcript. Search
      the capture; do not stitch two segments or two timestamps.
- [ ] No quote is taken from a known caption gap (12/01: 2:16:16 and 2:53:36).
- [ ] No proposed play falls inside the active exclusion window (first run:
      2026-11-16 through 2026-11-29, inclusive).
- [ ] The legacy hub row `2026-11-19 | Mikey, Put That Down; Hog Rider Got
      Nerfed` is checked in `(old)idea-desk/LEDGER.md`; it is absent from the
      current `LEDGER.md`, so check both and exclude both plays.
- [ ] No ONE-TIME bit is proposed as a play, a format block, or a TODAY
      recommendation (notably `Sire Drew Augustus the Fifth`).
- [ ] The ledger line has the form `YYYY-MM-DD | Play A; Play B | VOD1, VOD2`.
- [ ] The ledger line is appended once, append-only; no old row is edited.
- [ ] The card and ledger are committed locally; no remote, no push.
- [ ] If the newest transcript is older than the last logged show, the card
      opens with one line naming the archive gap.

## Portal

- [ ] `TODAY.md` surfaces at most two plays, each with all five fields.
- [ ] Every TODAY play is deduped against the active window and the register.
- [ ] The portal build reports the expected counts; a parse failure is a real
      format break, not noise.
- [ ] The portal is verified in a real browser at 1440x900; `#home` renders the
      PLAYS FOR TODAY and PLAN FOR TODAY headings.
- [ ] `git status` shows only `TODAY.md`, `index.md` (if touched), and
      `index.html`.
- [ ] No card or ledger file is written by the portal job.
- [ ] Commit is scoped: `git add TODAY.md index.md index.html`, then a local
      `portal update YYYY-MM-DD` commit. No push.
