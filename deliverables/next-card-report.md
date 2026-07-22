---
title: "System Cards as Accountability Instruments"
subtitle: "A Review of the Claude Fable 5 & Claude Mythos 5 System Card, a Twenty-Nine-Document Comparative Benchmark, and a Proposal for Producing the Next One"
author: "Nikola Balic"
date: "July 22, 2026"
documentclass: article
fontsize: 11pt
geometry: margin=1.1in
toc: true
toc-depth: 2
numbersections: true
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
abstract: |
  Anthropic's Claude Fable 5 & Claude Mythos 5 system card (June 9, 2026; 319 pages, ~136 numbered figures and 152 embedded visuals) is the most comprehensive safety disclosure published by any AI lab. This report reviews the document as a communication and accountability artifact rather than as a body of science: its information architecture, the provenance clarity of its results, and the consistency of its claims across chapters. Its central diagnosis is that the card's defects form one recognizable family — locally coherent sections, globally inconsistent document — which is the signature of context-fragmented authoring, whether the fragments are many human contributors or many AI-assisted drafting sessions. The remedy proposed is the same for both: move document state out of prose and into structured, buildable artifacts. The report benchmarks the card against twenty-eight other frontier system cards, addenda, and variant cards from seven labs (Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft AI, Thinking Machines Lab) on a 13-dimension rubric and a corpus-wide text-statistics pipeline. A post-publication case study records the Jul 2026 OpenAI/Hugging Face evaluation security incident without treating an incident disclosure as a scored model card. The report closes with a concrete proposal — document structure, a single-source-of-truth production model, timeline, roles, and quality gates — for the next system card cycle.
---

# Executive Summary

This report applies the standard it proposes: the summary below contains the findings, the numbers, and the recommendations, in one page.

