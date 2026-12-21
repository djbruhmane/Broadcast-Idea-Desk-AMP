# RUNBOOK — mining the archive, 2026-12 edition

**Why this file exists:** the 12/07 card declared the archive dark, and three readable streams landed in the nine days after it. The method below replaces the prose buried in `DAILY-DESK-PROMPT.md` step 3 with something that can be executed and checked. Read `SOUL.md` for canon and `AGENTS.md` for boundaries; this file is only *how to get the tape*.

Nothing here edits or supersedes an existing rule. Where it conflicts with a path in `SOUL.md` (`Z:\…`), that path is from the old local machine and does not exist in this repository.

---

## 0. The census before the card

Before writing anything, get the list of what exists. Do not trust the last card's coverage line.

**What you need, per upload:** publish date, duration, live title, caption-track count.

**Fast path (works, verified 2026-12-16).** From any YouTube page in the chat's browser, run this once per video id:

```js
// player endpoint accepts a client context and returns videoDetails + captions
const body = {context:{client:{clientName:'IOS',clientVersion:'20.10.4',
  hl:'en',gl:'US',deviceModel:'iPhone16,2'}},
  videoId:'<ID>', contentCheckOk:true, racyCheckOk:true};
const j = await (await fetch('https://www.youtube.com/youtubei/v1/player?prettyPrint=false',
  {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})).json();
({title: j.videoDetails.title,
  seconds: j.videoDetails.lengthSeconds,
  captions: j.captions ? 1 : 0})   // 0 means no track exists — nothing can be quoted
```

Batch several ids in one `eval` with a loop; it is a handful of round trips, not a crawl.

**Getting the upload list.** `https://www.youtube.com/@drewdj45/streams` read with a desktop viewport gives titles, durations, view counts and relative ages for ~30 recent streams. Good enough to find every upload since the last card.

**Do not** use `#description` / `#description-inline-expander` to decide whether a transcript exists — on `/live/` pages it loads late and on some layouts never populates in automation. The `player` endpoint above is the reliable answer.

---

## 1. Pulling the caption text

Once the census says `captions: 1`, the same `player` response carries the track URL.

```js
const body = {context:{client:{clientName:'IOS',clientVersion:'20.10.4',
  hl:'en',gl:'US',deviceModel:'iPhone16,2'}},
  videoId:'<ID>', contentCheckOk:true, racyCheckOk:true};
const j = await (await fetch('https://www.youtube.com/youtubei/v1/player?prettyPrint=false',
  {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})).json();
const track = j.captions.playerCaptionsTracklistRenderer.captionTracks[0];
const p = JSON.parse(await (await fetch(track.baseUrl + '&fmt=json3')).text());
const lines = [];
for (const e of p.events) {
  if (!e.segs) continue;                       // skips the timing-only events
  const txt = e.segs.map(s => s.utf8).join('').replace(/\n/g,' ').trim();
  if (!txt) continue;
  lines.push([Math.round(e.tStartMs/1000), txt]);
}                                              // ~11.5k lines for a 9h20m stream
```

Format the timestamps yourself (`h:mm:ss`); the raw JSON3 has milliseconds only.

**Notes that matter:**
- The `WEB` client context often returns an empty body from `timedtext` and `FAILED_PRECONDITION` from `get_transcript`. The `IOS` context above works. If it stops working, try `ANDROID` with `androidSdkVersion:30`, then `MWEB`. Do not keep retrying a client that returns zero bytes.
- The "Show transcript" panel in the UI is fragile: clicking it can navigate the tab away in this browser. **Do not depend on the UI panel.** Use the endpoint.
- One file per VOD, saved to `sources/yt_<slug>.txt` when a run is authorised to write there. Header line: VOD id, live title, capture date, line count, and whether captions were auto-generated. `sources/yt_night_before_smissmas.txt` is the shape to match.

---

## 2. Reading the tape without reading 11,000 lines

Auto-captions segment at ~2 seconds, so a printed "line" is a fragment. Two passes:

**Pass 1 — join the fragments.** Concatenate consecutive segments when they are within ~2s and the running text is under ~220 characters and does not end in terminal punctuation. That turns 11.5k fragments into ~6.4k sentences.

