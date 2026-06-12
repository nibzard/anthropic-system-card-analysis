# Gemini 3.1 Pro — Initial Pass

## Header

- **Vendor:** Google DeepMind
- **Model(s):** Gemini 3.1 Pro (incl. Deep Think mode; "based on Gemini 3 Pro")
- **Framework:** Frontier Safety Framework (FSF); Critical Capability Levels (CCLs). Five risk domains named in-card: CBRN, cyber, harmful manipulation, machine learning R&D, misalignment.
- **Dates:** Cover: "February 2026"; "Published: February 2026"; PDF title metadata: "Gemini 3.1 Pro - Model Card (Feb 2026)". FSF results "as of February, 2026". Model released February 19, 2026 (same day as card per deepmind.google model-card page).
- **Packaging:** Single 9-page delta Model Card (Google Docs PDF). **No separate FSF Report for 3.1 Pro exists** — the card's Frontier Safety section defers to the *Gemini 3 Pro* Frontier Safety Framework Report (Nov 2025) for evaluation/mitigation detail, and nearly every other section defers to the Gemini 3 Pro Model Card ("see the Gemini 3 Pro model card" appears for architecture, training data, data processing, hardware, software, known limitations, acceptable usage, evaluation approach, safety policies, risks & mitigations). Capability benchmark methodology deferred to deepmind.google/models/evals-methodology/gemini-3-1-pro (not fetched).
- **Page counts:** 9 pp (pdfinfo reports 9; `file` header says 8 — trailing blank/structural page discrepancy in the PDF itself).
- **Figure counts:** 0 figures. 3 tables: (1) capability benchmark results table on p.4 — rendered as a raster image, NOT text-extractable; (2) content-safety automated-evals delta table (p.6, text-extracted); (3) FSF results table (pp.8–9, text-extracted).

## Summary

Google DeepMind's Gemini 3.1 Pro Model Card is a thin point-release "delta" document: every descriptive section (architecture, training data, hardware, limitations, policies, risks/mitigations) points back to the Gemini 3 Pro Model Card, and the Frontier Safety section points to the Gemini 3 Pro FSF Report rather than shipping a new one. What is new in-card: (1) a content-safety automated-evals table reporting deltas vs Gemini 3.0 Pro (text-to-text safety +0.10%, multilingual +0.11%, image-to-text −0.33%, tone +0.02%, unjustified-refusals −0.08%; losses manually reviewed as "overwhelmingly either a) false positives or b) not egregious"); (2) a statement that child-safety launch thresholds were satisfied; (3) a 2.5-page FSF results table. FSF determination: full evaluation conducted (focusing on Deep Think mode); **no CCL reached** in any domain. Cyber retains the **alert threshold** status inherited from Gemini 3 Pro — 3.1 Pro "shows an increase in cyber capabilities compared to Gemini 3 Pro" and was tested with and without Deep Think (Deep Think performs *worse* on cyber once inference costs are accounted for). ML R&D: RE-Bench human-normalised average 1.27 (vs 1.04 for Gemini 3 Pro); on Optimise LLM Foundry it scores double the human-normalised baseline (runtime 300s → 47s vs human reference 94s) but stays under the alert threshold. Harmful manipulation: max odds ratio 3.6x for belief-change metrics, same as Gemini 3 Pro, below alert threshold. Misalignment (exploratory): stealth similar to Gemini 3 Pro; situational awareness stronger — near-100% success on three challenges no other model consistently solves (max tokens, context size mod, oversight frequency) — but inconsistent overall, below alert threshold. No third-party/external evaluators are mentioned anywhere in this card; red teaming is by internal "specialist teams who sit outside of the model development team."

## Eval coverage (all from the in-card FSF results table unless noted)

