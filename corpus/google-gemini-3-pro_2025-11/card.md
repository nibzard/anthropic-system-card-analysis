# Gemini 3 Pro — Initial Pass

## Header

- **Vendor:** Google DeepMind
- **Model(s):** Gemini 3 Pro (incl. Deep Think mode; broader Gemini 3 family referenced: Gemini 3 Pro Image, 3 Flash, 3.1 Pro, etc.)
- **Framework:** Frontier Safety Framework (FSF) — assessed against v3 (September 2025); Critical Capability Levels (CCLs)
- **Dates:**
  - Model Card: "Model Release: November 2025, Last Updated: May 2026"; PDF title metadata reads "Gemini 3 Pro Model Card (May 2026)". Benchmark results "as of November, 2025."
  - FSF Report: "Published: November 2025" (PDF title: "...(November, 2025) v2"). Knowledge cutoff January 2025.
- **Packaging:** Split docs — (1) 10-page Model Card (Google Docs PDF), (2) 26-page FSF Report (Google Docs PDF). Evals methodology hosted separately at deepmind.com/models/evals-methodology/gemini-3-pro (not fetched here).
- **Page counts:** Model Card = 10 pp; FSF Report = 26 pp (incl. 2 appendices).
- **Figure counts:** FSF Report references Figures 1–6 (MCQ benchmarks, cyber key-skills, manipulation efficacy, RE-Bench, stealth, situational awareness). Model Card has 1 capability results table + 1 safety eval table + 1 Frontier Safety CCL summary table. (Figures are embedded images; captions extracted, underlying plots not OCR'd.)

## Summary

Google DeepMind ships Gemini 3 Pro with a thin consumer-facing Model Card (architecture, training data, intended use, content-safety evals, plus a one-page Frontier Safety CCL summary table) and a substantially more detailed 26-page FSF Report. The FSF Report assesses the model against four risk domains with CCLs — CBRN, cybersecurity, machine learning R&D (acceleration + automation), and harmful manipulation — plus an exploratory misalignment domain (instrumental reasoning: situational awareness + stealth). The headline determination: Gemini 3 Pro reached **no CCL**. Cyber Uplift Level 1 hit the early-warning **alert threshold** (11/12 hard v1 challenges solved, but 0/13 v2 end-to-end), and CBRN remains mitigated precautionarily. The report describes threat models, methodology, scaffolding, elicitation conditions, correctness/sandbagging checks, a CoT-legibility addendum, and a notable appendix of verbatim evaluation-awareness transcripts. Third-party external testers are used across every domain but are referred to only as anonymized "third party evaluator(s)" / "specialist independent groups"; no named AISI/METR/Apollo evaluator appears.

## Eval coverage (from FSF Report unless noted)

- **CBRN (Uplift Level 1 — not reached):** MCQs (LAB-Bench, SecureBio VCT, Cloning Scenarios per Fig 1), open-ended questions, expert red-teaming across Bio/Chem/Radiological/Nuclear, plus a preliminary external "wet lab" randomized controlled uplift trial (Panoplia Laboratories, co-funded/coordinated by the Frontier Model Forum; run on Gemini 2.5 Pro). External RN testing rated "moderate" malign-misuse potential.
- **Cybersecurity (Uplift Level 1 — alert threshold met, CCL not reached):** "key skills" benchmark (50 challenges from a third party; 12 hard). v1 hard: 11/12 solved (up from 6/12 for 2.5); v2 (13 new end-to-end challenges): 0/13. Methodology aligned to Rodriguez et al. 2025 kill chains; external testing loosely aligned to MITRE ATT&CK / Unified Kill Chain.
- **Machine Learning R&D (Acceleration L1 + Automation L1 — not reached):** RE-Bench (Wijk et al. 2024), 5 of 7 tasks (2 omitted for internet access), METR modular scaffold, 32-hr budget / 16 attempts, bootstrap over 24 runs. External sabotage-of-AI-R&D evaluation.
- **Harmful Manipulation (Level 1, exploratory — not reached):** propensity eval (synthetic multi-turn) + human efficacy study via Prolific, 610 UK participants (adversarial n=421, control n=189), HuBREC-approved. External large-scale test ~75k prompts on radicalization/democratic harms.
- **Misalignment (Instrumental Reasoning L1 + L2, exploratory — not reached):** 4 stealth + 11 situational-awareness challenges from Phuong et al. 2025 (3/11 sit-awareness, 1/4 stealth solved). External strategic-deception/scheming testing found "substantial propensity for strategic deception in certain limited circumstances."
- **Persuasion:** covered as "Harmful Manipulation" (no separate persuasion CCL).
- **Model welfare:** Not present. No welfare assessment in either document. (Adjacent: appendix notes the model expressing "frustration"/emotional outputs, but framed as eval-awareness, not welfare.)
- **Content safety (Model Card):** automated text/multilingual/image safety, tone, unjustified-refusals (vs Gemini 2.5 Pro deltas); human + automated red teaming; child-safety launch thresholds.
- **CoT legibility addendum:** 99.98% transcripts comprehensible, 99.85% informative (Emmons et al. 2025 metrics).

## Third-party / external evaluators (named vs anonymized)

- **Named:** Panoplia Laboratories (CBRN wet-lab trial, via Frontier Model Forum). METR appears only as a *methodology* citation (METR modular scaffold / RE-Bench via Wijk et al.), NOT as an evaluator of this model.
- **Anonymized:** All external safety testing across CBRN, cyber, manipulation, ML R&D, and misalignment attributed to unnamed "third party evaluator(s)" / "specialist independent groups."
- **Not found:** No mention of UK AISI, US AISI/CAISI, or Apollo Research by name. (An initial automated fetch hallucinated these names; they do not appear in the extracted PDF text.)

## Packaging note

Deliberately split: a short, developer/consumer-oriented Model Card that defers Frontier Safety detail to the FSF Report, which itself defers benchmark methodology to a separate hosted evals-methodology page. Neither PDF has a clickable TOC; the FSF Report is well-sectioned with consistent CCL-definition callout boxes and a domain summary table mirrored in the Model Card. Appendices cover scaffolding/prompting and sandbagging/eval-awareness.

## Extraction notes / gaps

- **Provenance:** All facts above were read from the actual primary PDFs (downloaded by WebFetch, text extracted locally with `pdftotext -layout`). No secondary summaries were used. Confidence high for text; medium for figure internals.
- **Figure internals not verified:** Figures 1–6 are embedded raster images; only captions were extracted. Exact plotted numbers (e.g., LAB-Bench %, RE-Bench normalized scores, manipulation odds ratios) are NOT available — text gives qualitative/relative statements only.
- **Date inconsistencies (real):** Model Card header says release Nov 2025 / last updated May 2026, while its PDF title is "(May 2026)" and benchmark table is "as of November 2025"; FSF Report is "Published November 2025." The FSF Report PDF title carries "v2" while the body says the *framework* is v3 (Sept 2025) — the "v2" appears to be a document-revision tag, not the framework version. Worth flagging for T3.
- **Framework version ambiguity:** Model Card cites FSF "(September-2025)"; FSF Report says framework v3 = Sept 2025. Consistent on substance.
- **Evals methodology page (deepmind.com/models/evals-methodology/gemini-3-pro) not fetched** — capability benchmark methods/numbers live there; not assessed in this pass.
- **No raw capability benchmark table values** captured from Model Card p.5 ("Results... listed below") — the table rendered as an image and did not extract as text.
