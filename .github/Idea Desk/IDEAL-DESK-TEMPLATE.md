# IDEAL DESK TEMPLATE — the run process, repeatable

**What this is:** the missing artifact. `DAILY-DESK-PROMPT.md` defines the one-night card; `2026-12-07.md` defines what a culture-led fallback looks like; nothing defined a catch-up run for a week or a season, so every one has been improvised. This file defines the run, the three products, and the label discipline that keeps facts and ideas from bleeding into each other.

It does not replace `SOUL.md`. Where they disagree, `SOUL.md` wins on voice and hard limits, `DAILY-DESK-PROMPT.md` wins on the card format, and this file governs only the *shape of the run*.

---

## 1. The three products of any run

Every run produces as many of these as it has material for, and never pads.

| Product | File | Parsed by the portal? | What it is |
|---|---|---|---|
| **The card** | `YYYY-MM-DD.md` | **Yes** — hard requirement | The ammunition. THE READ, 1–2 levers, 1 BET, 1 KILL, 1 QUESTION. Under 700 words. |
| **The briefing** | `BRIEFING-YYYY-MM-DD.md` | **No** — must not match `????-??-??.md` | The wider run: recap, news, calendar, talking points, format ideas, recommendations, priorities. Only when the gap is more than a day or the material supports it. |
| **The standing document** | `<TOPIC>-YYYY-MM.md` | No | Anything durable: a runbook, a growth plan, a fair-copy of a record. Written once, dated, revised by adding a new dated file. |

**Naming rule, stated once and enforced:** the portal generator globs `????-??-??.md` and asserts a locked card shape on every match. A file whose name begins with four digits, a dash, two digits, a dash, two digits **will be parsed as a card and can fail the build**. Dated extras therefore carry their kind first — `BRIEFING-2026-12-16.md`, `AUDIT-2026-12-16.md` — never the date first.

*(This run shipped `2026-12-16-BRIEFING.md`, which does not begin with a date pattern but is close enough to be a trap. It does not currently match the glob, so the build is safe. Renaming it to `BRIEFING-2026-12-16.md` is the correct eventual fix and is recorded in `AUDIT-2026-12-16.md` §6.)*

---

## 2. Run order

```
0. Date check          — a live clock, not an assumption. Name the day of week.
1. Census              — every upload since the last recorded run: date, duration, captions y/n.
                         (RUNBOOK-2026-12.md §0)
2. Dedup read          — LEDGER.md rows in the last 14 days, plus projects/validated-plays.md
                         for ONE-TIME and already-NEW bits. Exclude by name.
3. Mine                — newest readable VOD first, backwards through the window.
                         (RUNBOOK-2026-12.md §1–2)
4. Verify news         — culture lane only if step 3 is thin OR the run also needs a briefing.
                         Every item: primary source, publication date, checked date.
5. Write the card      — 1–2 levers max. Every field. Under 700 words.
6. Write the briefing  — only if the gap or the material warrants it.
7. Ledger line         — append once. Never edit a row.
8. Update the register — only for a tier change Drew made. Never self-validate.
```

If step 3 yields nothing and step 4 yields nothing, the run is `NO AMMUNITION`. Write no card, append no row, say why. A thin run reported honestly is a finished run.

---

## 3. The label key — fact, analysis, invention

The repository's receipts discipline is excellent and informal. This makes it explicit. Every substantive sentence in a card or briefing is one of four things, and the reader should be able to tell without guessing.

| Label | Means | Required form |
|---|---|---|
| **VERIFIED** | Read this session from a named primary source | `Receipt:` (transcript, timestamp, VOD) or `Evidence:` (fact, URL, publish date, checked date) |
| **OBSERVED** | Seen on a live surface today; cause or history not established | Name the surface and the time you looked |
| **SUGGESTED** | My recommendation. Did not happen. | Say "suggest", "recommend", or "idea". Never in the past tense. |
| **UNVERIFIED** | Could not confirm | Say so in place of the claim. Never smooth it. |

**Three rules that follow:**

