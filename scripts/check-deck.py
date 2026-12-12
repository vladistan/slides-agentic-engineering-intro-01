#!/usr/bin/env python3
"""Check a Marp deck against the I-7 rule list.

Usage: check-deck.py [DECK] [--strict] [--root DIR] [--project DIR] [--names FILE]
Exit code 0 when no rule fails, 1 otherwise.
"""

import argparse
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
ROOT = PROJECT.parent
NAMES = ROOT / ".claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/app-names.txt"

PARTS = ["abstract", "orientation", "complication", "evaluation", "resolution", "coda"]
ARC_SECTIONS = {1: {1}, 2: {2, 3, 6}, 3: {7, 8}, 4: {9}}
ALLOWED = set("·–—×→←↑↓…“”‘’")
SRC_WORDS = {"user", "credit", "general"}
TOOL_FIELDS = ["What", "Use when", "Source", "Status"]
WORD_LIMIT = 60
BULLET_LIMIT = 6
COUNT_RANGE = (35, 85)

TAG_RE = re.compile(
    r"^(?:\[arc (\d) · (\w+)(?: \+ (\w+))?\] )?\[src: ([^\]]+)\]\s*$"
)
COMMENT_RE = re.compile(r"<!--(.*?)-->", re.S)
ANCHOR_RE = re.compile(r'<a id="([^"]+)"></a>')
LINK_RE = re.compile(r'(?:href="|\]\()#(nav-[\w-]*)')
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
SHORTCODE_RE = re.compile(r"(?<![\w/]):[a-z0-9_+\-]+:(?![\w/])")
BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$")
NAV_ONLY_RE = re.compile(r"^\[[^\]]*\]\(#nav-[\w-]*\)$")


class Slide:
    def __init__(self, number, text):
        self.number = number
        self.text = text
        comments = COMMENT_RE.findall(text)
        self.classes = set()
        self.notes = []
        for body in comments:
            stripped = body.strip()
            if stripped.startswith("_class:"):
                self.classes.update(stripped[len("_class:"):].split())
            elif stripped.startswith("header:"):
                continue
            else:
                self.notes.append(stripped)
        self.body = COMMENT_RE.sub("", text)
        self.section = 0


def split_deck(text):
    """Return (front matter, slides). Slides are numbered from 1."""
    front = ""
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                front = "\n".join(lines[1:i])
                lines = lines[i + 1:]
                break
    chunks, current = [], []
    for line in lines:
        if line.strip() == "---":
            chunks.append("\n".join(current))
            current = []
        else:
            current.append(line)
    chunks.append("\n".join(current))
    slides = [Slide(n, c) for n, c in enumerate(chunks, 1)]
    section = 0
    for slide in slides:
        m = re.search(r'<a id="nav-s(\d+)"></a>', slide.text)
        if m:
            section = int(m.group(1))
        slide.section = section
    return front, slides


def fail(report, slide, rule, text):
    report.append(("FAIL", slide, rule, text))


def check_count(slides, report):
    counted = [s for s in slides if s.section < 10]
    low, high = COUNT_RANGE
    if not low <= len(counted) <= high:
        fail(report, 0, "count", f"{len(counted)} counted slides, need {low} to {high}")


def parse_tag(slide):
    """Return the tag match of the slide note, or None."""
    if len(slide.notes) != 1:
        return None
    return TAG_RE.match(slide.notes[0].split("\n", 1)[0].strip())


def check_notes(slides, report):
    for s in slides:
        if len(s.notes) != 1:
            fail(report, s.number, "note", f"{len(s.notes)} notes, need exactly one")
            continue
        first, _, track = s.notes[0].partition("\n")
        if not TAG_RE.match(first.strip()):
            fail(report, s.number, "note", f"no valid tag line: {first.strip()}")
        words = len(track.split())
        if words > WORD_LIMIT:
            fail(report, s.number, "words", f"{words} words, limit {WORD_LIMIT}")
        if "--" in track:
            fail(report, s.number, "notebody", "note body holds --")


def check_arcs(slides, report):
    parts = {}
    for s in slides:
        m = parse_tag(s)
        if not m or not m.group(1):
            continue
        arc, first, second = int(m.group(1)), m.group(2), m.group(3)
        names = [first] + ([second] if second else [])
        if arc not in ARC_SECTIONS or s.section not in ARC_SECTIONS[arc]:
            fail(report, s.number, "arc", f"arc {arc} tag in section {s.section}")
        if any(n not in PARTS for n in names):
            fail(report, s.number, "arc", f"unknown arc part in {names}")
            continue
        if second and PARTS.index(second) != PARTS.index(first) + 1:
            fail(report, s.number, "arc", f"{first} + {second} is not consecutive")
        parts.setdefault(arc, []).extend(n for n in names if n in PARTS)
    for arc, seq in sorted(parts.items()):
        merged = [p for i, p in enumerate(seq) if i == 0 or seq[i - 1] != p]
        want = PARTS if "coda" in merged else PARTS[:-1]
        if merged != want:
            fail(report, 0, "arc", f"arc {arc} parts {merged} differ from {PARTS}")


