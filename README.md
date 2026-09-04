# Frontier System Cards, Reviewed Across Seven Labs

Independent market study of frontier-model safety disclosure: every system
card, addendum, and variant card published by Anthropic, OpenAI, Google
DeepMind, Meta, xAI, Microsoft AI, and Thinking Machines Lab from May 2025 to
September 2026 — 31 scored documents on one 13-dimension rubric — with
Anthropic's Claude Fable 5 & Claude Mythos 5 system card as the anchor case
study.

## Start Here

- `deliverables/full-report.md` - the flagship report: the market (vendor
  scoreboard, genre evolution, five packaging genres, per-lab profiles), the
  anchor case study, and a production proposal for the next card at any lab.
- `deliverables/x-article.md` - short-form article: the scoreboard, the
  state-in-prose diagnosis, and the 84-day successor experiment.
- `comparison/findings/03-successor-comparison.md` - the anchor card scored
  30/39 against its own successor's 37/39: which diagnosed defects were fixed
  in one cycle, and which persisted.
- `comparison/operations/README.md` - launch-control artifacts: provenance audit,
  open-threads tracker, configuration and evaluation-environment registers, and
  QA gates.
- `context/2026-07-openai-hugging-face-eval-incident.md` - preliminary
  post-publication incident context used to extend the reports without changing
  the scored corpus.
- `LOG.md` - project history and synthesis notes.

## Structure

```text
.
├── subject/                 Anchor case-study card (Claude Fable 5 / Mythos 5)
│   ├── chapters/            Extracted source text, split by chapter
│   ├── analysis/            Per-chapter analysis and synthesis memo
│   ├── figures/             Extracted visual assets
│   ├── metadata.json        Figure and chapter metadata
│   └── structure.json       Raw structural index
├── corpus/                  Reference cards (30 docs, one directory per card)
├── comparison/
│   ├── dimensions.md        13-dimension comparison rubric
│   ├── matrix.csv           Card x rubric scoring matrix
│   ├── findings/            Comparative findings writeups
│   ├── operations/          Launch-control artifacts
│   ├── network/             Disclosure dependency-graph pipeline
│   └── stats/               Re-runnable text-statistics pipeline and charts
├── deliverables/            Flagship report and article
├── context/                 External context documents
├── registry.json            Source of truth for corpus metadata
└── LOG.md                   Master project log
```

## What This Demonstrates

- Market-wide comparison across seven labs and 31 scored documents, May 2025
  to September 2026, including the anchor card's direct successor and the
  corpus's first open-weights card.
- Close reading of a high-stakes technical safety document as an anchor case
  study: the best card in the field, its diagnosed defect family, and the
  84-day natural experiment that fixed most of it.
- A re-runnable stats pipeline for length, topic, framing, evaluator, and rubric
  analysis.
- Operational controls for launch documents: result provenance, open threads,
  configuration-specific claims, evaluation-environment attestations,
  post-publication incident linkage, and final QA gates.
- Editorial judgment aimed at making frontier safety research legible without
  flattening uncertainty.

## Key Commands

```bash
uv run python comparison/stats/test_compute_stats.py
uv run python comparison/stats/compute_stats.py
uv run --with matplotlib --with adjustText python comparison/stats/plot_stats.py
python comparison/network/plot_dependency_graph.py
```

## Source

Anchor case-study card: Claude Fable 5 & Claude Mythos 5 System Card,
Anthropic, June 9, 2026. All 31 primary sources — plus four registered
releases with no published report — are catalogued in `registry.json`.

## Disclaimer

This is an independent analysis. Source material is used for commentary,
critique, and comparison.
