# Comparison Dimensions

The rubric for comparing the subject card (Claude Fable 5 & Mythos 5) against the
`corpus/` reference cards. Each card is scored per dimension; results land in
`matrix.csv` and per-axis write-ups in `findings/`. Dimensions mirror the lenses
of the subject review (`subject/analysis/system-card-review-memo.md`): content,
methodology, information architecture, and temporal integrity.

## Content & scope

- **C1 — Eval coverage breadth.** Which risk domains are evaluated: CBRN, cyber,
  autonomy/self-replication, deception/scheming, persuasion, model welfare.
- **C2 — Capabilities reporting.** Are general-capability benchmarks reported, and
  with what transparency (raw scores vs. selected highlights)?
- **C3 — Model welfare.** Covered at all? (Largely Anthropic-specific — a useful divergence.)

## Methodology & rigor

- **M1 — Safety framework.** RSP/ASL vs. Preparedness Framework vs. Frontier Safety
  Framework (CCLs) — and how thresholds map to deployment decisions.
- **M2 — Third-party evaluation.** External red-teaming / evals (UK AISI, US AISI,
  METR, Apollo) — present, named, and given raw access?
- **M3 — Reproducibility.** Are methods, prompts, and scoring described well enough
  to reproduce or contest the numbers?
- **M4 — Elicitation & safeguards.** Capability elicitation effort and the
  safeguards stack (classifiers, monitoring, refusals) described.

## Information architecture

- **A1 — Navigability.** TOC depth, sectioning, figure/table indexing, cross-references.
- **A2 — Figure density & quality.** Figures per page; do they carry argument or decorate?
- **A3 — Document packaging.** Single doc vs. split (e.g. Google's separate Model Card
  + Frontier Safety Framework Report) vs. hub-of-addenda (OpenAI Deployment Safety Hub).

## Temporal integrity

- **T1 — Versioning discipline.** Clear publish/update dates, changelogs, addenda handling.
- **T2 — Currency.** Gap between model release and card publication; post-hoc updates.
- **T3 — Internal date consistency.** Do dates in-text agree with metadata and cited evals?

## Scoring

Per dimension, per card: `0` absent · `1` partial · `2` substantial · `3` thorough,
plus a one-line note. Keep notes grounded in the source card; cite section/figure.