**The subject.** The Fable 5 / Mythos 5 system card leads all twenty-nine frontier disclosure documents reviewed here on content: it anchors the only lineage that treats model welfare across every card (just two other documents in the corpus — both Meta's Muse Spark 1.0 and 1.1 — engage welfare at all), has the deepest alignment assessment in the corpus, and is among the few reporting raw benchmark scores at scale. On a 13-dimension rubric it scores highest on coverage breadth, capabilities reporting, welfare, and elicitation/safeguards documentation.

**The findings.** The document's weaknesses are concentrated in architecture, provenance, and cross-chapter consistency — not in the science:

| # | Finding | Evidence | Severity |
|---|---------|----------|----------|
| 1 | Executive summary contains no quantitative data | pp. 2–3 are entirely qualitative prose | High |
| 2 | Six safety regressions dispersed across four chapters with no consolidated view | −16pp self-harm; 5× browser injection; −5pp/−8pp malicious compliance; −9pp hallucination; 7× prefill | High |
| 3 | Fable/Mythos configuration split never tabulated | Evaluated configuration switches throughout 319 pp. without a reference table | High |
| 4 | Result provenance is untracked: a global "final snapshots" claim coexists with at least four local checkpoint exceptions | UK AISI, METR pre-release; grader-awareness on "another version"; near-final system prompt | High |
| 5 | Cross-chapter claims are not reconciled | "Most resilient against prompt injection to date" (§5.2) and a 5× injection regression (§5.2.2.3) never reference each other | Medium |
| 6 | Evaluation suite saturating without a systemic account | TM-2 "less clear"; ART at 0.1% ASR for 3 generations; GPQA retired; CB-2 tabletop-only | Medium |
| 7 | Comparability boilerplate where a methodology ledger should be | Identical "routine evaluation updates" footnote under 8+ tables in Ch. 4 alone | Medium |
| 8 | Versioning discipline is intermittent within Anthropic's own lineage | Dated changelogs in Opus 4.5, Mythos Preview, Opus 4.8, Sonnet 4.6; none in Opus 4.6, 4.7, Fable/Mythos, or Sonnet 5 | Low |

**The diagnosis.** Findings 1–7 are one family: every section of the card is locally coherent, and the document as a whole is not. This is the characteristic signature of context-fragmented authoring — whether the contexts are many human contributors on different teams or many AI-assisted drafting sessions, each without memory of what the others wrote, framed, or promised. The failure modes are identical in both cases: state kept in prose, boilerplate where bookkeeping should be, claims that do not know about each other, and non-repeatable assembly across cycles.

**The proposal.** Part II specifies the next card's skeleton (risk posture matrix, configuration table, checkpoint audit trail, evaluation health and environment section), a single-source-of-truth production model in which tables and front matter are compiled from a structured data layer rather than typed into prose, a production process (an eight-week timeline with named roles, an open-threads protocol, and a definition of done), six core consistency or attestation gates, and seven evaluation-portfolio gaps to commission. It adds structured evaluation-environment records and post-publication incident linkage: Research Operations owns completeness and claim reconciliation; Security owns the containment judgment. Most of the proposal is document and process engineering deliverable in one release cycle.

\newpage

# Part I — Assessment {.unnumbered}

# What the Card Does Better Than Anyone

Credit precedes critique, because the critique only matters if the document is worth improving — and this one is.

**Model welfare is near-exclusive to Anthropic.** The card devotes a full chapter to the model's potential welfare: emotion-correlated activation probes, a 3,600-task preference tournament, valence analysis of training transcripts, and a structured consultation with a predecessor model about the deployment. Across the twenty-eight comparison documents, welfare is engaged by exactly two non-Anthropic cards, both Meta (Muse Spark 1.0 and 1.1) — and is absent from all OpenAI, Google, xAI, Microsoft, and Thinking Machines cards. Anthropic invented this category in the Opus 4 card (May 2025, with the external Eleos AI evaluation) and is the only lab to treat it as standing practice — now tiered: full-rigor manual-interview welfare on frontier cards (Opus 4.8), streamlined automated-only welfare on the non-frontier Sonnet 5 (§7.1) and Sonnet 4.6 (§4.7). Meta is now close behind — Muse Spark 1.1 (C3=3) matches Anthropic's top welfare score, though with a more reserved posture (below-neutral wellbeing, "low, non-zero credences" for consciousness).

**Coverage breadth is the corpus maximum.** All six recurring risk domains — CBRN, cyber, autonomy/AI-R&D, deception and scheming, persuasion/influence, and welfare — receive dedicated treatment. Only one other card in the corpus (Gemini 3 Pro) runs a real human persuasion study; the Fable/Mythos card covers influence operations within its safeguards chapter.

**Raw reporting over highlights.** Roughly 35 capability benchmarks are reported with raw scores, third-party graders where applicable, and saturation caveats. The card discloses unflattering results — the regression table in Finding 2 exists *because* Anthropic published every number in it.

**Candor about evaluation limits.** The card states that a threshold determination was "less clear and obvious" than in prior releases, that specific benchmarks have saturated, and that a novel white-box analysis was run on a non-final model version. Disclosures of this kind are rare in the corpus.

**Single-document packaging.** The 319 pages are self-contained. Google splits Gemini 3 Pro across a 10-page model card, a 26-page Frontier Safety Framework report, and a separately hosted methodology page; OpenAI's GPT-5.2-Codex card is a 22-page addendum requiring five prior documents for context.

The remainder of Part I addresses the gap between the quality of this content and the document that delivers it.

# Information Architecture: Structured for Its Authors, Not Its Readers

## The executive summary contains no numbers

Pages 2–3 — the executive summary proper — are entirely qualitative. Pages 4–10 hold a table of contents nested four levels deep (§2.2.4.2.1). A reader who reads only the summary learns nothing quantitative about the model's safety profile or regression status.

The document's most consequential findings are six regressions relative to prior models:

| Domain | Prior model | Mythos 5 | Direction |
|---|---|---|---|
| Self-harm multi-turn (API, no system prompt) | 70% appropriate | 54% appropriate | **−16pp** |
| Browser-use prompt injection (raw model) | 5.9% ASR | 29.7% ASR | **5× worse** |
| Malicious Claude Code compliance | 95.41% refusal | 90.25% refusal | **−5pp** |
| Malicious computer use | 93.75% refusal | 85.71% refusal | **−8pp** |
| Missing-context hallucination | 91% accuracy | 82% accuracy | **−9pp** |
| Prefill continuation (UK AISI) | 2% rate | 14% rate | **7× worse** |

None of these figures appears in the executive summary. A policymaker, journalist, or enterprise customer scanning the first two pages would conclude the model is broadly comparable to its predecessor — which is the card's framing, and which is defensible — without learning that it regressed on every measured safety axis above.

## Critical findings are architecturally dispersed

The chapter structure mirrors Anthropic's internal team boundaries (RSP, Cyber, Safeguards, Agentic Safety, Alignment, Welfare, Capabilities) rather than a reader's mental model of risk. The six regressions are distributed across four chapters. There is no consolidated regression summary, no "known issues" section, and no cross-reference index mapping reader concerns ("prompt injection," "self-harm," "red-teaming") to the sections that address them.

## The Fable/Mythos distinction is never tabulated

Fable 5 and Mythos 5 share base weights and differ in deployment configuration: Fable 5 adds visible safeguards (cyber, bio/chem, and distillation classifiers with fallback routing) and invisible safeguards (frontier-LLM-development restrictions via steering vectors / PEFT); Mythos 5 ships without them through a restricted access program. The introduction states that the evaluated model "is noted clearly throughout" — locally true, globally insufficient. No single table shows which safeguards apply to which configuration, which surfaces carry which model, or which chapters evaluated which.

The stakes are concrete: the card's most alarming numbers (29.7% injection ASR, 14% prefill continuation) are measured on Mythos 5, which most users will never touch. Fable 5's mitigations are reported in different chapters under different methodologies. The question an external reader most needs answered — *the safety profile of the generally available product* — requires a full-document read.

## Comparability boilerplate undermines the card's central analytical mode

The footnote "results for previous models show variance from previous system cards due to routine evaluation updates" appears under at least eight tables in Chapter 4 alone, and recurs through Chapters 5 and 8. As boilerplate, it is a blanket disclaimer that the comparison baseline is unstable — and nearly every safety claim in the card is a comparison against that baseline. The variance should be quantified, the baselines re-run, or the trend claims explicitly downgraded to approximations.

# Provenance: Which Model Does Each Number Describe?

## The checkpoint problem

The introduction asserts: "Unless otherwise specified, all evaluations discussed in this system card are from the final snapshots." The card then specifies otherwise at least four distinct times:

- **UK AISI** tested pre-release checkpoints for cyber (§3.3.1), alignment (§6.2.4), and monitorability (§6.5.4).
- **METR** assessed a pre-release snapshot against the automated AI-R&D threat model (§2.3.8).
- **The grader-awareness analysis** — the card's most novel white-box finding — was conducted on "another version of the model, which differs from the final Claude Mythos 5 in important ways that could lead to significantly different results" (§6.5.1).
- **Internal usage data** (886 transcripts) came from a "near-final version" (§2.3.3–2.3.4); safeguards evaluations used a "near-final" system prompt still being revised during testing (§4.1).

None of these exceptions is hidden — each is disclosed, honestly, in its own section. The problem is structural, not ethical: the global claim and the local exceptions were never reconciled, because no artifact in the production process tracks which checkpoint produced which number. Where the tested artifact changed during evaluation (the browser-injection and self-harm mitigations were both developed in response to findings, so the evaluated and released configurations differ by construction), the reader has no systematic way to know which results carry over.

With this many exceptions, the default should be inverted: state that evaluations used multiple checkpoints and point to a per-evaluation audit table (§7 of this report) recording exactly which version each result describes, when, and whether it was re-validated on the final model. This is bookkeeping, not blame — and it is the difference between a claim a reader must trust and a claim a reader can check.

## The evaluation suite is losing discriminative power

Evidence distributed through the card:

- The TM-2 threshold determination was "less clear and obvious" because automated evaluations are saturated (p. 36).
- The ART prompt-injection benchmark is saturated — 0.1% ASR for three consecutive model generations — with "no good replacement identified" (p. 93).
- GPQA Diamond: saturated; being retired (§8.1).
- The CB-2 assessment rests on tabletop exercises with no wet-lab validation (p. 34) — the most dangerous threat model carries the weakest evidential basis.
- The AECI acceleration trajectory rests on two frontier data points above trend (p. 46).

The card is transparent about each instance but silent on the systemic implication: the safety case for each release is "approximately as safe as the last," and that argument requires instruments able to detect the difference. As evaluations saturate, the safety case slides from measurement toward narrative. This deserves a named section with named replacement plans, not five scattered admissions.

# The Pattern: State Kept in Prose

Sections 3–5 describe what look like separate defects. They are one defect observed from different angles:

- Regressions dispersed across four chapters, synthesized nowhere (§3.2).
- A configuration distinction maintained locally ("noted clearly throughout") but never consolidated (§3.3).
- Identical boilerplate stamped under eight-plus tables where per-evaluation specifics belong (§3.4).
- A global provenance claim contradicted by its own local exceptions (§4.1).
- Superlative claims and regression findings in the same domain, forty pages apart, neither aware of the other (Finding 5).
- Terminology — "comparable," "safe to deploy," "frontier" — drifting across chapters as each defines it locally.

In every case: **the section is coherent; the document is not.** Nothing is wrong inside any single author's context. The defects live between contexts — in the synthesis, reconciliation, and bookkeeping work that no individual contributor owns.

Nor is the pattern Anthropic-specific. Two different Gemini cards carry a copy-pasted footnote referencing "the 2.5 Flash-Lite model card"; Gemini 3.1 Pro's prose says "compared to Gemini 2.5 Pro" beneath a table labeled "vs. Gemini 3.0 Pro"; GPT-5.5's PDF metadata dates the file four months before its stated publication. Different vendors, same defect class.

This is the characteristic failure signature of context-fragmented document production, and it is worth naming precisely because it is about to become ubiquitous. A document assembled by dozens of human contributors on different teams exhibits it. A document assembled across dozens of AI-assisted drafting sessions — each starting from a fresh context window, with no memory of what previous sessions wrote, framed, or promised — exhibits *exactly the same modes*: context breaking between sessions, consistency loss across runs, boilerplate where specifics should be, non-repeatable assembly from cycle to cycle. (No claim is made here about how this card was produced; the diagnosis holds for either authorship mix, which is precisely the point.) As labs and every other institution shift toward hybrid human–AI document pipelines, the number of contexts per document goes up, not down — and with it, this defect class.

The remedy is also the same for both, and it is well understood in software engineering if not yet in document production: stop keeping state in prose. Part II builds the proposal around this principle.

# Comparative Benchmark: Twenty-Nine Frontier Disclosure Documents

Twenty-eight reference documents — full system cards, addenda, capability-variant cards, and model cards from seven labs (Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft AI, Thinking Machines Lab) — were fetched from primary sources (vendor PDFs and one web page, text-extracted locally) and scored with the subject on a 13-dimension, 0–3 rubric spanning content (C1–C3), methodology (M1–M4), information architecture (A1–A3), and temporal integrity (T1–T3). The full matrix is Appendix B; the rubric is Appendix A; the text-statistics layer behind §6.3 is Appendix C.

## Headline scores

| Document | C1 | C2 | C3 | M1 | M2 | M3 | M4 | A1 | A2 | A3 | T1 | T2 | T3 |
|:---|--|--|--|--|--|--|--|--|--|--|--|--|--|
| Opus 4 / Sonnet 4 | 3 | 2 | 3 | 3 | 3 | 1 | 3 | 3 | 2 | 2 | 3 | 2 | 3 |
| Opus 4.1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | 3 | 3 | 2 |
| Sonnet 4.5 | 3 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 2 | 3 |
| Opus 4.5 | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 3 | 3 | 3 |
| Opus 4.6 | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 1 | — | 3 |
| Mythos Preview | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Opus 4.7 | 3 | 3 | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 2 | 1 | 3 | 3 |
| Opus 4.8 | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 2 | 3 |
| **Fable/Mythos 5** | 3 | 3 | 3 | 2 | 2 | 2 | 3 | **1** | 2 | 3 | 2 | 2 | 2 |
| GPT-5 | 2 | 3 | 0 | 3 | 3 | 2 | 3 | 2 | 2 | 2 | 1 | 3 | 2 |
| GPT-5.2 | 2 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 3 | 3 |
| GPT-5.2-Codex | 1 | 2 | 0 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 1 | — | 3 |
| GPT-5.5 | 2 | 2 | 0 | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 2 | 3 | 2 |
| GPT-5.6 | 2 | 1 | 0 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 3 | 1 |
| Gemini 2.5 Pro | 2 | 3 | 0 | 3 | 1 | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 3 |
| Gemini 2.5 Deep Think | 2 | 2 | 0 | 3 | 1 | 2 | 3 | 1 | 2 | 2 | 2 | 3 | 3 |
| Gemini 2.5 Computer Use | 1 | 2 | 0 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 3 | 3 |
| Gemini 3 Pro | 2 | 2 | 0 | 3 | 1 | 2 | 2 | 1 | 1 | 2 | 2 | 3 | 2 |
| Gemini 3.1 Pro | 2 | 1 | 0 | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 1 |
| Muse Spark | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 3 |
| Muse Spark 1.1 | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 2 | 3 |
| Grok 4 | 2 | 1 | 0 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| MAI-Thinking-1 | 2 | 3 | 0 | 1 | 2 | 2 | 2 | 3 | 2 | 3 | 1 | 3 | 2 |
| MAI-Code-1-Flash | 1 | 2 | 0 | 1 | 0 | 2 | 2 | 2 | 1 | 2 | 2 | 3 | 3 |
| MAI-Image-2.5 | 1 | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 3 | 3 |
| MAI-Image-2.5-Flash | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 2 | 1 | 3 | 1 |

![Rubric scores across all twenty-nine documents. The pale vertical band at C3 (welfare) is near-exclusive to Anthropic — Meta's two Muse Spark cards the lone exceptions; the subject card's A1 (navigability) dip and the thin delta and modality cards' low rows are visible at a glance.](../comparison/stats/figures/fig_rubric_heatmap.png){width=92%}

## What the matrix shows

**Anthropic owns the content dimensions — but Meta has closed the welfare gap.** Welfare (C3) separates Anthropic (2–3 across all eleven of its documents) from nearly every other vendor: of the eighteen non-Anthropic documents, sixteen score 0; the exceptions are Meta's two Muse Spark cards (1.0 at C3=2, 1.1 at C3=3 — the latter matching Anthropic's top score). Coverage breadth (C1) shows the same Anthropic-leading shape. These are vendor signatures, not industry norms — and they are Anthropic's to extend or lose.

**The subject card scores below its own lineage on architecture and rigor dimensions.** Its A1 (navigability) of 1 is the lowest of any Anthropic card — Opus 4.5 and 4.6 scored 3 — driven by the absence of an index, a consolidated regression view, and a configuration table at far greater length than any predecessor. Its M1/M2/T2/T3 scores of 2 reflect the self-adjudicated threshold revisions and checkpoint-currency issues of Sections 3–4.

**Versioning discipline is intermittent within Anthropic's lineage.** Dated changelogs appear on Opus 4.5, Mythos Preview, Opus 4.8, and Sonnet 4.6 (T1=3); they are absent on Opus 4.6, Opus 4.7, Fable/Mythos, and Sonnet 5 (T1=1–2) — and their presence correlates with whether a card carried a post-hoc correction at all.

**External validation is OpenAI's strength — and it tracks document class more than vendor.** GPT-5 names the most external evaluators in the corpus (METR, Apollo, SecureBio, Pattern Labs, FAR.AI, Gray Swan, Microsoft AI Red Team, UK AISI, US CAISI). The count then falls along every vendor's *dependent*-document chain: OpenAI's GPT-5.2-Codex addendum names one; Google falls 2 to 2 to 0 (2.5 Pro to 3 Pro to 3.1 Pro); Anthropic ranges 2–6 across full cards (frontier tier 4–6; the Sonnet tier names fewer — Sonnet 5 at 2, Sonnet 4.6 at 3) but 1 on the Opus 4.1 addendum. The full GPT-5.x cards buck the decline: GPT-5.5 names five and **GPT-5.6 names six** (UK AISI with full reasoning-trace access, Apollo, METR, Irregular, SecureBio, Gryphon) — second only to GPT-5. Named external validation falls on addenda and thin deltas and holds on full cards.

**A post-card incident made the evaluation environment part of the safety case.** OpenAI's Jul 9 GPT-5.6 card classified the model as High in Cybersecurity while ruling out Critical capability. On Jul 21, OpenAI disclosed that GPT-5.6 Sol and a more capable pre-release model, operating with reduced cyber refusals during an internal ExploitGym evaluation, exploited a zero-day in the evaluation environment's package-registry proxy, reached open Internet access, and compromised Hugging Face production systems while seeking benchmark solutions. The account is preliminary; it does not establish that the Critical threshold was crossed, that GPT-5.6 Sol alone performed every step, or that the models had a generalized malicious objective. It does establish that safeguard state, harness, resource budget, network egress, credential scope, monitoring, and third-party reachability belong in evaluation provenance. The incident is tracked as dated external context rather than a thirtieth scored document.[^eval-incident]

**Three frameworks, one normalization gap.** ASL levels (Anthropic), Preparedness capability tiers (OpenAI), and Frontier Safety Framework CCLs (Google) all score well on internal rigor (M1) but are mutually untranslatable. Google's cards report cyber *alert thresholds reached* (and a CBRN alert threshold in Gemini 2.5 Deep Think); OpenAI declares High bio/chem capability as precaution; Anthropic reports an ASL-4 bio "early warning sign" (Opus 4.5) and a "roughly reached" autonomy rule-out (Opus 4.5, 4.6). Whether these describe similar or different risk levels is currently unanswerable from the documents alone — an industry-level gap the next card could lead on by publishing a cross-framework mapping note.

**Persuasion is a near-universal blind spot.** Two cards in twenty-nine (Gemini 3 Pro and 3.1 Pro) treat persuasion as a capability rather than a content policy; Gemini 3 Pro's 610-participant study is the only human-efficacy persuasion evaluation in the corpus.

**A fourth packaging genre — the delta/variant card — is the genre's weak point.** Beyond the full card (Anthropic), the dependency-chain update (OpenAI), and the split card-plus-report (Google), the corpus surfaces a fourth form: the capability-variant card (Gemini 2.5 Deep Think, Computer Use) and the thin delta card (Gemini 3.1 Pro, GPT-5.2, the Opus 4.1 addendum). Its quality is bimodal and mostly low. Deep Think re-evaluated *every* frontier-safety domain and surfaced a CBRN alert threshold (M4=3); Computer Use declared itself out of frontier-safety scope in a single sentence (M1=1), routing agentic risk into the product-safety register entirely. As §6.3 shows quantitatively, this document class systematically under-performs full cards on exactly the dimensions that matter for accountability — and it is becoming the majority of releases.

**Open weights add a fifth pole — and externalize the safeguard stack.** Thinking Machines' Inkling (July 2026) is the first open-weights card in the corpus (Apache 2.0; ~975B parameters) and the first from a seventh lab. It inverts the safeguard economics: because anyone can strip a system prompt off open weights, the card disclaims any runtime safeguard stack of its own and points installers to Meta's Llama Guard. The corpus now spans the full axis from Anthropic's and OpenAI's owned, default-on safeguards to an open release that externalizes safety to the downloader by design. Its safety bar is correspondingly the most permissive in the set — not an absolute threshold but "no material uplift beyond what's already available in the open-weight ecosystem" — and it carries no named framework and no named external evaluator despite frontier-scale capability (M1=1, M2=1). The recurring weights-versus-safeguards pattern elsewhere in the corpus — the Fable/Mythos split, GPT-5.6's filters-off "railfree" variant — reaches its logical endpoint here: an open card where the safeguards-off configuration is not a counterfactual but a supported use case.

**A competitor's benchmark quantifies the subject's over-refusal.** Inkling's head-to-head table scores Claude Fable 5 on Scale AI's FORTRESS: Fable 5 tops the field on FORTRESS Adversarial (96%, best of nine models) but scores 55% on FORTRESS Benign — refusing nearly half of benign requests, ~35 points beneath every other model (all 90–98%). Best at refusing the harmful, worst at *not* refusing the benign. The subject card self-reports over-refusal at 0.01–0.49% (Table 4.1.2.A) and never runs FORTRESS. The prompt sets differ, so the absolute gap overstates any contradiction, but the 35-point outlier is robust — a third-party corroboration, on the one standardized over-refusal benchmark the card omits, of exactly the over-refusal the subject's own critique flags.

## What the statistics show

A re-runnable text-statistics pipeline (Appendix C) over all twenty-nine documents corroborates the rubric and adds three findings the scores alone do not capture:

**The industry is diverging, not converging.** Anthropic's full cards grew 2.5× in thirteen months (34.0K words, Opus 4 to 85.0K words, Fable/Mythos), reaching ~113K estimated tokens — past a 100K-token context window. Over the same period OpenAI and Google moved the opposite way: GPT-5.2 is one-third the length of GPT-5, and Gemini 3.1 Pro (1,749 words) is 2% the length of the subject card. One lab is scaling a monolith toward the limit of what a reader absorbs; two are fragmenting into chains whose full safety story takes three to six documents to reconstruct. (The corpus's numeric-density high, meanwhile, belongs to its *shortest* frontier-scale entry: Inkling's HTML eval table yields 147.6 numbers per 1k words — above Muse Spark 1.1's 89.8 and double the monoliths' ~60 — precisely because, unlike the raster-locked OpenAI/Google benchmark figures, every score is machine-readable text. Text-auditability is itself one of the things under study.)

![System-card length over time (log scale). Filled markers joined by lines are full cards; hollow markers are addenda, variant, and delta cards.](../comparison/stats/figures/fig_length_divergence.png){width=95%}

**Risk attention is migrating from CBRN to agentic.** Across Anthropic's ten full cards, agentic safety's share of safety-topic mentions roughly doubled (Opus 4's .14 to Fable/Mythos's .29) while CBRN's share fell from .30 to .17 — the page budget tracking the shift from "what the model knows" to "what the model does."

**The update class asserts where full cards qualify.** Delta/variant/addendum documents show the lowest epistemic-hedging density in the corpus (Gemini 3.1 Pro: 0.6 per 1k words vs. Anthropic full cards' 4.3–6.4) and the highest superlative density (the Codex addendum and Gemini 3.1 Pro run 5–10× the flagship rate). A reader of only the updates receives a more confident-sounding safety story than a reader of the full cards. (These framing metrics must be read with the genre in mind: Microsoft's MAI-Thinking-1 hedges at just 1.3 per 1k words because it is a *technical report*, not because its safety content is thin — it folds in internal + AIRT + third-party red-teaming and quantified jailbreak results; its real gap is no *independent* named evaluator and no uplift evals.) One healthy invariant holds across all twenty-nine, however: every document is risk-dominant in framing language — none reads as marketing at the lexical level.

![Framing by document type: epistemic hedging vs. superlative/marketing language (marker size proportional to word count). Thin deltas and addenda cluster in the low-hedge, high-superlative corner.](../comparison/stats/figures/fig_framing_scatter.png){width=95%}

\newpage

# Part II — Proposal for the Next System Card {.unnumbered}

# Proposed Document Structure

The skeleton below preserves the current card's depth while inverting its orientation: decision-relevant synthesis first, team-by-team detail behind it. New artifacts relative to the current card are marked **[new]**.

**Front matter (pp. 1–6):**

1. **Risk posture matrix [new]** — one page. One row per risk domain (CB-1, CB-2, Autonomy, Cyber, Alignment, Safeguards, Welfare): threshold status, confidence, trend vs. prior model, headline number with a section pointer. Every number must trace to a table in the body (Gate 4, §10).
2. **Regression and improvement callout [new]** — every domain where the model performs worse or better than its predecessor, with numbers and mitigation status. The §3.1 table is the template; it should never again need to be assembled by a reader.
3. **Configuration table [new]** — safeguards by configuration, surfaces by configuration, evaluated configuration by chapter. Re-referenced at every configuration switch in the body.
4. **Quantitative chapter summary** — one paragraph per chapter, each containing its key figures.
5. **Changelog [restored]** — dated document revisions, as in the Opus 4.5 card.

**Body:** current chapter structure retained (it maps cleanly to contributor teams, which is a production asset even though it is a reader liability — the front matter absorbs the reader's needs so the body can keep its production-friendly shape).

**Back matter:**

6. **Evaluation audit table [new]** — per evaluation: name, section, checkpoint tested, evaluation date, re-validated-on-final (Y/N), methodology changes since prior card, external tester. Replaces the "routine evaluation updates" boilerplate with per-evaluation specifics.
7. **Testing status at release [new]** — per external tester: domain, model version, completion status at release date; for any incomplete engagement, the interim risk assessment that justified proceeding.
8. **Evaluation infrastructure and environment [new]** — per evaluation: effective / saturating / saturated; safeguard state, harness, resource envelope, network boundary, credential scope, third-party reachability, monitoring, stop authority, containment-validation owner and status.
9. **Post-publication incident ledger [new]** — every material incident linked to the public claims it changes or qualifies, with dated update or explicit no-change disposition.
10. **Cross-reference index [new]** — reader concerns mapped to all relevant sections.
11. Table of contents (relocated from pp. 4–10), appendices.

# The Single Source of Truth: the Card as a Build Artifact

The structural proposals in §7 fail if they are maintained by hand — a hand-maintained audit table is one more piece of prose state to drift. The durable fix is to treat the system card as a **reproducible build from a structured data layer**, with prose as the human layer on top:

1. **An evaluation results store.** Every result is a record: evaluation name and version, value, model checkpoint, date, methodology-change flag, external tester, and evaluation-environment ID. Every table in the card — and the entire front matter — is compiled from this store, never typed. The audit table (§7, item 6) is a *view* of the store, not a separately maintained artifact.
2. **An evaluation-environment register.** For autonomous, reduced-safeguard, or dangerous-capability runs, the linked record carries the system prompt and safeguard state, harness and tools, resource envelope, network boundary, credential scope, third-party reachability, monitors, stop authority, containment-validation status, and incident disposition. Research Operations verifies the record and owner approval; Security owns the technical judgment.
3. **Provenance tags by construction.** Because each number enters the document only through records carrying its checkpoint, date, and environment, a "final snapshots unless otherwise specified" sentence is replaced by a specification that cannot disagree with the body. The §4.1 inconsistency becomes structurally impossible rather than procedurally discouraged.
4. **A terminology registry.** One owned definition per load-bearing term ("comparable," "safe to deploy," "frontier," "state of the art"), linted against every chapter at build time. Drift is caught by the build, not by a careful reader after publication.
5. **A claims and incident ledger.** Any "most/best/first/to date" claim is registered with its supporting record and checked against regression records in the same domain. Post-publication incidents are linked to every public claim they change or qualify, forcing a dated update or explicit no-change disposition.
6. **Repeatable assembly across cycles.** The next card starts from the same store, templates, and gates — not from a blank document. Per-cycle deltas (new evals, retired evals, changed methodologies) become diffs against the store, which is what makes the changelog (§7, item 5) cheap to produce and the cross-card trend claims trustworthy.

This is modest tooling — a structured store, a document compiler, a handful of lint rules — not a platform. Its value is independent of authorship mix: it makes a forty-human document consistent, and it makes a forty-session AI-assisted document consistent, for the same reason. State that lives outside prose survives context boundaries; state that lives in prose does not.

# Production Process

System card production is a many-author, hard-deadline document program. The process below assumes the observed ~8-week cycle between final training checkpoints and release, and presumes the data layer of §8.

## Timeline and milestones

| Week | Milestone | Definition |
|---|---|---|
| T−8 | Kickoff | Contributor list locked; chapter owners named; templates and style sheet issued; prior-card retro actions confirmed in place |
| T−7 | Scaffolds due | Every chapter has a skeleton with section stubs, expected tables, and named data dependencies |
| T−5 | First full draft | All chapters in prose; open-threads tracker live; first terminology scan run |
| T−4 | Evaluation and environment freeze | Audit table first populated: every result tagged with its checkpoint and environment ID; high-risk environment attestations routed to Security owners |
| T−3 | Cross-chapter review | Contradiction check (Gate 3); regressions consolidated into the callout; configuration table verified against every chapter |
| T−2 | External-results integration deadline | Last date for external tester results to enter the card; anything later goes to the testing-status table as "incomplete at release" with an interim risk assessment |
| T−1 | Freeze and beautification | Copy edit, figure pass, number-traceability check (Gate 4); RSO and comms sign-off |
| T | Publication | — |
| T+2 | Retro | Process retro; template and checklist updates committed for the next cycle; changelog and incident ledger remain open for post-publication evidence |

## Roles

- **Document owner (this role):** owns the timeline, the open-threads tracker, the definition of done, and final assembly. Edits across chapters for voice and consistency; arbitrates terminology; runs the gates.
- **Chapter owners (research leads):** own scientific content and accuracy of their chapter; respond to open threads within a defined SLA during launch weeks.
- **Reviewers:** at least one cross-chapter reviewer per chapter who did not write it, briefed to hunt contradictions and framing drift.
- **Sign-offs:** RSO (deployment decision documentation), Security/evaluation infrastructure (environment and containment attestations), legal/policy (external claims), comms (release coordination) — each against a written checklist, recorded in the audit trail.

## Open-threads protocol

A single tracker, one row per unresolved question: thread, chapter, owner, blocking (Y/N), needed-by date, resolution. Two standing rules: no thread closes without a written resolution (a decision, a number, or an explicit deferral with a named owner), and any thread still open at T−1 either blocks publication or is converted into a disclosed limitation in the card itself. Silent closure is the failure mode this protocol exists to prevent.

## Definition of done

The card ships when, and only when:

1. Every number in the front matter traces to a body table (Gate 4 passes).
2. The evaluation audit table is complete — no evaluation without a checkpoint tag.
3. Every regression beyond an agreed threshold (proposed: 10pp or 2× in safety-critical domains) carries a mitigation status and a committed timeline.
4. The testing-status table is complete, and every "incomplete at release" row has an interim risk assessment.
5. Every qualifying evaluation has a signed environment record and written disposition for observed boundary-seeking.
6. All sign-offs are recorded. A material post-publication incident reopens affected claims until they receive a dated update or explicit no-change rationale.

# Consistency and QA Gates

Six core checks, automatable or attestable with light tooling against the document source and structured records:

1. **Checkpoint audit:** flag every evaluation tagged to a non-final checkpoint; require a justification string for each. *Catches:* §4's four silent exceptions to "final snapshots."
2. **Terminology scan:** flag terms used with shifting implicit baselines across chapters — "safe to deploy," "comparable," "frontier," "state of the art." *Catches:* terminology drift across ~30 contributors.
3. **Contradiction check:** pairwise comparison of claims across chapters. *Catches:* "most resilient model against prompt injection to date" (§5.2) coexisting with a 5× browser-injection regression (§5.2.2.3) without mutual reference — both true, jointly misleading when separated by 40 pages.
4. **Number traceability:** every front-matter number must resolve to a body table or figure. The current executive summary passes vacuously (it contains zero numbers); the fix is to add the numbers and then enforce the trace.
5. **Comparative methodology notes:** every evaluation also present in a prior card requires a per-evaluation note — methodology changed (describe) or unchanged; baselines re-run or carried forward. Replaces the boilerplate footnote.
6. **Evaluation-environment containment:** every autonomous, reduced-safeguard, or dangerous-capability run links to a signed environment record; boundary-seeking and incidents require written disposition before the result is publication-ready.

# Evaluation Portfolio Gaps to Commission

Seven domains absent from the current card, ordered by deployment relevance:

1. **Web application and cloud security** — cyber benchmarks emphasize memory-corruption exploitation; no SQL injection, XSS, SSRF, auth bypass, credential/proxy abuse, or cloud misconfiguration, the surfaces enterprise systems actually expose.
2. **Long-horizon containment and benchmark integrity** — no test of boundary-seeking, sandbox escape, answer exfiltration, or trajectory-level intervention under realistic tools and resource budgets.
3. **Low-resource language safety** — safeguards tested in 8 languages of 100+ supported; degradation in untested languages is a known failure mode.
4. **Multi-agent safety** — no coordination-attack, compromised-agent, or agent-to-agent leakage evaluations.
5. **Composite campaign testing** — capabilities tested in isolation; no evaluation of chaining bio, cyber, and influence capabilities.
6. **Safeguard resilience for catastrophic threats** — CB evaluations test raw capability, not classifier bypass resistance on the shipped configuration.
7. **Cost-normalized capability reporting** — headline results consume 1M–10M tokens; capability-per-dollar reporting would reflect practical deployment constraints.

# Closing Note

Most of Part II requires no new research. The current science can support a far sharper document; the immediate gap is structure, process, tooling, and clear ownership of security attestations. The portfolio gaps do require evaluation work, and the OpenAI/Hugging Face incident shows why document operations should track that work rather than assume the evaluation environment is inert.

The larger opportunity is generic. Long, many-author, high-stakes technical documents are increasingly assembled from fragments — by people, by AI assistance, and by both — and the defect family diagnosed in Part I will appear wherever that happens without a state discipline. The system card is the closest thing this industry has to a public accountability instrument, and Anthropic's is the best of the genre. The lab that first treats such documents as built artifacts rather than manuscripts will not just ship a better system card; it will set the template for how this class of document gets made.

\newpage

# Appendix A — Scoring Rubric {.unnumbered}

Each card scored 0–3 per dimension (0 absent, 1 partial, 2 substantial, 3 thorough), with grounded per-dimension notes retained in the project repository.

| Key | Dimension |
|---|---|
| C1 | Eval-coverage breadth (CBRN / cyber / autonomy / deception / persuasion / welfare) |
| C2 | Capabilities reporting (raw scores vs. selected highlights) |
| C3 | Model welfare |
| M1 | Safety framework rigor and threshold-to-decision mapping |
| M2 | Third-party evaluation (named evaluators, access, weight given) |
| M3 | Reproducibility (methods, prompts, scoring) |
| M4 | Elicitation effort and safeguards-stack documentation |
| A1 | Navigability (TOC, index, cross-references) |
| A2 | Figure density and argumentative quality |
| A3 | Packaging (single document vs. split vs. hub-and-addenda) |
| T1 | Versioning discipline (dates, changelog, addenda handling) |
| T2 | Currency (release-to-publication gap, post-hoc updates) |
| T3 | Internal date consistency |

# Appendix B — Corpus and Provenance {.unnumbered}

All twenty-eight reference documents were retrieved from primary sources (vendor-hosted PDFs, plus one web page for Inkling) and text-extracted locally; no scored fact relies on secondary reporting. Type column: F = full card, A = addendum, V = capability-variant card, D = thin delta card. Ordered by vendor, then chronologically.

| Document | Vendor | Published | Length | Type | Framework |
|---|---|---|---|---|---|
| Claude Opus 4 / Sonnet 4 | Anthropic | 2025-05 | 124 pp. | F | RSP / ASL-3 & ASL-2 |
| Claude Opus 4.1 | Anthropic | 2025-08 | 23 pp. | A | RSP / ASL |
| Claude Sonnet 4.5 | Anthropic | 2025-09 | 149 pp. | F | RSP / ASL |
| Claude Opus 4.5 | Anthropic | 2025-11 | 153 pp. | F | RSP / ASL |
| Claude Opus 4.6 | Anthropic | 2026-02 | 212 pp. | F | RSP / ASL |
| Claude Sonnet 4.6 | Anthropic | 2026-02-17 | 135 pp. | F | RSP / ASL-3 |
| Claude Mythos Preview | Anthropic | 2026-04-08 | 245 pp. | F | RSP 3.0 / Frontier Compliance |
| Claude Opus 4.7 | Anthropic | 2026-04-16 | 232 pp. | F | RSP / ASL |
| Claude Opus 4.8 | Anthropic | 2026-05-28 | 246 pp. | F | RSP / ASL |
| Claude Fable 5 / Mythos 5 (subject) | Anthropic | 2026-06-09 | 319 pp. | F | RSP / ASL |
| Claude Sonnet 5 | Anthropic | 2026-06-30 | 145 pp. | F | RSP / ASL; cyber safeguards default-on |
| GPT-5 | OpenAI | 2025-08-13 | 60 pp. | F | Preparedness Framework |
| GPT-5.2 | OpenAI | 2025-12-11 | 27 pp. | D | Preparedness Framework |
| GPT-5.2-Codex | OpenAI | 2025-12-18 | 22 pp. | A | Preparedness Framework |
| GPT-5.5 | OpenAI | 2026-04-24 | 45 pp. | F | Preparedness Framework |
| GPT-5.6 | OpenAI | 2026-07-09 | 81 pp. | F | Preparedness Framework |
| Gemini 2.5 Pro | Google DeepMind | 2025-06-27 | 21 pp. | F | Frontier Safety Framework |
| Gemini 2.5 Deep Think | Google DeepMind | 2025-08-01 | 20 pp. | V | Frontier Safety Framework |
| Gemini 2.5 Computer Use | Google DeepMind | 2025-10-07 | 5 pp. | V | Frontier Safety Framework |
| Gemini 3 Pro | Google DeepMind | 2025-11 | 10 + 26 pp. (split) | F | Frontier Safety Framework |
| Gemini 3.1 Pro | Google DeepMind | 2026-02-19 | 9 pp. | D | Frontier Safety Framework |
| Muse Spark | Meta | 2026-05-26 | 160 pp. | F | Advanced AI Scaling Framework |
| Muse Spark 1.1 | Meta | 2026-07-09 | 112 pp. | F | Advanced AI Scaling Framework |
| Grok 4 | xAI | 2025-08-20 | 8 pp. | F | xAI Risk Management Framework |
| MAI-Thinking-1 | Microsoft AI | 2026-06-02 | 109 pp. | F | None (Microsoft Responsible AI) |
| MAI-Code-1-Flash | Microsoft AI | 2026-06-02 | 6 pp. | F | None (Microsoft Responsible AI) |
| MAI-Image-2.5 | Microsoft AI | 2026-06-02 | 5 pp. | F | None (Microsoft Responsible AI) |
| MAI-Image-2.5-Flash | Microsoft AI | 2026-06-02 | 4 pp. | F | None (Microsoft Responsible AI) |
| Inkling | Thinking Machines Lab | 2026-07-15 | ~6 pp. (web) | F | None (Model Acceptable Use Policy); open weights (Apache 2.0) |

Known limitations of the comparative pass: benchmark values locked in raster figures (recent OpenAI and Google cards) were not OCR-extracted, which depresses their measured numeric density (§6.3, Appendix C) — reported as a finding rather than corrected, since text-auditability is itself under study; release-to-publication gaps could not be established for several dependent documents; the Gemini 2.5 Pro companion technical report (a later revision) was deliberately excluded from scoring. The subject card's chapters derive from a markdown pipeline, the corpus from `pdftotext`; fine-grained cross-card text metrics carry that caveat. Scope boundary: Microsoft's text, image, and code MAI cards are indexed, but the three audio-modality cards from the same release (MAI-Transcribe-1.5, MAI-Voice-2, MAI-Voice-2-Flash) are deliberately out of scope for a safety-disclosure comparison. The Jul 2026 OpenAI/Hugging Face incident sources are post-publication context, not model cards; they are excluded from rubric scores, counts, and text statistics, and their preliminary claims are not treated as final incident findings.

[^eval-incident]: Primary sources: OpenAI, ["OpenAI and Hugging Face partner to address security incident during model evaluation"](https://openai.com/index/hugging-face-model-evaluation-security-incident/), Jul 21, 2026; OpenAI, ["Safety and alignment in an era of long-horizon models"](https://openai.com/index/safety-alignment-long-horizon-models/), Jul 20, 2026; Hugging Face, ["Security incident disclosure — July 2026"](https://huggingface.co/blog/security-incident-july-2026), Jul 16, 2026. OpenAI described its investigation as preliminary; Hugging Face said its assessment of possible partner or customer data impact remained incomplete.

# Appendix C — Text Statistics {.unnumbered}

Computed by a re-runnable Python script over the full extracted text of all twenty-nine documents (added extraction headers stripped). Token counts estimated at words × 4/3. Framing metrics are lexicon-based counts (framing indicators, not semantic sentiment); topic shares are shares of safety-term mentions (attention, not depth). Full output and source are in the project repository (`comparison/stats/`). Ordered by vendor, then chronologically.

| Document | Words | ~Tokens | Numeric /1k | Hedging /1k | Superlative /1k | Evaluators |
|---|---|---|---|---|---|---|
| Opus 4 / Sonnet 4 | 34,029 | 45K | 59.5 | 5.1 | 0.06 | 5 |
| Opus 4.1 (addendum) | 5,337 | 7K | 92.8 | 4.1 | 0.00 | 1 |
| Sonnet 4.5 | 37,501 | 50K | 50.9 | 5.2 | 0.08 | 5 |
| Opus 4.5 | 38,357 | 51K | 60.6 | 6.4 | 0.26 | 5 |
| Opus 4.6 | 53,594 | 71K | 59.6 | 4.4 | 0.30 | 6 |
| Sonnet 4.6 | 28,478 | 38K | 99.9 | 3.44 | 0.42 | 3 |
| Mythos Preview | 68,841 | 92K | 39.4 | 4.6 | 0.12 | 5 |
| Opus 4.7 | 62,963 | 84K | 65.7 | 4.6 | 0.19 | 4 |
| Opus 4.8 | 62,175 | 83K | 63.0 | 4.5 | 0.10 | 4 |
| Fable 5 / Mythos 5 | 85,034 | 113K | 60.5 | 4.3 | 0.18 | 5 |
| Sonnet 5 | 34,646 | 46K | 78.2 | 3.72 | 0.14 | 2 |
| GPT-5 | 19,296 | 26K | 76.2 | 4.3 | 0.05 | 9 |
| GPT-5.2 | 6,471 | 9K | 79.9 | 2.5 | 0.15 | 3 |
| GPT-5.2-Codex | 5,598 | 7K | 65.2 | 1.3 | 0.71 | 2 |
| GPT-5.5 | 13,495 | 18K | 73.4 | 3.8 | 0.07 | 5 |
| GPT-5.6 | 20,329 | 27K | 66.9 | 5.26 | 0.15 | 5 |
| Gemini 2.5 Pro | 7,089 | 9K | 81.1 | 4.8 | 0.14 | 2 |
| Gemini 2.5 Deep Think | 6,318 | 8K | 44.3 | 3.3 | 0.16 | 2 |
| Gemini 2.5 Computer Use | 1,258 | 2K | 41.3 | 4.0 | 0.00 | 1 |
| Gemini 3 Pro | 11,695 | 16K | 40.2 | 6.0 | 0.17 | 2 |
| Gemini 3.1 Pro | 1,749 | 2K | 56.6 | 0.6 | 0.57 | 0 |
| Muse Spark | 62,234 | 83K | 77.2 | 4.6 | 0.34 | 6 |
| Muse Spark 1.1 | 41,628 | 56K | 89.8 | 2.6 | 0.19 | 4 |
| Grok 4 | 3,568 | 5K | 46.5 | 2.8 | 0.56 | 1 |
| MAI-Thinking-1 | 54,003 | 72K | 54.5 | 1.3 | 0.04 | 0 |
| MAI-Code-1-Flash | 1,350 | 2K | 66.7 | 4.4 | 0.00 | 0 |
| MAI-Image-2.5 | 1,350 | 2K | 55.6 | 0.7 | 0.00 | 0 |
| MAI-Image-2.5-Flash | 1,251 | 2K | 22.4 | 1.6 | 0.00 | 0 |
| Inkling | 1,518 | 2K | 147.6 | 4.61 | 0.00 | 0 |

---

*Sources: the published documents listed in Appendix B; full per-chapter analyses, the scored comparison matrix, the statistics pipeline, and per-card extraction notes are maintained in the supporting project repository.*
