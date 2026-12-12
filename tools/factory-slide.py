"""Rebuild the Agentic Factory slide in slides.md.

Writes the slide's inline SVG graph and the bubble keyframes in the style
block. Run from the project folder: `just factory`.
"""

from __future__ import annotations

import itertools
import math
import re
from pathlib import Path

DECK = Path(__file__).resolve().parent.parent / "slides.md"
TITLE = "# Agentic Factory"
RED = "#c0392b"
GREY = "#6f93a8"
SPEED = 142.5  # bubble speed, SVG units per second
PAUSE = 1.6  # seconds a bubble rests inside an agent

ICONS = {
    "book": '<path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/>',
    "arch": '<rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/>'
    '<rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M48 24v8H40M32 32v10M16 24v8h10"/>',
    "doc": '<path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18"/>',
    "plan": '<rect x="12" y="10" width="40" height="48" rx="4"/><rect x="24" y="5" width="16" height="10" rx="2"/>'
    '<path d="M20 26l3 3 5-6M34 27h12M20 40l3 3 5-6M34 41h12"/>',
    "flow": '<circle cx="12" cy="32" r="7"/><circle cx="32" cy="32" r="7"/><circle cx="52" cy="32" r="7"/>'
    '<path d="M19 32h6M39 32h6"/>',
    "state": '<circle cx="32" cy="32" r="22"/><circle cx="32" cy="32" r="8"/>',
    "wrench": '<path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/>',
}
KINDS = {
    "skill": ("#cfe6f2", "#00678f", "SKILL", "book"),
    "agent": ("#fff", "#009edb", "AGENT", None),
    "state": ("#e9f2f8", "#445b6b", "STATE", "state"),
}
NOTE = (
    "One prompt: continue with phase 3. The workflow state calls a skill, which reads the plan and picks the step. "
    "A skill launches the code agent, which uses a template and a pattern. The verify and test agents send work "
    "back until it passes. The tests join. The commit skill calls the git agent, and control returns."
)


def marker(ident: str, colour: str) -> str:
    return (
        f'<marker id="{ident}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
        f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{colour}"/></marker>'
    )


def flow(d: str) -> str:
    return f'<path class="aw" d="{d}"/>'


def rework(d: str) -> str:
    return (
        f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6" '
        'marker-end="url(#ar)"/>'
    )


def uses(d: str) -> str:
    return f'<path d="{d}" fill="none" stroke="{GREY}" stroke-width="2.5" marker-end="url(#ag)"/>'


def text(x: float, y: float, label: str, size: int = 15, colour: str = "#445b6b", anchor: str = "middle",
         weight: int = 700) -> str:
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
        f'style="font-size:{size}px;font-weight:{weight};fill:{colour}">{label}</text>'
    )


def node(x: int, y: int, w: int, kind: str, name: str, h: int = 58) -> str:
    fill, tag_colour, tag, icon = KINDS[kind]
    if kind == "agent":
        pic = f'<image href="assets/characters/robot.png" x="{x + 6}" y="{y + 7}" width="44" height="44"/>'
    else:
        pic = f'<svg class="pg" x="{x + 10}" y="{y + 11}" width="36" height="36" viewBox="0 0 64 64">{ICONS[icon]}</svg>'
    return (
        f'<rect class="nd" x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}"/>{pic}'
        + text(x + 58, y + 22, tag, 13, tag_colour, "start", 800)
        + text(x + 58, y + 45, name, 19, "#0b3447", "start")
    )


def harness(x: int, y: int, w: int, icon: str, label: str) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="#fbfdff" stroke="{GREY}" '
        f'stroke-width="2" stroke-dasharray="5 4"/>'
        f'<svg class="pg" x="{x + 10}" y="{y + 7}" width="22" height="22" viewBox="0 0 64 64">{ICONS[icon]}</svg>'
        + text(x + 40, y + 24, label, 16, "#445b6b", "start")
    )


