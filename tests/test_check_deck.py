"""Fixture tests for scripts/check-deck.py."""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
SCRIPT = HERE.parent / "scripts" / "check-deck.py"

spec = importlib.util.spec_from_file_location("check_deck", SCRIPT)
check_deck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_deck)

NAMES = FIXTURES / "app-names.txt"


def run(deck, names=NAMES, strict=False):
    """Run every rule on a deck path and return the report."""
    return check_deck.run_checks(
        Path(deck), check_deck.ROOT, check_deck.PROJECT, Path(names), strict
    )


def fails(report, rule):
    return [r for r in report if r[0] == "FAIL" and r[2] == rule]


def fixture_rule(name, rule):
    return fails(run(FIXTURES / name), rule)


def test_passing_deck_has_no_failure():
    report = run(FIXTURES / "passing.md")
    assert [r for r in report if r[0] == "FAIL"] == []


def test_count_low_fails():
    assert fixture_rule("count-low.md", "count")


def test_count_passes_at_38():
    assert not fails(run(FIXTURES / "passing.md"), "count")


def test_count_high_fails(tmp_path):
    deck = tmp_path / "big.md"
    body = "\n---\n".join(["# S\n\n<!--\n[src: general]\nx\n-->"] * 86)
    deck.write_text("---\nmarp: true\n---\n\n" + body)
    assert fails(run(deck), "count")


def test_note_missing_fails():
    result = fixture_rule("note-missing.md", "note")
    assert result and result[0][1] == 14


def test_note_without_tag_line_fails():
    assert fixture_rule("note-no-tag.md", "note")


def test_note_words_over_limit_fails():
    assert fixture_rule("words-long.md", "words")


def test_arc_out_of_order_fails():
    assert fixture_rule("arc-order.md", "arc")


def test_arc_two_part_gap_fails():
    messages = [r[3] for r in fixture_rule("arc-gap.md", "arc")]
    assert any("not consecutive" in m for m in messages)


def test_arc_tag_in_section_3_fails():
    messages = [r[3] for r in fixture_rule("arc-section3.md", "arc")]
    assert any("section 3" in m for m in messages)


def test_arc_unknown_part_fails(tmp_path):
    text = (FIXTURES / "passing.md").read_text().replace("arc 1 · abstract", "arc 1 · prologue", 1)
    deck = tmp_path / "d.md"
    deck.write_text(text)
    assert any("unknown" in r[3] for r in fails(run(deck), "arc"))


def test_anchor_duplicate_fails():
    assert fixture_rule("duplicate-anchor.md", "anchor")


def test_anchor_unknown_link_fails():
    result = fixture_rule("anchor-unknown.md", "anchor")
    assert "nav-s4" in result[0][3]


def test_path_missing_src_fails_and_names_path():
    result = fixture_rule("path-src-missing.md", "path")
    assert "no-such/SKILL.md" in result[0][3]


def test_path_missing_asset_fails_and_names_path():
    result = fixture_rule("path-asset-missing.md", "path")
    assert "assets/missing.png" in result[0][3]


def test_char_outside_allowlist_fails():
    assert fixture_rule("char-arrow.md", "char")


def test_char_shortcode_fails():
    assert "smile" in fixture_rule("char-shortcode.md", "char")[0][3]


def test_char_allowlist_passes(tmp_path):
    text = (FIXTURES / "passing.md").read_text().replace("Placeholder: stage text.", "A → B …", 1)
    deck = tmp_path / "d.md"
    deck.write_text(text)
    assert not fails(run(deck), "char")


def test_notebody_double_dash_fails():
    assert fixture_rule("notebody-dashes.md", "notebody")


def test_bullet_seventh_fails():
    assert fixture_rule("bullet-seven.md", "bullet")


def test_bullet_index_links_are_exempt():
    assert not fails(run(FIXTURES / "passing.md"), "bullet")


def test_toolref_out_of_order_fails():
    assert fixture_rule("toolref-order.md", "toolref")


def test_toolref_confirmed_with_placeholder_fails():
    assert fixture_rule("toolref-confirmed.md", "toolref")


def test_toolref_unconfirmed_passes_and_is_listed():
    report = run(FIXTURES / "passing.md")
    assert not fails(report, "toolref")
    info = [r for r in report if r[0] == "INFO"]
    assert len(info) == 4


@pytest.mark.parametrize(
    "old,new",
    [
        ("## zellij", "zellij"),
        ("**Use when**:", "**Use for**:"),
        ("**Status**: unconfirmed", "**Status**: maybe"),
    ],
)
def test_toolref_malformed_fails(tmp_path, old, new):
    deck = tmp_path / "d.md"
    deck.write_text((FIXTURES / "passing.md").read_text().replace(old, new, 1))
    assert fails(run(deck), "toolref")


def test_appname_match_fails_whole_word_case_insensitive():
    result = fixture_rule("appname-match.md", "appname")
    assert result and "Acme" in result[0][3]


def test_appname_substring_does_not_match(tmp_path):
    deck = tmp_path / "d.md"
    deck.write_text((FIXTURES / "passing.md").read_text().replace("Placeholder: stage text.", "Acmeville", 1))
    assert not fails(run(deck), "appname")


def test_appname_missing_list_fails_and_names_path(tmp_path):
    missing = tmp_path / "none.txt"
    result = fails(run(FIXTURES / "passing.md", names=missing), "appname")
    assert str(missing) in result[0][3]


def test_appname_empty_list_warns():
    report = run(FIXTURES / "passing.md", names=FIXTURES / "empty-names.txt")
    assert [r for r in report if r[0] == "WARN"]
    assert not fails(report, "appname")


def test_appname_empty_list_fails_when_strict():
    report = run(FIXTURES / "passing.md", names=FIXTURES / "empty-names.txt", strict=True)
    assert fails(report, "appname")


def test_main_exit_codes_and_report(capsys):
    args = ["--names", str(NAMES)]
    assert check_deck.main([str(FIXTURES / "passing.md")] + args) == 0
    code = check_deck.main([str(FIXTURES / "duplicate-anchor.md")] + args)
    out = capsys.readouterr().out
    assert code == 1
    assert "slide 4 [anchor]" in out and "nav-s1" in out


def test_main_defaults_to_project_deck(capsys):
    code = check_deck.main(["--names", str(NAMES)])
    assert code == 0
    assert "0 failure(s)" in capsys.readouterr().out


def test_split_deck_without_front_matter():
    front, slides = check_deck.split_deck("# A\n---\n# B")
    assert front == "" and len(slides) == 2


HEADER = "<!-- header: '<b>Part</b>' -->\n"
NOTE = "<!--\n[src: general]\nBody.\n-->\n"


def note_report(slide_text):
    _, slides = check_deck.split_deck("# S\n\n" + slide_text)
    report = []
    check_deck.check_notes(slides, report)
    return slides[0], fails(report, "note")


def test_header_comment_with_note_passes():
    slide, result = note_report(HEADER + NOTE)
    assert len(slide.notes) == 1
    assert not result


def test_header_comment_alone_fails_missing_note():
    slide, result = note_report(HEADER)
    assert slide.notes == []
    assert result and "0 notes" in result[0][3]