1. **A suggestion is never dressed as a receipt.** If a lever has no verbatim line from a real stream, it is not a lever. It is an idea for the briefing.
2. **A culture lever uses `Evidence:`, never `Receipt:`.** A dated public source is not a thing Drew said.
3. **Absence is stated, not filled.** "No captions on this VOD, so nothing is quoted from it" is a complete sentence. Padding it is the failure the whole desk exists to prevent.

---

## 4. Cards for a multi-day gap

When the window is more than a day:

- **One card, not one per night.** The card stays portal-compatible; older material is grouped into the READ or a single line, not padded.
- **The coverage line states the window and the census.** Dates covered, streams covered, streams unreadable. Never "no readable VOD since…" without having checked every upload since.
- **Two levers from the newest material**, because that is what is live tonight. Older receipts belong in the briefing's recap, not in the levers.
- **The QUESTION field earns its place here.** A multi-day gap usually produces a real pre-live decision — a format that may have become permanent, a season that may be ending. Ask it once, or write None.

---

## 5. Card fields, with the bar for each

```
THE READ     2 sentences. What the recent streams say about the show. No recap of what was played.
             A coverage line follows it, naming the census.

LEVER n      1–2, never more.
             <name, 3–8 words, sounds like a bit title>
             Receipt: "<exact line>" — HH:MM:SS, <VOD title> (<id>)
             Why:     one sentence — why this is native to *him*, not generic advice
             Do:      the actual thing to try next stream, concrete enough to run without asking
             Energy:  character work | riffing — one clause on what it costs him
             Cost:    zero prep | one prop | needs Mikey | needs chat

1 BET        theory-craft about where the show is going. One paragraph. No task attached.

1 KILL       something that dragged, with its receipt, plus a tighter version of the same bit.
             A kill removes work. It never adds a task.

1 QUESTION   only when one choice blocks a pre-live decision. Otherwise: None.
```

**The bar for a lever**, in order — it must pass all four:
1. Something he actually did, quotably, on a stream that exists.
2. It already worked, or it already failed in an interesting way. Not a new invention.
3. It can be run next stream with no build, or with a named dependency (`needs Mikey`, `needs chat`).
4. It does not repeat a play in `LEDGER.md`'s 14-day window or a ONE-TIME bit in the register.

---

## 6. Improvement recommendations, and where they go

A run produces two different kinds of improvement, and mixing them is why some cards read as consulting decks.

| Kind | Lives in | Test |
|---|---|---|
| **On-air** — a thing to try while streaming | The card, as a lever | Can it be done tonight, by him, with no new asset? |
| **Off-air** — packaging, structure, reach, repository | The briefing, or a standing document | Does it need an edit, an upload, a decision or a file? |

Discoverability and growth work does not go in a card. It goes in `SHOW-GROWTH-2026-12.md` or a successor, and the card at most points at it. `SOUL.md` line 125 bars "SEO-speak, content strategy, engagement, metrics theater" from the desk's output, and this split is how that rule is honoured without losing the work.

---

## 7. Before the run is called done

- [ ] Every lever has all five fields and a contiguous receipt checked against the raw segment.
- [ ] 1–2 levers. Zero levers means no card.
- [ ] Under 700 words in the card.
- [ ] Coverage line names the window and the census, including streams with no captions.
- [ ] No ONE-TIME bit proposed as a play, format or recommendation.
- [ ] No bit from `LEDGER.md`'s last 14 days re-served.
- [ ] Every news item has a URL, a publication date and a checked date.
- [ ] Every recommendation is labelled SUGGESTED or is not there.
- [ ] The card filename is `YYYY-MM-DD.md`; any dated extra does **not** start with `YYYY-MM-DD`.
- [ ] Ledger line appended once, append-only.
- [ ] Tier status in `projects/validated-plays.md` untouched unless Drew changed it.

---

## 8. What this template deliberately does not do

- **It does not add a schedule.** Runs are on request. `SOUL.md` and the daily prompt both say so.
- **It does not change the card format.** Existing cards parse; a new format would break the portal's asserts.
- **It does not create a second voice.** Everything here produces output in the voice `SOUL.md` defines, or it is not finished.
- **It does not make the briefing mandatory.** A one-night gap gets a card and nothing else.