def graph() -> str:
    g = "<defs>" + marker("ar", RED) + marker("ag", GREY) + "</defs>"
    g += (
        '<rect class="nd" x="4" y="90" width="150" height="56" rx="12" fill="#fff"/>'
        '<text class="mono" x="79" y="114" text-anchor="middle" style="font-size:15px">continue with</text>'
        '<text class="mono" x="79" y="135" text-anchor="middle" style="font-size:15px">phase 3</text>'
        '<image href="assets/characters/zelda.png" x="22" y="158" width="110" height="110"/>'
        '<rect x="170" y="6" width="1064" height="510" rx="16" fill="none" stroke="#8fb3c7" stroke-width="3" '
        'stroke-dasharray="10 8"/>'
        f'<svg class="pg" x="186" y="14" width="30" height="30" viewBox="0 0 64 64">{ICONS["flow"]}</svg>'
    )
    g += text(224, 35, "WORKFLOW", 15, "#445b6b", "start", 800)
    # Row 1 runs left to right.
    g += flow("M132 213H154V125H196")
    g += node(196, 96, 170, "state", "implement") + flow("M366 125H430")
    g += node(430, 96, 180, "skill", "next-task") + flow("M610 125H690")
    g += harness(430, 34, 180, "plan", "Plan: phase 3") + uses("M520 70V90")
    g += '<rect x="690" y="96" width="270" height="58" rx="10" fill="#00678f"/>'
    g += text(825, 118, "STEP", 13, "#cfe6f2", "middle", 800) + text(825, 141, "Add dark theme button", 19, "#fff")
    # The add-feature skill sits above the agent loop and points down into it.
    g += flow("M960 125H1124V156") + node(1034, 156, 180, "skill", "add-feature") + flow("M1124 214V316")
    # Row 2 runs right to left, low and to the right.
    g += node(958, 316, 180, "agent", "code-agent") + flow("M958 345H893")
    g += node(708, 316, 185, "agent", "verify-agent")
    g += harness(980, 250, 128, "doc", "Template") + uses("M1044 286V310")
    g += harness(848, 250, 120, "arch", "Pattern") + uses("M961 286V310") + uses("M860 286V310")
    g += rework("M800 374V398H1018V382") + text(909, 416, "fix", 15, RED)
    # Fan-out and fan-in sit on one level, either side of the test agents.
    g += flow("M708 345H673") + flow("M673 345L629 311") + flow("M673 345L629 379")
    g += node(429, 282, 200, "agent", "test-front") + node(429, 350, 200, "agent", "test-back")
    g += flow("M429 311L385 345") + flow("M429 379L385 345")
    g += rework("M393 354V428H1068V382") + text(760, 446, "tests fail", 15, RED)
    g += '<circle cx="673" cy="345" r="9" fill="#009edb"/><circle cx="385" cy="345" r="9" fill="#009edb"/>'
    # Commit sits level with the tests, beside the human; its git agent hangs below.
    g += flow("M385 345H350") + node(190, 316, 160, "skill", "commit")
    g += flow("M270 374V440") + node(190, 440, 185, "agent", "git-agent")
    g += harness(430, 451, 128, "wrench", "Tool: git") + uses("M430 469H381")
    g += flow("M190 345H77V270") + text(128, 366, "done", 15)
    return g


def walk(steps: list[tuple]) -> tuple[list, list, dict, float, float]:
    """Turn move, pause and mark steps into points, (time, distance) frames and named times."""
    points: list[tuple[float, float]] = []
    frames: list[tuple[float, float]] = []
    marks: dict[str, float] = {}
    clock = 0.0
    dist = 0.0
    for step in steps:
        if step[0] == "to":
            x, y = step[1], step[2]
            if points:
                leg = math.hypot(x - points[-1][0], y - points[-1][1])
                dist += leg
                clock += leg / SPEED
            points.append((x, y))
            frames.append((clock, dist))
        elif step[0] == "pause":
            clock += step[1]
            frames.append((clock, dist))
        else:
            marks[step[1]] = clock
    return points, frames, marks, clock, dist


def keyframes(name: str, frames: list[tuple[float, str]], total: float) -> str:
    out: list[str] = []
    last = None
    for clock, props in frames:
        key = f"{clock / total * 100:.3f}%"
        if key == last:
            continue
        last = key
        out.append(f"{key} {{ {props} }}")
    return f"@keyframes {name} {{ " + " ".join(out) + " }"


