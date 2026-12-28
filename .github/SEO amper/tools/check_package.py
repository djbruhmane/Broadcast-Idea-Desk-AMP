#!/usr/bin/env python3
"""Validate a (SlEEp) Night Show package before it is pasted into Studio.

Usage:
    python tools/check_package.py data/package.example.json
    python tools/check_package.py data/package.example.json --strict
    python tools/check_package.py data/package-live.example.json
    python tools/check_package.py data/package-live.example.json --live

`--live` (or `"phase": "live"` in the JSON) allows a pre-show package with no
chapters yet. VOD packages still require 3-6 chapters.

Exit codes:
    0  pass (warnings may still print)
    1  one or more contract errors
    2  file or JSON problem

The checker is deliberately strict about counts and order, and deliberately
silent about taste. It cannot see the video, so it cannot verify claims.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

CANON_TITLE_TOKEN = "Fortress 2"
BRAND = "(SlEEp)"
BANNED_TITLE_TOKENS = ["(SIEEp)", "#"]
BANNED_TAGS = {
    "dj4",
    "rant show",
    "talk show",
    "late night talk show",
    "lets play",
    "underground",
}
CORE_HASHTAGS_A = [
    "#drewdj4",
    "#sleepnightshow",
    "#trollshow",
    "#comedyshow",
    "#funnygaming",
    "#gamingmemes",
    "#videorequests",
    "#musicrequests",
    "#songrequests",
    "#varietystreamer",
    "#internetculture",
    "#latenightgaming",
]
EXACT_LINKS = [
    "https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1",
    "https://streamelements.com/drewdj45/tip",
    "https://www.twitch.tv/drewdj4",
    "https://djbruhmane.github.io/",
]
TAG_BUDGET_MIN = 34
TAG_BUDGET_MAX = 37
RAW_BUDGET_MAX = 447
STUDIO_RATIO = (1.10, 1.14)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.notes: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)


def check_title(title: str, r: Report) -> None:
    n = len(title)
    r.note(f"title: {n} chars")
    if n > 100:
        r.error(f"title is {n} chars; hard max is 100")
    for token in BANNED_TITLE_TOKENS:
        if token in title:
            r.error(f"title contains banned token {token!r}")
    # 2026-12-03: title order is funky-name first (Drew, 2026-11-24).
    # The old "must start with TF2" check rejected every v7 house title.
    if "Fortress 2 " + BRAND not in title:
        r.error(f"title is missing the house pattern 'Fortress 2 {BRAND}'")
    if BRAND not in title:
        r.error(f"title is missing the brand token {BRAND!r}")
    if title.count(":") != 1:
        r.error(f"title must contain exactly one colon; found {title.count(':')}")
    if BRAND in title and title.find(BRAND) > title.find(":"):
        r.error("the brand token must sit before the colon")
    if title.count("  ") > 0:
        r.error("title contains a double space")
    first60 = title[:60]
    if CANON_TITLE_TOKEN not in first60:
        r.error(f"first 60 chars do not contain {CANON_TITLE_TOKEN!r}")
    if BRAND not in first60:
        r.error("first 60 chars do not contain the brand token")
    if n > 0 and first60 == title:
        r.note("title fits inside the 60-char mobile cutoff")
    r.note(f"title first 60: {first60!r}")


def check_description(desc: str, title: str, hashtags: list[str], r: Report) -> None:
    n = len(desc)
    r.note(f"description: {n} chars")
    if n > 5000:
        r.error(f"description is {n} chars; hard max is 5,000")
    if n < 600:
        r.warn("description is under 600 chars; check for a missing hook or chapters")

    lines = desc.splitlines()
    first = lines[0].strip() if lines else ""
    if first != title:
        r.error("description line 1 must equal the title exactly")
        r.note(f"  line 1: {first!r}")

    for link in EXACT_LINKS:
        if link not in desc:
            r.error(f"description is missing the exact link: {link}")

    order = [
        "GOD BLESS",
        "AYO YO YO!",
        # Live fields ship both **TL;DR:** and *TL;DR:*; accept either.
        "TL;DR:",
        "#drewdj4",
    ]
    positions = [desc.find(marker) for marker in order]
    if any(p < 0 for p in positions):
        missing = [m for m, p in zip(order, positions) if p < 0]
        r.error(f"description block markers missing: {missing}")
    elif positions != sorted(positions):
        r.error("description block order is wrong (must be links -> points -> site -> TL;DR -> hashtags)")
    # 2026-12-28 (D-017): new pages carry the site as REDEEMER: in the link
    # block (before AYO YO YO!); older pages carry it after the point block.
    site = desc.find("https://djbruhmane.github.io/")
    gb = desc.find("GOD BLESS")
    tldr = desc.find("TL;DR:")
    if site < 0 or gb < 0 or tldr < 0 or not (gb < site < tldr):
        r.error("site URL must sit between GOD BLESS and TL;DR (REDEEMER: in the link block for new pages)")
    elif site < desc.find("AYO YO YO!"):
        r.note("site URL uses the REDEEMER link-block form (D-017)")

    tail = [ln.strip() for ln in lines if ln.strip()]
    if tail:
        last = tail[-1]
        expected = " ".join(hashtags)
        if last != expected:
            r.error("last non-empty line must be the hashtag block, in order")
            r.note(f"  last line:  {last!r}")
            r.note(f"  expected:   {expected!r}")
        else:
            r.note("hashtag block is the last line, in order")

    if "(SIEEp)" in desc:
        r.error("description contains '(SIEEp)' (capital I)")
    if "#SlEEp" in desc:
        r.error("description contains '#SlEEp' (wrong hashtag token)")

    snippet = desc[:150]
    r.note(f"snippet (first 150): {snippet!r}")
    remainder = 150 - len(first) - 2
    if remainder <= 0:
        r.warn("title line alone fills the 150-char snippet; the hook is invisible")
    else:
        r.note(f"hook visible in snippet: {remainder} chars after the title + blank line")


def check_tags(raw: str, r: Report) -> None:
    tags = raw.split(",")
    tags = [t for t in tags if t != ""]
    n = len(tags)
    raw_len = len(raw)
    r.note(f"tags: {n} entries, {raw_len} raw chars")
    if raw_len > RAW_BUDGET_MAX:
        r.warn(f"raw tag string is {raw_len}; target max is {RAW_BUDGET_MAX}")
    if not (TAG_BUDGET_MIN <= n <= TAG_BUDGET_MAX):
        r.warn(f"tag count {n} is outside the working band {TAG_BUDGET_MIN}-{TAG_BUDGET_MAX}")
    if any(t != t.strip() for t in tags):
        r.error("tags contain leading/trailing spaces (paste tight, no spaces after commas)")
    lowered = [t.lower() for t in tags]
    dupes = sorted({t for t in lowered if lowered.count(t) > 1})
    if dupes:
        r.error(f"duplicate tags: {dupes}")
    for t in tags:
        if len(t) > 60:
            r.error(f"tag is {len(t)} chars (likely a paste error): {t[:40]!r}")
    banned = sorted(BANNED_TAGS.intersection(lowered))
    if banned:
        r.warn(f"no-demand tags present: {banned}")
    if "god" in lowered and "loves" in lowered and "og" in lowered:
        r.note("set dressing God,Loves,OG present (first cut if Studio reads over 500)")
    lo, hi = (round(raw_len * STUDIO_RATIO[0]), round(raw_len * STUDIO_RATIO[1]))
    r.note(f"Studio estimate: ~{lo}-{hi}/500 (verify the field's own counter)")


def check_hashtags(hashtags: list[str], mode: str, r: Report) -> None:
    n = len(hashtags)
    r.note(f"hashtags: {n} ({mode})")
    if any(not h.startswith("#") for h in hashtags):
        r.error("every hashtag must start with '#'")
    if len(set(hashtags)) != n:
        r.error("duplicate hashtags")
    if "#SlEEp" in hashtags:
        r.error("'#SlEEp' is banned; use '#sleepnightshow'")
    if n >= 16:
        r.error("16+ hashtags void the entire block")
    if mode.upper() == "A":
        if n != 15:
            r.error(f"Mode A requires exactly 15 hashtags; found {n}")
        if hashtags[:3] != CORE_HASHTAGS_A[:3]:
            r.error("Mode A first three must be #drewdj4 #sleepnightshow #trollshow")
        if hashtags[:12] != CORE_HASHTAGS_A:
            r.error("Mode A core 12 are out of order")
    elif mode.upper() == "B":
        if not (3 <= n <= 5):
            r.error(f"Mode B requires 3-5 hashtags; found {n}")
        if hashtags[:2] != ["#drewdj4", "#sleepnightshow"]:
            r.error("Mode B first two must be #drewdj4 #sleepnightshow")
    else:
        r.error(f"mode must be 'A' or 'B'; found {mode!r}")


def parse_stamp(value: str) -> tuple[int | None, bool]:
    """Return (seconds, is_hh_mm_ss). Accepts MM:SS and HH:MM:SS."""
    parts = value.split(":")
    if len(parts) == 3:
        if not all(len(p) == 2 and p.isdigit() for p in parts):
            return None, True
        h, mi, s = (int(x) for x in parts)
        if mi > 59 or s > 59:
            return None, True
        return h * 3600 + mi * 60 + s, True
    if len(parts) == 2:
        if not all(len(p) == 2 and p.isdigit() for p in parts):
            return None, False
        mi, s = (int(x) for x in parts)
        if s > 59:
            return None, False
        return mi * 60 + s, False
    return None, False


def check_chapters(chapters: list[str], r: Report, live: bool = False) -> None:
    n = len(chapters)
    r.note(f"chapters: {n}" + (" (live: none expected)" if live and n == 0 else ""))
    if live and n == 0:
        r.note("live package: chapters intentionally absent; add 3-5 after the stream")
        return
    if live:
        r.warn("live package has chapters; chapters are a post-stream edit")
    if not (3 <= n <= 6):
        r.error(f"chapter count {n} is outside 3-6")
    seconds: list[int] = []
    for index, ch in enumerate(chapters):
        parts = ch.split(" ", 1)
        stamp = parts[0]
        label = parts[1].strip() if len(parts) > 1 else ""
        secs, padded = parse_stamp(stamp)
        if secs is None:
            r.error(f"chapter stamp is not a valid MM:SS or HH:MM:SS: {ch!r}")
            continue
        if not padded and not (index == 0 and stamp == "00:00"):
            r.warn(f"chapter stamp is MM:SS, not zero-padded HH:MM:SS: {ch!r}")
        if not label:
            r.error(f"chapter has no label: {ch!r}")
        if label.lower() in {"tf2 time", "video uhh"}:
            r.warn(f"placeholder chapter label: {ch!r}")
        seconds.append(secs)
    if seconds:
        if seconds[0] != 0:
            r.error("first chapter must start at 00:00:00")
        for prev, cur in zip(seconds, seconds[1:]):
            if cur <= prev:
                r.error("chapters are not strictly ascending")
            elif cur - prev < 10:
                r.error("chapters are less than 10 seconds apart")


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = Path(argv[1])
    strict = "--strict" in argv[2:]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: file not found: {path}")
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON in {path}: {exc}")
        return 2

    required = ["video_id", "title", "description", "tags", "hashtags", "mode"]
    missing = [k for k in required if k not in data]
    if missing:
        print(f"ERROR: missing keys: {missing}")
        return 2

    phase = "live" if "--live" in argv[2:] else data.get("phase", "vod")
    if phase not in {"vod", "live"}:
        print(f"ERROR: phase must be 'vod' or 'live'; found {phase!r}")
        return 2
    if phase == "vod" and "chapters" not in data:
        print("ERROR: missing keys: ['chapters'] (required for phase 'vod')")
        return 2

    r = Report()
    r.note(f"phase: {phase}")
    check_title(data["title"], r)
    check_description(data["description"], data["title"], data["hashtags"], r)
    check_tags(data["tags"], r)
    check_hashtags(data["hashtags"], data["mode"], r)
    check_chapters(data.get("chapters", []), r, live=(phase == "live"))

    vid = data.get("video_id", "?")
    status = data.get("status", "unknown")
    print(f"\n=== package check: {vid} ({status}) ===")
    for line in r.notes:
        print(f"  note  {line}")
    for line in r.warnings:
        print(f"  WARN  {line}")
    for line in r.errors:
        print(f"  FAIL  {line}")

    if r.errors:
        print(f"\nRESULT: FAIL - {len(r.errors)} error(s), {len(r.warnings)} warning(s)")
        return 1
    if strict and r.warnings:
        print(f"\nRESULT: FAIL (strict) - {len(r.warnings)} warning(s)")
        return 1
    print(f"\nRESULT: PASS - 0 errors, {len(r.warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