**Pass 2 — keyword mine, then read around the hits.** Search the joined text for the show's vocabulary — `docket`, `butter`, `audit`, `wheel`, `points`, `redeem`, `Smissmas`, `fence`, `rent`, `shop`, game names — plus whatever the run is specifically about. Then read ±30 lines around every hit. That is how the 12/14 receipts in `2026-12-16.md` were found.

**Never** quote a joined sentence as if it were one caption segment. The rules in `SOUL.md` line 84 require a contiguous span at a single timestamp. If the quote spans two segments, quote what is at the cited timestamp and mark the continuation, or pick a segment that stands alone. Every receipt in this run was checked against the raw segment list, not the joined text.

**Caption quality warning.** Auto-captions garble names and numbers ("vin machine" is vending machine; "Grock" is Grok; "Sell" appears for "sell" and for "cell"). Quote what the caption says when quoting, and say "captions render this as …" if the garbling would confuse. Do not silently correct a quote.

---

## 3. Which lane to run

| Situation | Lane | Output shape |
|---|---|---|
| A readable VOD newer than the last card | VOD lane | `Receipt:` field, verbatim quote + timestamp + VOD |
| No readable VOD, but a live story in the show's world | CULTURE RADAR | `Evidence:` field, fact + URL + date + checked date |
| Neither | `NO AMMUNITION` | No card, no ledger row, say why |

Culture radar is a fallback, not a preference. If a readable VOD exists, it is mined first — the whole point of the show being the source of its own material.

---

## 4. Coverage lines are claims, and they get checked

Every card opens with a coverage line naming exactly what was read. Two rules for that line:

1. **Census, not memory.** List each VOD checked in the window and its caption status. "No readable VOD since X" is only allowed after checking every upload since X.
2. **Re-check, don't inherit.** A caption track can appear days after upload. The previous card's "no captions" is not evidence about today. `H_y7iSut2Cs` and `Uf95PUpwh08` were both re-checked this run and are still caption-less; `93H-FnDq9Fs` and `otIUogmMW-Y` were claimed caption-less on 12/07 and are readable now.

A card that says the archive is dark when it is not is worse than no card, because it stops the next run too.

---

## 5. Multi-day catch-up runs (when the gap is more than a day)

The daily card format assumes one night. When the gap is a week or more:

- **State the window and the count** at the top: dates covered, streams covered, streams unreadable.
- **One card, not one per night.** The card stays portal-compatible (1–2 levers). Older material gets grouped into a line or two, not padded into separate cards.
- **Put the wider run in a separate file** whose filename does **not** match `????-??-??.md`, because `build_portal.py` globs that pattern and will try to parse it as a daily card and fail the build. Use `BRIEFING-2026-12-16.md`, not `2026-12-16-BRIEFING.md`. *(This run's briefing is misnamed for exactly this reason and is flagged in `AUDIT-2026-12-16.md` §6.)*
- **Prioritise by freshness within the window.** The newest two streams carry the live show; older ones only matter if they hold something the newer ones repeat.

---

## 6. Ledger

One line per run, appended, never edited:

```
YYYY-MM-DD | Play A; Play B | VOD ids used
```

Since the legacy hub (`(old)idea-desk`) is not present in this repository, the 11/19 dedup row must be honoured by name. Its two plays — `Mikey, Put That Down` and `Hog Rider Got Nerfed` — are recorded in `projects/validated-plays.md` under NEW; exclude them from the register, not from a folder that does not exist.

---

## 7. Failure modes, named

| Symptom | What it actually means | Do |
|---|---|---|
| `player` returns `captions: 0` | No track exists. Confirmed. | Record the gap, move on. Never quote from a description or chapters as if it were speech. |
| `timedtext` returns 200 with 0 bytes | Client context rejected | Switch client (`IOS` ↔ `ANDROID`), do not retry the same one |
| `get_transcript` returns 400 `FAILED_PRECONDITION` | Endpoint needs a signed context the browser has not got | Use the `player` + `timedtext` path above instead |
| Clicking "Show transcript" navigates away | The UI panel misbehaves in this browser | Use the endpoint; never rely on the panel |
| Portal build fails after adding a card | A dated extra matched the `????-??-??.md` glob, or a lever is missing a field | Rename the extra; fix the lever; a parse failure is real, not noise |