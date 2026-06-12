# CLAUDE.md

Critical analysis of Anthropic's **Claude Fable 5 & Claude Mythos 5 System Card** (June 9, 2026), benchmarked against a corpus of other frontier-model cards. Prose-only project — no code, no build, no tests. See @README.md for purpose and disclaimer.

Built as a writing sample for Anthropic's **the editorial role** role (@job-description.md) — the cross-artifact consistency, editorial precision, and accuracy-guarding this analysis demonstrates map directly to that job's responsibilities.

## Layout

- `subject/` — the card under review (Fable 5 / Mythos 5).
  - `chapters/` — source card split into markdown (`00-cover` … `10-appendix`). Read-only source; don't edit.
  - `analysis/` — per-chapter reviews + `subject/analysis/system-card-review-memo.md` (synthesis — START HERE).
  - `figures/` — 152 PNGs, `fig_PAGE_IDX_WxH.png`. `metadata.json` super-TOC/figure index. `structure.json` raw structure.
- `corpus/` — reference cards for comparison, one dir per card (`{vendor}-{model}_{YYYY-MM}/`), each mirroring the subject schema: `card.md` (initial-pass review), `chapters/` (full text mechanically split from the source PDF), `metadata.json`. Source PDFs + raw `.txt` are local-only (gitignored).
- `comparison/` — the cross-card deliverable: @comparison/dimensions.md (rubric), `matrix.csv` (card × dimension scores), `findings/` (per-axis write-ups).
- @registry.json — catalog of every card (vendor, date, framework, URL, acquisition status). Source of truth for what exists and what's been acquired.
- @LOG.md — master analysis log, findings synthesis, project history.

## Working notes

- Source of truth is the card text (`subject/chapters/`, `corpus/*/`); analysis cites it. Quote and critique primary sources, never alter them.
- Query JSON indexes (`registry.json`, `metadata.json`) and `matrix.csv` with `jq`/csv tools rather than grepping.
- Keep `analysis/` and `comparison/` claims grounded in source cards — cite card id + section/figure.
- Comparison rubric lives in @comparison/dimensions.md; score 0–3 per dimension with a grounded one-line note.
- After completing analysis work, update @LOG.md and the relevant `status` in @registry.json.
