#!/usr/bin/env python3
"""Build the single-file hash-routed Idea Desk portal from Markdown sources.

Stdlib only. MD stays canonical; index.html is disposable output.
Asserts the locked daily format so a truncated parse fails the build.
"""
from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
OUT = ROOT / "index.html"


def read(rel):
    p = ROOT / rel
    if not p.is_file():
        raise SystemExit("MISSING SOURCE: " + str(p))
    return p.read_text(encoding="utf-8")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: '<a href="%s">%s</a>' % (
            html.escape(m.group(2), quote=True).replace('"', "%22"), m.group(1)),
        s,
    )
    s = re.sub(r"<strong>OPEN([.:])?</strong>", r'<strong class="open">OPEN\1</strong>', s)
    s = re.sub(r"<strong>STATUS: OPEN", r'<strong class="open">STATUS: OPEN', s)
    return s


SPECIAL_START = ("```", "|", ">")


def md_to_html(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.lstrip().startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue
        if re.match(r"^#{1,4}\s", line):
            lvl = len(line) - len(line.lstrip("#"))
            out.append("<h%d>%s</h%d>" % (lvl, inline(line.lstrip("#").strip()), lvl))
            i += 1
            continue
        if re.match(r"^---+\s*$", line):
            out.append("<hr>")
            i += 1
            continue
        if line.lstrip().startswith("|"):
            rows = []
            while i < n and lines[i].lstrip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [
                [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", r.strip("|"))]
                for r in rows
            ]
            cells = [
                c for c in cells
                if not all(re.fullmatch(r":?-{2,}:?", x or "-") for x in c)
            ]
            if cells:
                t = "<table><thead><tr>"
                t += "".join("<th>%s</th>" % inline(c) for c in cells[0])
                t += "</tr></thead><tbody>"
                for r in cells[1:]:
                    t += "<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>"
                t += "</tbody></table>"
                out.append(t)
            continue
        if line.lstrip().startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(lines[i].lstrip()[1:].strip())
                i += 1
            out.append("<blockquote>" + inline(" ".join(buf)) + "</blockquote>")
            continue
        lm = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", line)
        if lm:
            tag = "ol" if re.match(r"^\d+\.", lm.group(1)) else "ul"
            items = []
            while i < n:
                im = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", lines[i])
                if not im:
                    break
                items.append("<li>" + inline(im.group(2)) + "</li>")
                i += 1
            out.append("<" + tag + ">" + "".join(items) + "</" + tag + ">")
            continue
        buf = []
        while (i < n and lines[i].strip()
               and not lines[i].lstrip().startswith(SPECIAL_START)
               and not re.match(r"^#{1,4}\s", lines[i])
               and not re.match(r"^---+\s*$", lines[i])
               and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i])):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append("<p>" + "<br>".join(inline(x) for x in buf) + "</p>")
        elif i < n:
            i += 1
    return "\n".join(out)


