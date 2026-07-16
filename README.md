# Claude Fable 5 & Claude Mythos 5 - System Card Critical Analysis

Independent review of Anthropic's Claude Fable 5 and Claude Mythos 5 system
card, benchmarked against a 29-document corpus of frontier-model safety
disclosures. Prepared as a writing sample for Anthropic's the report team,
External Artifacts role.

## Start Here

- `deliverables/full-report.md` - comprehensive report: close review,
  comparative study, and production proposal.
- `deliverables/research-ops-writing sample-note.md` - one-page guide to what this
  repo demonstrates for the role.
- `comparison/operations/README.md` - launch-control artifacts: provenance audit,
  open-threads tracker, configuration matrix, and QA gates.
- `subject/analysis/system-card-review-memo.md` - core structural review of the
  subject card.
- `LOG.md` - project history and synthesis notes.

## Structure

```text
.
├── subject/                 Subject card under review
│   ├── chapters/            Extracted source text, split by chapter
│   ├── analysis/            Per-chapter analysis and synthesis memo
│   ├── figures/             Extracted visual assets
│   ├── metadata.json        Figure and chapter metadata
│   └── structure.json       Raw structural index
├── corpus/                  Reference system/safety cards, one directory per card
├── comparison/
│   ├── dimensions.md        13-dimension comparison rubric
│   ├── matrix.csv           Card x rubric scoring matrix
│   ├── findings/            Comparative findings writeups
│   ├── operations/          the report team launch-control artifacts
│   └── stats/               Re-runnable text-statistics pipeline and charts
├── deliverables/            Final report, article, and reader-facing note
├── context/                 External context documents
├── registry.json            Source of truth for corpus metadata
├── job-description.md       Role description used to shape the writing sample
└── LOG.md                   Master project log
```

## What This Demonstrates

- Close reading of a high-stakes technical safety document.
- Cross-card comparison across Anthropic, OpenAI, Google DeepMind, Meta, xAI,
  Microsoft AI, and Thinking Machines Lab.
- A re-runnable stats pipeline for length, topic, framing, evaluator, and rubric
  analysis.
- Research-operations controls for launch documents: result provenance, open
  threads, configuration-specific claims, and final QA gates.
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

Subject card: Claude Fable 5 & Claude Mythos 5 System Card, Anthropic, June 9,
2026.

## Disclaimer

This is an independent analysis. Source material is used for commentary,
critique, and comparison.