def bubbles() -> tuple[str, str]:
    """Bubble A walks the whole route; bubble B is the second branch at each fan-out."""

    def to(x: float, y: float) -> tuple:
        return ("to", x, y)

    def pause(seconds: float = PAUSE) -> tuple:
        return ("pause", seconds)

    def mark(name: str) -> tuple:
        return ("mark", name)

    code = [to(1048, 345), pause()]
    verify = [to(800, 345), pause()]
    fix = [to(800, 398), to(1018, 398), to(1018, 345), pause(), *verify]
    b_points = [(673, 345), (629, 311), (529, 311), (429, 311), (385, 345)]
    legs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in itertools.pairwise(b_points)]
    to_test = legs[0] + legs[1]
    b_total = sum(legs)

    def tests(n: int) -> list[tuple]:
        return [to(673, 345), mark(f"fan{n}"), to(629, 379), to(529, 379), pause(), to(429, 379), to(385, 345),
                mark(f"join{n}")]

    def b_arrival(marks: dict[str, float], n: int) -> float:
        return marks[f"fan{n}"] + to_test / SPEED + PAUSE + (b_total - to_test) / SPEED

    route = [to(132, 213), to(154, 213), to(154, 125), to(1124, 125), to(1124, 345)]
    route += [*code, *verify, *fix, *fix, *tests(1)]
    marks = walk(route)[2]
    route += [pause(max(0.0, b_arrival(marks, 1) - marks["join1"]) + 0.4)]
    route += [to(393, 360), to(393, 428), to(1068, 428), to(1068, 345), pause(), *verify, *tests(2)]
    marks = walk(route)[2]
    route += [pause(max(0.0, b_arrival(marks, 2) - marks["join2"]) + 0.4)]
    route += [to(270, 345), to(270, 469), pause(), to(494, 469), pause(1.0), to(270, 469), to(270, 345), to(77, 345),
              to(77, 276), pause(2.5)]
    a_points, a_frames, marks, total, a_total = walk(route)

    def b_state(dist: float, opacity: int) -> str:
        return f"offset-distance:{dist / b_total * 100:.3f}%; opacity:{opacity}"

    b_frames: list[tuple[float, str]] = [(0, b_state(0, 0))]
    for n in (1, 2):
        start = marks[f"fan{n}"]
        arrive = b_arrival(marks, n)
        b_frames += [
            (start, b_state(0, 0)),
            (start + 0.02, b_state(0, 1)),
            (start + to_test / SPEED, b_state(to_test, 1)),
            (start + to_test / SPEED + PAUSE, b_state(to_test, 1)),
            (arrive, b_state(b_total, 1)),
            (arrive + 0.3, b_state(b_total, 0)),
            (arrive + 0.4, b_state(0, 0)),
        ]
    b_frames.append((total, b_state(0, 0)))
    a_css = [(clock, f"offset-distance:{dist / a_total * 100:.3f}%") for clock, dist in a_frames]

    def path(points: list) -> str:
        return "M" + " L".join(f"{x} {y}" for x, y in points)

    css = (
        "  /* bub-start */\n"
        "  .dg .bub { offset-rotate:0deg; fill:#fbfdff; stroke:#00678f; stroke-width:4.5; }\n"
        f"  .dg .bubA {{ offset-distance:0%; animation:bubA {total:.1f}s linear infinite; }}\n"
        f"  .dg .bubB {{ offset-distance:0%; opacity:0; animation:bubB {total:.1f}s linear infinite; }}\n"
        f"  {keyframes('bubA', a_css, total)}\n"
        f"  {keyframes('bubB', b_frames, total)}\n"
        "  /* bub-end */\n"
    )
    svg = (
        f'<circle class="bub bubB" r="11" style="offset-path:path(&quot;{path(b_points)}&quot;)"/>'
        f'<circle class="bub bubA" r="11" style="offset-path:path(&quot;{path(a_points)}&quot;)"/>'
    )
    return svg, css


def main() -> None:
    deck = DECK.read_text()
    bubble_svg, bubble_css = bubbles()
    slide = (
        f'{TITLE}\n\n<div class="dg" style="margin:-22px -58px 0"><svg viewBox="0 0 1240 524">'
        f"{graph()}{bubble_svg}</svg></div>\n\n<!--\n"
        "[src: general, .claude/skills/daily-workflow/SKILL.md, .claude/patterns/MANIFEST.md]\n"
        f"{NOTE}\n-->"
    )
    start = deck.index(TITLE)
    end = deck.index("\n---\n", start)
    deck = deck[:start] + slide + deck[end:]
    # Marker ids must be unique in the built HTML, so they carry the slide number.
    number = deck[:start].count("\n---\n")
    head, body = deck[:start], deck[start:]
    cut = body.index("\n---\n")
    this, rest = body[:cut], body[cut:]
    for ident in ("ar", "ag"):
        this = this.replace(f'id="{ident}"', f'id="{ident}{number}"').replace(f"url(#{ident})", f"url(#{ident}{number})")
    deck = head + this + rest
    deck = re.sub(r"  /\* bub-start \*/.*?/\* bub-end \*/\n", "", deck, flags=re.DOTALL)
    anchor = deck.index("  .strip {")
    DECK.write_text(deck[:anchor] + bubble_css + deck[anchor:])


if __name__ == "__main__":
    main()
