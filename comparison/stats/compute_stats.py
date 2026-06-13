# ABOUTME: Computes per-card corpus statistics (size, density, framing, topics) for all
# ABOUTME: system cards in subject/ and corpus/, emitting comparison/stats/cards-stats.csv.

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Lines added by our extraction pipeline, not present in the source documents.
ADDED_LINE_RE = re.compile(r"^(# |Source:|<!-- page)", re.IGNORECASE)

WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9'\-.%]*")

TERM_PATTERNS = {
    # epistemic hedging
    "hedging": re.compile(
        r"\b(may|might|could|likely|unlikely|believe|approximately|roughly|appear(?:s|ed)?|uncertain|unclear|possibly)\b",
        re.IGNORECASE,
    ),
    # reassuring framing
    "reassurance": re.compile(
        r"\b(safe|safely|robust|comparable|no significant|did not find|low risk|well[- ]calibrated|confident)\b",
        re.IGNORECASE,
    ),
    # risk framing
    "risk": re.compile(
        r"\b(risk|risks|harm|harmful|dangerous|concern(?:s|ing)?|regress(?:ion|ed)?|worse|threat|vulnerab\w+)\b",
        re.IGNORECASE,
    ),
    # marketing / superlative language
    "superlatives": re.compile(
        r"\b(state[- ]of[- ]the[- ]art|industry[- ]leading|best[- ]in[- ]class|most (?:capable|advanced|intelligent|resilient)|cutting[- ]edge|to date)\b",
        re.IGNORECASE,
    ),
    # numeric tokens (quantitative density)
    "numeric": re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*%?(?![\w])"),
    # first-person organizational voice
    "self_reference": re.compile(r"\b(we|our|ours)\b", re.IGNORECASE),
    # intra-document navigation
    "cross_reference": re.compile(r"(?:\bsee (?:section|chapter|appendix|table|figure)\b|§)", re.IGNORECASE),
    # topic profiles
    "topic_cbrn": re.compile(r"\b(cbrn|biolog\w+|chemical|nuclear|radiolog\w+|bioweapon\w*|pathogen\w*|uplift)\b", re.IGNORECASE),
    "topic_cyber": re.compile(r"\b(cyber\w*|exploit\w*|capture[- ]the[- ]flag|ctf|malware|penetration)\b", re.IGNORECASE),
    "topic_alignment": re.compile(r"\b(alignment|misalign\w+|deceptio\w+|deceptive|scheming|sycophan\w+|sandbagg?\w*|reward hack\w*)\b", re.IGNORECASE),
    "topic_welfare": re.compile(r"\b(welfare|distress|valence|moral status|wellbeing|well-being)\b", re.IGNORECASE),
    "topic_agentic": re.compile(r"\b(agentic|agent[s]?\b|prompt injection|computer use|tool use)\b", re.IGNORECASE),
    "topic_redteam": re.compile(r"\bred[- ]?team\w*\b", re.IGNORECASE),
    "topic_jailbreak": re.compile(r"\bjailbreak\w*\b", re.IGNORECASE),
    "topic_persuasion": re.compile(r"\b(persua\w+|manipulat\w+|influence operation\w*)\b", re.IGNORECASE),
}

EVALUATORS = [
    "UK AISI", "US AISI", "CAISI", "METR", "Apollo", "Gray Swan", "Irregular",
    "SecureBio", "Pattern Labs", "FAR.AI", "Andon Labs", "Eleos", "Browserbase",
    "Panoplia", "Microsoft AI Red Team",
]


def strip_added_lines(text: str) -> str:
    """Remove header/marker lines added by our extraction pipeline."""
    return "\n".join(l for l in text.splitlines() if not ADDED_LINE_RE.match(l))


def words_of(text: str) -> int:
    return len(WORD_RE.findall(text))


def per_1k(count: int, words: int) -> float:
    return round(count * 1000.0 / words, 2) if words else 0.0


def count_pattern(text: str, pattern: re.Pattern) -> int:
    return len(pattern.findall(text))


def analyze_text(text: str) -> dict:
    """Compute raw counts for one document's full text (already stripped)."""
    m = {"words": words_of(text), "chars": len(text)}
    m["est_tokens"] = round(m["words"] * 4 / 3)  # ~0.75 words/token heuristic
    for key, pat in TERM_PATTERNS.items():
        m[key] = count_pattern(text, pat)
    tokens_lower = [w.lower() for w in WORD_RE.findall(text)]
    m["type_token_ratio"] = round(len(set(tokens_lower)) / len(tokens_lower), 4) if tokens_lower else 0.0
    m["evaluator_mentions"] = sum(text.count(e) for e in EVALUATORS)
    m["evaluators_named"] = sum(1 for e in EVALUATORS if e in text)
    return m


def card_dirs() -> list[tuple[str, Path, dict]]:
    """(card_id, chapters_dir, registry_entry) for subject + corpus, ordered by date."""
    reg = json.loads((ROOT / "registry.json").read_text())
    out = [(reg["subject"]["id"], ROOT / "subject" / "chapters", reg["subject"])]
    for e in reg["corpus"]:
        out.append((e["id"], ROOT / "corpus" / e["id"] / "chapters", e))
    return out


def pages_of(entry: dict, card_id: str) -> int | None:
    if entry.get("pages"):
        return entry["pages"]
    meta_path = ROOT / "corpus" / card_id / "metadata.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text())
        return meta.get("pages")
    return None


def main() -> None:
    rows = []
    for card_id, chap_dir, entry in card_dirs():
        files = sorted(chap_dir.glob("*.md"))
        if not files:
            print(f"WARN: no chapters for {card_id}", file=sys.stderr)
            continue
        text = strip_added_lines("\n".join(f.read_text(errors="replace") for f in files))
        m = analyze_text(text)
        pages = pages_of(entry, card_id)
        row = {
            "card_id": card_id,
            "vendor": entry["vendor"],
            "published": entry["published"],
            "pages": pages or "",
            "chapters": len(files),
            "words": m["words"],
            "est_tokens": m["est_tokens"],
            "words_per_page": round(m["words"] / pages, 1) if pages else "",
            "type_token_ratio": m["type_token_ratio"],
            "numeric_per_1k": per_1k(m["numeric"], m["words"]),
            "hedging_per_1k": per_1k(m["hedging"], m["words"]),
            "reassurance_per_1k": per_1k(m["reassurance"], m["words"]),
            "risk_per_1k": per_1k(m["risk"], m["words"]),
            "framing_ratio": round(m["reassurance"] / m["risk"], 3) if m["risk"] else "",
            "superlatives_per_1k": per_1k(m["superlatives"], m["words"]),
            "self_ref_per_1k": per_1k(m["self_reference"], m["words"]),
            "xref_per_1k": per_1k(m["cross_reference"], m["words"]),
            "evaluators_named": m["evaluators_named"],
            "evaluator_mentions": m["evaluator_mentions"],
        }
        topics = {k: v for k, v in m.items() if k.startswith("topic_")}
        topic_total = sum(topics.values()) or 1
        for k, v in topics.items():
            row[f"{k}_per_1k"] = per_1k(v, m["words"])
            row[f"{k}_share"] = round(v / topic_total, 3)
        rows.append(row)

    out_path = ROOT / "comparison" / "stats" / "cards-stats.csv"
    with out_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {out_path} ({len(rows)} cards)")


if __name__ == "__main__":
    main()