def check_anchors(front, slides, report):
    seen = {}
    for s in slides:
        for anchor in ANCHOR_RE.findall(s.text):
            if anchor in seen:
                fail(report, s.number, "anchor", f"duplicate id {anchor}")
            seen[anchor] = s.number
    for number, text in [(0, front)] + [(s.number, s.text) for s in slides]:
        for link in LINK_RE.findall(text):
            if link not in seen:
                fail(report, number, "anchor", f"link to unknown id {link}")


def check_paths(slides, root, project, report):
    for s in slides:
        m = parse_tag(s)
        if m:
            for value in (v.strip() for v in m.group(4).split(",")):
                if value not in SRC_WORDS and not (root / value).exists():
                    fail(report, s.number, "path", f"src path missing: {root / value}")
        for ref in IMAGE_RE.findall(s.body):
            if ref.startswith("assets/") and not (project / ref).exists():
                fail(report, s.number, "path", f"asset missing: {project / ref}")


def check_text(slides, report):
    for s in slides:
        bad = sorted({c for c in s.text if ord(c) > 127 and c not in ALLOWED})
        if bad:
            fail(report, s.number, "char", f"disallowed characters {''.join(bad)}")
        for code in SHORTCODE_RE.findall(s.text):
            fail(report, s.number, "char", f"shortcode {code}")


def check_bullets(slides, report):
    for s in slides:
        count = 0
        for line in s.body.split("\n"):
            m = BULLET_RE.match(line)
            if m and not NAV_ONLY_RE.match(m.group(1).strip()):
                count += 1
        if count > BULLET_LIMIT:
            fail(report, s.number, "bullet", f"{count} bullets, limit {BULLET_LIMIT}")


def check_toolrefs(slides, report):
    for s in slides:
        if "toolref" not in s.classes:
            continue
        body = s.body
        heading = re.search(r"^## (.+)$", body, re.M)
        if not heading:
            fail(report, s.number, "toolref", "no ## heading")
            continue
        pos = [heading.start()]
        for field in TOOL_FIELDS:
            m = re.search(rf"^\*\*{field}\*\*:", body, re.M)
            if not m:
                fail(report, s.number, "toolref", f"missing field {field}")
                break
            pos.append(m.start())
        else:
            if pos != sorted(pos):
                fail(report, s.number, "toolref", "fields out of order")
                continue
            status = re.search(r"^\*\*Status\*\*:\s*(\S+)", body, re.M).group(1)
            name = heading.group(1).strip()
            if status == "confirmed":
                if "To be confirmed" in body:
                    fail(report, s.number, "toolref", f"{name} confirmed with placeholder")
            elif status == "unconfirmed":
                report.append(("INFO", s.number, "toolref", f"unconfirmed entry {name}"))
            else:
                fail(report, s.number, "toolref", f"status {status} not allowed")


def check_app_names(slides, names_path, strict, report):
    if not names_path.is_file():
        fail(report, 0, "appname", f"name list missing: {names_path}")
        return
    names = [n.strip() for n in names_path.read_text().splitlines() if n.strip()]
    if not names:
        kind = "FAIL" if strict else "WARN"
        report.append((kind, 0, "appname", f"name list empty: {names_path}"))
        return
    for s in slides:
        for name in names:
            if re.search(rf"(?<!\w){re.escape(name)}(?!\w)", s.text, re.I):
                fail(report, s.number, "appname", f"app name {name}")


def run_checks(deck, root, project, names_path, strict):
    front, slides = split_deck(deck.read_text())
    report = []
    check_count(slides, report)
    check_notes(slides, report)
    check_arcs(slides, report)
    check_anchors(front, slides, report)
    check_paths(slides, root, project, report)
    check_text(slides, report)
    check_bullets(slides, report)
    check_toolrefs(slides, report)
    check_app_names(slides, names_path, strict, report)
    return report


def main(argv=None):
    p = argparse.ArgumentParser(description="Check a Marp deck against the I-7 rules.")
    p.add_argument("deck", nargs="?", default=str(PROJECT / "slides.md"))
    p.add_argument("--strict", action="store_true", help="fail on an empty name list")
    p.add_argument("--root", default=str(ROOT), help="workspace root for src paths")
    p.add_argument("--project", default=str(PROJECT), help="folder holding assets/")
    p.add_argument("--names", default=str(NAMES), help="app name list")
    args = p.parse_args(argv)
    report = run_checks(
        Path(args.deck), Path(args.root), Path(args.project), Path(args.names), args.strict
    )
    for kind, number, rule, text in report:
        print(f"{kind} slide {number} [{rule}] {text}")
    failures = [r for r in report if r[0] == "FAIL"]
    print(f"{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
