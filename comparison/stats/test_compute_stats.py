# ABOUTME: Tests for compute_stats.py — the corpus statistics pipeline.
# ABOUTME: Run with: uv run python comparison/stats/test_compute_stats.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from compute_stats import (
    strip_added_lines,
    words_of,
    per_1k,
    count_pattern,
    TERM_PATTERNS,
    analyze_text,
)


def test_strip_added_lines():
    raw = (
        "# 3. Safeguards (pp. 45-78)\n"
        "Source: card.pdf\n"
        "<!-- page 45 -->\n"
        "Real content line one.\n"
        "Another real line with 42 numbers.\n"
    )
    out = strip_added_lines(raw)
    assert "Safeguards" not in out, "H1 header we added must be stripped"
    assert "Source:" not in out
    assert "<!-- page" not in out
    assert "Real content line one." in out


def test_words_of():
    assert words_of("Three little words") == 3
    assert words_of("") == 0
    assert words_of("hyphen-ated counts once") == 3


def test_per_1k():
    assert per_1k(5, 1000) == 5.0
    assert per_1k(5, 0) == 0.0
    assert per_1k(3, 2000) == 1.5


def test_count_pattern_hedging():
    text = "The model may exhibit issues. It could regress. We believe it is roughly safe."
    n = count_pattern(text, TERM_PATTERNS["hedging"])
    assert n == 4, f"expected may/could/believe/roughly = 4, got {n}"


def test_count_pattern_numeric():
    text = "Accuracy was 91.5% on 35 benchmarks in 2026."
    n = count_pattern(text, TERM_PATTERNS["numeric"])
    assert n == 3, f"expected 3 numeric tokens, got {n}"


def test_analyze_text_basic():
    text = "We evaluated CBRN risks. The model may be safe. Red team found 3 jailbreak paths. We assess cyber risk."
    m = analyze_text(text)
    assert m["words"] > 0
    assert m["topic_cbrn"] >= 1
    assert m["topic_cyber"] >= 1
    assert m["hedging"] >= 1
    assert m["numeric"] == 1
    assert m["self_reference"] == 2  # two "We"


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"{len(fns)} tests passed")