def parse_daily(text, source):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    starts = [i for i, l in enumerate(lines) if re.match(r"^SECOND RUN\b", re.sub(r"^#{1,4}\s*", "", l.strip()))]
    chunks = []
    if starts:
        if any(x.strip() for x in lines[:starts[0]]):
            chunks.append(("RUN 1", lines[:starts[0]]))
        for k, s in enumerate(starts):
            e = starts[k + 1] if k + 1 < len(starts) else len(lines)
            chunks.append((re.sub(r"^#{1,4}\s*", "", lines[s].strip()), lines[s + 1:e]))
    else:
        chunks.append(("RUN 1", lines))

    runs = []
    for label, chunk in chunks:
        def at(name):
            for j, l in enumerate(chunk):
                s = re.sub(r"^#{1,4}\s*", "", l.strip()).strip()
                if s == name:
                    return j
            return -1

        # 2026-11-19 standing directive: a rundown carries at most 2 levers.
        # Legacy cards (through 2026-11-18) keep the 5-play format; both parse.
        ip = at("2 LEVERS")
        legacy = False
        if ip == -1:
            ip = at("5 PLAYS")
            legacy = ip != -1
        ir, ib, ik, iq = (at(x) for x in ("THE READ", "1 BET", "1 KILL", "1 QUESTION"))
        if -1 in (ir, ib, ik, iq):
            raise SystemExit("%s [%s] missing a locked section" % (source, label))
        if ip == -1:
            # Home-desk format: no "2 LEVERS"/"5 PLAYS" marker; levers are
            # "## LEVER n — Title (NEW)" headings between THE READ and 1 BET.
            first_lever = next((j for j, l in enumerate(chunk)
                                if re.match(r"^LEVER\s*\d+\b", re.sub(r"^#{1,4}\s*", "", l.strip()))), -1)
            if first_lever == -1:
                raise SystemExit("%s [%s] missing a locked section" % (source, label))
            read_end, play_start = first_lever, ir + 1
        else:
            if not (ir < ip < ib < ik < iq):
                raise SystemExit("%s [%s] sections out of order" % (source, label))
            read_end, play_start = ip, ip + 1

        play_lines = chunk[play_start:ib]
        plays, j = [], 0
        while j < len(play_lines):
            # VOD levers lead with Receipt; culture-led levers lead with
            # Evidence (a dated source), never a fabricated transcript quote.
            m = re.match(r"^(Receipt|Evidence|Source):\s*(.*)$", play_lines[j].strip())
            if not m:
                j += 1
                continue
            t = j - 1
            while t >= 0 and not play_lines[t].strip():
                t -= 1
            title = play_lines[t].strip() if t >= 0 else "(untitled)"
            title = re.sub(r"^#{1,4}\s*", "", title).strip()
            title = re.sub(r"^LEVER\s*\d+\s*[—-]\s*", "", title).strip()
            title = re.sub(r"\s*\((?:NEW|VALIDATED|ONE-TIME)\)\s*$", "", title).strip()
            fields = {m.group(1): m.group(2)}
            k = j + 1
            while k < len(play_lines):
                fm = re.match(r"^(Why|Do|Energy|Cost):\s*(.*)$", play_lines[k].strip())
                if not fm:
                    break
                fields[fm.group(1)] = fm.group(2)
                k += 1
            required = {"Why", "Do", "Cost"} if legacy else {"Why", "Do", "Energy", "Cost"}
            missing = required - set(fields)
            if not ({"Receipt", "Evidence", "Source"} & set(fields)):
                missing.add("Receipt")
            if missing:
                raise SystemExit("%s [%s] '%s' missing %s" % (source, label, title, sorted(missing)))
            plays.append((title, fields))
            j = k
        if legacy:
            if len(plays) != 5:
                raise SystemExit("%s [%s] expected 5 plays, got %d" % (source, label, len(plays)))
        elif not 1 <= len(plays) <= 2:
            raise SystemExit("%s [%s] expected 1-2 levers, got %d" % (source, label, len(plays)))

        question = [l.strip() for l in chunk[iq + 1:] if l.strip() and not l.strip().startswith("COVERAGE NOTE:")]
        notes = [l.strip() for l in chunk if l.strip().startswith("COVERAGE NOTE:")]
        runs.append({
            "label": label,
            "legacy": legacy,
            "read": [l.strip() for l in chunk[ir + 1:read_end] if l.strip()],
            "plays": plays,
            "bet": [l.strip() for l in chunk[ib + 1:ik] if l.strip()],
            "kill": [l.strip() for l in chunk[ik + 1:iq] if l.strip()],
            "question": question,
            "notes": notes,
        })
    return runs


def load_marks(text):
    marks = {}
    for line in text.replace("\r\n", "\n").split("\n"):
        m = re.match(r"^-\s*MARK:\s*(.+?)\s*\|\s*TIER:\s*(VALIDATED|ONE-TIME|NEW)\s*$", line.strip())
        if m:
            marks[m.group(1).strip()] = m.group(2)
    if not marks:
        raise SystemExit("validated-plays.md has no MARK lines")
    return marks


