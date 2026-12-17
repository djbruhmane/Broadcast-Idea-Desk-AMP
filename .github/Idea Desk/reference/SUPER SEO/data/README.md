# data/ — the VOD ledger

One row per VOD. This is the queryable record; the markdown files are the
narrative.

## `vods.csv`

| Column | Meaning | Honesty rule |
|---|---|---|
| `video_id` | YouTube ID | Exact, 11 chars |
| `publish_date` | `YYYY-MM-DD` | Local publish date as read |
| `night_name` | The show's name for the night | e.g. Blue Season, VET, Delayed Fate |
| `games` | What actually played, in order | Verified, not the title's claim |
| `title` | **Live** title (not proposed) | Re-read before writing |
| `title_chars` | Counted length | Never estimated |
| `desc_chars` | Counted length | Never estimated |
| `chapters` | Count | Parsing chapters only |
| `hashtags` | Count | 15 (Mode A) or 3–5 (Mode B) |
| `tags_count` | Number of tags | Count of comma-separated entries |
| `tags_raw_chars` | Raw joined length | No spaces after commas |
| `tags_studio` | Studio's own counter | `unknown` if not read; `~n` if estimated |
| `views` | At read time | `unknown` if not read |
| `impressions` | At read time | Integer; `K` expanded |
| `ctr_pct` | Percent | One decimal |
| `avd` | Average view duration `mm:ss` | `unknown` if not read |
| `viewed_pct` | Average percentage viewed | Integer |
| `status` | `applied` / `proposal_only` / `superseded` | Only `applied` may be called live |
| `package_file` | Source file | Repo-relative path |
| `notes` | The one thing a future reader needs | Include unverified stamps and conflicts |

**`unknown` is a valid value. An invented number is not.**

## `package.example.json`

A complete, checker-ready package. Copy it, replace the values, run:

```powershell
python tools/check_package.py data/package.example.json
```

Schema:

```json
{
  "video_id": "i-cLHOfiWmI",
  "publish_date": "2026-11-18",
  "phase": "vod",
  "mode": "B",
  "title": "…",
  "description": "…full text, title line first…",
  "tags": "comma,separated,tight",
  "hashtags": ["#drewdj4", "#sleepnightshow", "…"],
  "chapters": ["00:00:00 TUNE", "…"]
}
```

`mode` is `A` (15 hashtags, first three locked) or `B` (3–5, niche-first).

`phase` is `vod` (default) or `live`. A `vod` package must carry 3–6 chapters.
A `live` package may carry 0 chapters; the checker notes the absence and expects
them to be added after the stream. `--live` on the command line forces live
phase for a file that does not declare it.

## `package-live.example.json`

The pre-show/live example. `"phase": "live"`, 0 chapters, 949-char description,
35 tags / 437 raw, Mode B 5 hashtags. It passes:
`python tools/check_package.py data/package-live.example.json`.

Copy it for a scheduled or live page, replace the games and the title, then run
the checker. After the stream ends, add real chapters, switch `phase` to `vod`,
and re-run it before the VOD is treated as final.

## Adding a VOD

1. Add the row when the package is **applied**, not when proposed.
2. Re-read the live fields first; fill `unknown` where you did not read.
3. At 7–28 days, update `views`, `impressions`, `ctr_pct`, `avd`, `viewed_pct`.
4. Never edit a historical row to make a trend look better. Add a snapshot.
