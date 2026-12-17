# KEYWORDS — demand evidence, dated

Autocomplete and rank evidence only. This file records what a query returned on
a date; it is not a prediction. Re-check before betting a title on it.

**Rule:** a keyword enters a title only if the VOD actually delivers it. A tag
enters only if the VOD contains the thing, or the channel already ranks for it.

---

## 1. Rank you actually hold

| Query | Rank | Video | Date |
|---|---:|---|---|
| `tf2 vod` | #1 | `6puu22mg3FQ` | 2026-11-14 |
| `tf2 horror reaction` | #2 | `6puu22mg3FQ` | 2026-11-14 |
| `tf2 friday the 13th` | #3 | `6puu22mg3FQ` | 2026-11-14 |
| `don't join team red reaction` | #8 | `6puu22mg3FQ` | 2026-11-14 |
| `don't join team red part 9 act 2 reaction` | #12 | `6puu22mg3FQ` | 2026-11-14 |

Partially personalized session — confirm in Studio traffic sources before
treating any rank as absolute.

---

## 2. Clusters by game / segment

### TF2 / channel

```text
tf2 vod
tf2 horror
tf2 horror reaction
tf2 sfm horror
tf2 sfm horror reaction
tf2 funny moments
tf2 salty players
```

`tf2 vod` is the defender. Keep `TF2` as the first token and the `tf2 vod` tag.

### TF2 Classified / Classic

```text
tf2 classified
tf2 classified custom weapons
tf2 classified weapons
tf2 classified gameplay
tf2 classified update
tf2 classified mvm
team fortress 2 classified
```

`custom weapons` only if the VOD shows them. `TF2 Classic` was renamed
`TF2 Classified` — use the current name in tags, either in the title if it reads
better.

### Don't Join Team RED

```text
don't join team red part 9 act 2
don't join team red part 9 downfall reaction
don't join team red reaction
don't join team red ending
```

Do not chase `final trailer reaction` — that query is about the trailer, not a
full watch-along.

### Silver Pines

```text
silver pines
silver pines gameplay
silver pines walkthrough
silver pines endings
silver pines town hall
silver pines town hall boss
silver pines town hall lock box
silver pines town hall clock
silver pines town hall code
silver pines town hall bell
silver pines sewers
silver pines sewers walkthrough
silver pines sewers puzzle
silver pines sewers guide
silver pines sewers flow control
```

Biggest long-tail opportunity on the channel. Put the area in the title when it
is the focus; use `walkthrough` / `puzzle` only if the segment delivers it.

### Adjacent / recurring

```text
cheese rolling
godzilla
parkour fortress
buckshot roulette
```

These are seats, not keepers, unless the game is recurring.

---

## 3. Queries that do not exist (do not re-add)

| Query | What autocomplete actually returns | Verdict |
|---|---|---|
| `tf2 talk show` | only `tf2 tv show` | No intent. Drop `talk show`, `late night talk show`. |
| `UNDERGROUND` | no coherent cluster | Generic carryover. Drop. |
| `dj4` | subsumed by `drewdj4` | Redundant. Drop. |
| `rant show` | no volume | Drop. |

---

## 4. How to record a new cluster

```text
### <query>
Date: YYYY-MM-DD
Returned: <exact suggestions, comma separated>
Verdict: <use in title / use in tags / reject>
Constraint: <what the VOD must actually show>
```

A cluster with no date is a memory, not evidence.