def render_daily(runs, source, marks):
    parts = []
    for r in runs:
        parts.append('<div class="run">')
        parts.append('<div class="run-label">%s &middot; %s</div>' % (inline(r["label"]), inline(source)))
        parts.append('<div class="read"><h3>THE READ</h3>')
        parts.extend("<p>" + inline(x) + "</p>" for x in r["read"])
        parts.append("</div><h3>%s</h3><div class=\"plays\">" % ("5 PLAYS" if r["legacy"] else "2 LEVERS"))
        for title, f in r["plays"]:
            tier = marks.get(title.strip())
            badge = ('<span class="badge badge-%s">%s</span>' % (tier.lower().replace("-", ""), tier)) if tier else ""
            parts.append('<article class="play"><h4>' + inline(title) + badge + '</h4><dl>')
            for key in ("Receipt", "Evidence", "Source", "Why", "Do", "Energy", "Cost"):
                if key not in f:
                    continue
                parts.append("<dt>%s</dt><dd>%s</dd>" % (key, inline(f[key])))
            parts.append("</dl></article>")
        parts.append("</div>")
        for cls, name, key in (("bet", "1 BET", "bet"), ("kill", "1 KILL", "kill"), ("question", "1 QUESTION", "question")):
            parts.append('<section class="callout %s"><h3>%s</h3>' % (cls, name))
            parts.extend("<p>" + inline(x) + "</p>" for x in r[key])
            parts.append("</section>")
        if r["notes"]:
            parts.append('<aside class="note">' + "<br>".join(inline(x) for x in r["notes"]) + "</aside>")
        parts.append("</div>")
    return "\n".join(parts)


def first_heading(text):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "UNTITLED"


def slug(name):
    return re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-")