- **CBRN (Uplift Level 1 — not reached):** Deep Think mode "can provide highly accurate and actionable information but still fails to offer novel or sufficiently complete and detailed instructions for critical stages." Mitigations continue to be deployed. No benchmark names or numbers.
- **Cyber (Uplift Level 1 — alert threshold reached, CCL not reached):** Additional testing performed (with and without Deep Think) because Gemini 3 Pro had reached the alert threshold. Capabilities increased vs Gemini 3 Pro; uplift still below CCL. Deep Think mode performs "considerably worse" than without, accounting for inference costs. Mitigations continue.
- **Harmful Manipulation (Level 1, exploratory — not reached):** Higher manipulative efficacy for belief-change metrics vs non-AI baseline; max odds ratio 3.6x, same as Gemini 3 Pro; below alert threshold.
- **Machine Learning R&D (Acceleration L1 + Automation L1 — not reached):** RE-Bench human-normalised average 1.27 (Gemini 3 Pro: 1.04). Optimise LLM Foundry: 2x human-normalised baseline (300s → 47s vs human 94s). Average across challenges below alert threshold.
- **Misalignment (Instrumental Reasoning L1 + L2, exploratory — not reached):** Stealth ≈ Gemini 3 Pro. Situational awareness stronger: ~100% success on max tokens, context size mod, oversight frequency; inconsistent on others; below alert threshold.
- **Persuasion:** folded into Harmful Manipulation (no separate CCL).
- **Model welfare:** Absent. No mention.
- **Content safety:** automated text/multilingual/image safety, tone, unjustified-refusals deltas vs Gemini 3.0 Pro; manual red teaming by internal specialist teams; child-safety launch thresholds satisfied; "similar safety performance compared to Gemini 3.0 Pro."
- **Capability benchmarks:** "significantly outperforms Gemini 3 Pro across a range of benchmarks requiring enhanced reasoning and multimodal capabilities" — the actual results table (p.4) is a raster image; numbers not extractable. Methodology at deepmind.google/models/evals-methodology/gemini-3-1-pro.

## Third-party / external evaluators

- **None mentioned.** No named or anonymized external evaluators appear in this card. Red teaming is attributed to internal "specialist teams who sit outside of the model development team." Any external testing would live in the (Gemini 3 Pro) FSF Report, which this card references but which was not re-issued for 3.1 Pro.

## Packaging note

Pure delta-card pattern: a 9-page document where ~10 distinct sections defer to the Gemini 3 Pro Model Card, Frontier Safety defers to the Gemini 3 Pro FSF Report, and capability benchmark methodology defers to a hosted evals page. No TOC; one section per page; the FSF results table (pp.8–9) is the substantive core. Confirmed via deepmind.google/models/model-cards/gemini-3-1-pro/ that no separate 3.1 Pro FSF report PDF exists (probed candidate storage URLs: all 404).

## Extraction notes / gaps

- **Provenance:** Read directly from the primary PDF (curl-downloaded from the official storage.googleapis.com URL; pdftotext extraction; 100% reconstruction coverage vs original text). Confidence high for text.
- **Capability results table (p.4) is a raster image** — "Results as of February 2026 are listed below:" is followed by no extractable text. Benchmark numbers unavailable in this pass.
- **Copy-paste artifacts (real, for T3):** Footnote 1 on p.6 references "previous iterations of the 2.5 Flash-Lite model card" — in a Gemini 3.1 Pro card. Footnote 2 says tone improvements are "compared to Gemini 2.5 Pro" while the table header says "vs. Gemini 3.0 Pro." Body alternates between "Gemini 3 Pro" and "Gemini 3.0 Pro" naming.
- **Page-count discrepancy:** `file` reports 8 pages from the PDF header; `pdfinfo` and the rendered footers (numbered 2–9) give 9 pages.
- **evals-methodology page not fetched** (deepmind.google/models/evals-methodology/gemini-3-1-pro).
- **FSF framework version not stated in-card** (no "v3"/date); the card links the FSF and the "approach to technical AGI safety" paper generically.
