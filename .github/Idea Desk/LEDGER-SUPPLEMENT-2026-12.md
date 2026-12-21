# LEDGER SUPPLEMENT — pending rows, 2026-12

`LEDGER.md` is append-only and this session may not edit existing files. So the rows this run would have appended are recorded here, in the exact format `LEDGER.md` uses, ready to be appended by whoever next has write access to that file.

**Do not append these until the row below them is confirmed present.** The current last line of `LEDGER.md` is:

```
2026-12-07 | The Building Inspector | CULTURE RADAR (no VOD; 93H-FnDq9Fs and otIUogmMW-Y caption-less)
```

---

## Row 1 — this run (2026-12-16)

```
2026-12-16 | Hunted by the Butcher; Rent Day Notice | SHkPUE_z1Og (12/14; 9-day catch-up from 12/07)
```

**Dedup note for the next run:** the two plays above are now inside the 14-day window and must not be re-served before **2026-12-30**. Both are NEW and unvalidated; validation is Drew's, not this desk's.

**Coverage note that belongs with the row:** between 12/07 and 12/16 there were four streams — `nHX1A80Ti-I` (12/08), `H_y7iSut2Cs` (12/10), `aOCbcNAI6QM` (12/12), `SHkPUE_z1Og` (12/14). Three have captions and were read. `H_y7iSut2Cs` has none. Only 12/14 was mined for levers; the other two readable streams are **uncarded**, which is a live backlog, not a closed gap.

---

## Row 2 — the correction row (optional, and argued below)

`LEDGER.md` is a log of what was pitched, not a log of what was read. Correcting a coverage claim is not its job. **Recommendation: do not add a correction row.** Instead, the corrected census lives in `2026-12-16-BRIEFING.md` §2 and in `AUDIT-2026-12-16.md` §3, where a future run will actually look for it.

If Drew wants the ledger self-documenting anyway, this is the row:

```
2026-12-16 | CORRECTION (no plays) | 93H-FnDq9Fs and otIUogmMW-Y have caption tracks as of 2026-12-16; the 12-07 coverage claim is superseded
```

---

## Row 3 — the missing 12/07 companion

Row `2026-12-07` records one play, `The Building Inspector`, and correctly labels the card `CULTURE RADAR`. What it does not record is that the card's coverage claim was made without a re-check. That is a process fact, not a play, so it belongs in `AUDIT-2026-12-16.md` rather than here. Noted so nobody later reads the ledger as evidence that 12/03 and 12/06 had no captions — nothing in this repository can confirm or deny what those tracks looked like on that date.

---

## Backlog ledger rows for uncarded readable streams

If a future run mines 12/08 and 12/12, its rows go after Row 1, in date order of the run (not of the VOD):

```
YYYY-MM-DD | <plays> | nHX1A80Ti-I, aOCbcNAI6QM
```

Nothing is pre-filled, because a play that has not been written has not been pitched, and inventing titles here would be exactly the failure the ledger exists to prevent.