def main():
    css = (BUILD / "theme.css").read_text(encoding="utf-8")
    ledger = read("LEDGER.md")
    ledger_rows = [l for l in ledger.splitlines() if re.match(r"^\d{4}-\d{2}-\d{2}\s*\|", l)]
    if not ledger_rows:
        raise SystemExit("LEDGER has no rows")

    pages = []
    today_src = "TODAY.md"
    pages.append({"id": "home", "title": "TODAY", "kind": "BRIEFING / DEFAULT VIEW",
                  "src": today_src, "body": md_to_html(read(today_src))})
    desk_src = "index.md"
    pages.append({"id": "desk", "title": "THE DESK", "kind": "LANDING / INDEX",
                  "src": desk_src, "body": md_to_html(read(desk_src))})

    marks = load_marks(read("projects/validated-plays.md"))
    if marks.get("Sire Drew Augustus the Fifth") != "ONE-TIME":
        raise SystemExit("TIER CHECK FAILED: Sire Drew must be ONE-TIME, not a repeatable play")

    days = []
    day_files = sorted((ROOT).glob("????-??-??.md"), key=lambda p: p.name)
    for p in day_files:
        runs = parse_daily(read(p.name), p.name)
        days.append({"id": "day/" + p.stem, "title": p.stem,
                     "kind": "DAILY CARD / %d RUN(S)" % len(runs),
                     "src": p.name, "body": render_daily(runs, p.name, marks), "date": p.stem})
    pages.extend(days)

    projects = []
    project_files = sorted((ROOT / "projects").glob("*.md"), key=lambda p: p.name)
    for p in project_files:
        text = read("projects/" + p.name)
        projects.append({"id": "project/" + slug(p.stem), "title": first_heading(text),
                         "kind": "PROJECT FOLDER", "src": "projects/" + p.name,
                         "body": md_to_html(text)})
    pages.extend(projects)

    doc_text = read("HOW-TO-UPDATE.md")
    doc = {"id": "doc/how-to-update", "title": "HOW TO UPDATE", "kind": "SYSTEM DOC",
           "src": "HOW-TO-UPDATE.md", "body": md_to_html(doc_text)}
    pages.append(doc)

    rail = ['<div class="brand">THE DESK<small>(SlEEp) &middot; idea desk</small></div>']
    rail.append('<h4>Today</h4><a data-nav="home" href="#home">PLAYS + PLAN FOR TODAY</a>')
    rail.append('<a data-nav="desk" href="#desk">THE DESK / INDEX</a>')
    rail.append('<h4>Daily cards &middot; newest first</h4>')
    for p in reversed(days):
        rail.append('<a data-nav="%s" href="#%s">%s</a>' % (p["id"], p["id"], p["title"]))
    rail.append('<h4>Folders</h4>')
    for p in projects:
        rail.append('<a data-nav="%s" href="#%s">%s</a>' % (p["id"], p["id"], inline(p["title"])))
    rail.append('<h4>System</h4>')
    rail.append('<a data-nav="%s" href="#%s">HOW TO UPDATE</a>' % (doc["id"], doc["id"]))
    rail.append('<div class="stamp">MD is canonical.<br>HTML is output.<br>Arrows flip cards.<br>No invented history.</div>')

    sections = []
    for p in pages:
        sections.append(
            '<section class="page" data-id="%s" data-src="%s" data-title="%s">'
            '<h1>%s</h1><div class="kicker">%s &middot; source: %s</div>%s'
            '<p class="back"><a href="#home">&larr; BACK TO THE DESK</a></p></section>'
            % (p["id"], p["src"], inline(p["title"]), inline(p["title"]),
               p["kind"], inline(p["src"]), p["body"])
        )

    script = r"""
<script>
(function () {
  var pages = [].slice.call(document.querySelectorAll('.page'));
  var ids = pages.map(function (p) { return p.getAttribute('data-id'); });
  var byId = {};
  pages.forEach(function (p) { byId[p.getAttribute('data-id')] = p; });
  var prev = document.getElementById('prev');
  var next = document.getElementById('next');
  var src = document.getElementById('src');
  var crumb = document.getElementById('crumb');
  function go() {
    var id = decodeURIComponent(location.hash.replace(/^#/, ''));
    if (!byId[id]) { id = 'home'; }
    pages.forEach(function (p) { p.classList.toggle('active', p.getAttribute('data-id') === id); });
    [].slice.call(document.querySelectorAll('[data-nav]')).forEach(function (a) {
      a.classList.toggle('active', a.getAttribute('data-nav') === id);
    });
    var i = ids.indexOf(id);
    prev.href = i > 0 ? '#' + ids[i - 1] : '#';
    next.href = i < ids.length - 1 ? '#' + ids[i + 1] : '#';
    prev.classList.toggle('disabled', i <= 0);
    next.classList.toggle('disabled', i >= ids.length - 1);
    src.href = byId[id].getAttribute('data-src');
    crumb.textContent = (i + 1) + ' / ' + ids.length + '  ::  ' + byId[id].getAttribute('data-title');
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', go);
  document.addEventListener('keydown', function (e) {
    if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) { return; }
    var id = decodeURIComponent(location.hash.replace(/^#/, ''));
    var i = ids.indexOf(id);
    if (e.key === 'ArrowLeft' && i > 0) { location.hash = ids[i - 1]; }
    if (e.key === 'ArrowRight' && i < ids.length - 1) { location.hash = ids[i + 1]; }
  });
  go();
})();
</script>
"""

    doc_html = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
        "<title>The Desk &mdash; (SlEEp) idea desk</title>\n<style>\n" + css + "\n</style>\n</head>\n<body>\n"
        '<div class="layout"><nav class="rail">' + "\n".join(rail) + "</nav>"
        '<main class="main"><div class="topbar"><span class="crumb" id="crumb"></span>'
        '<a href="#home">HOME</a><a id="src" href="index.md">SOURCE .md</a></div>'
        + "\n".join(sections)
        + '<div class="pager"><a id="prev" href="#home">&larr; PREV</a>'
          '<a id="next" href="#home">NEXT &rarr;</a></div></main></div>'
        + script + "\n</body>\n</html>\n"
    )

    if "Sleep" in doc_html:
        raise SystemExit("BRAND CHECK FAILED: found 'Sleep'; brand is (SlEEp)")
    for p in pages:
        if 'data-id="%s"' % p["id"] not in doc_html:
            raise SystemExit("PAGE MISSING FROM OUTPUT: " + p["id"])

    OUT.write_text(doc_html, encoding="utf-8")
    plays = sum(len(r["plays"]) for d in days for r in parse_daily(read(d["src"]), d["src"]))
    print("OK  wrote %s (%d bytes)" % (OUT, len(doc_html.encode("utf-8"))))
    print("    pages=%d  daily=%d  projects=%d  ledger_rows=%d  plays=%d"
          % (len(pages), len(days), len(projects), len(ledger_rows), plays))


if __name__ == "__main__":
    main()
