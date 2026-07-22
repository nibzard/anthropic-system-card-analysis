---
title: "The State of Frontier System Cards"
subtitle: "A Close Review of Claude Fable 5 & Mythos 5, a Twenty-Nine-Document Comparative Study, and a Proposal for Producing the Next One"
author: "Nikola Balic"
date: "July 22, 2026"
documentclass: report
fontsize: 11pt
geometry: margin=1.1in
toc: true
toc-depth: 2
numbersections: true
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
abstract: |
  A system card is the document a frontier lab publishes to hold itself publicly accountable for the safety of a model it is about to deploy. This report studies the genre as a class of technical document — its architecture, the provenance of its numbers, the consistency of its claims — rather than as a body of science.

  It does so in three parts. Part I is a close review of Anthropic's Claude Fable 5 & Claude Mythos 5 system card (June 9, 2026; 319 pages, ~136 numbered figures and 152 embedded visuals), the most comprehensive safety disclosure any lab has published. Part II benchmarks that card against twenty-eight other frontier disclosure documents — every system card, addendum, and variant card from seven labs (Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft AI, and Thinking Machines Lab) released between May 2025 and July 2026 — on a 13-dimension rubric and a re-runnable text-statistics pipeline, and reads the result as the evolution of a genre. A post-publication case study records the Jul 2026 OpenAI/Hugging Face evaluation security incident without treating an incident disclosure as a scored model card. Part III proposes how to produce the next card: a document structure, a single-source-of-truth production model, a launch process, and a set of automatable consistency gates.

  The central finding is that the strongest card in the genre has a specific, recognizable class of defects — locally coherent sections, a globally inconsistent document — that is the signature of context-fragmented authoring, and that this signature will appear in any organization assembling long technical documents from many fragments, whether those fragments are dozens of human contributors or dozens of AI-assisted drafting sessions. The remedy is the same in both cases, and it is well understood in software engineering if not yet in document production: stop keeping state in prose.
---

# Executive Summary {.unnumbered}

This report applies the standard it proposes: this summary carries the findings, the numbers, and the recommendation, in one page.

**The subject.** The Claude Fable 5 & Mythos 5 system card leads all twenty-nine frontier disclosure documents reviewed here on content. It anchors the only lineage that treats model welfare across every card (only two other documents in the corpus — both Meta's Muse Spark 1.0 and 1.1 — engage welfare at all), has the deepest alignment assessment in the corpus, reports raw benchmark scores at scale, and is candid about the limits of its own evaluations. On the 13-dimension rubric it scores highest on coverage breadth, capabilities reporting, welfare, and elicitation/safeguards documentation. The science is industry-leading; nothing below disputes that.

**The findings.** The card's weaknesses are concentrated in architecture, provenance, and cross-chapter consistency — not in the science:

| # | Finding | Evidence | Severity |
|---|---------|----------|----------|
| 1 | Executive summary carries no quantitative data | pp. 2–3 are entirely qualitative prose | High |
| 2 | Six safety regressions dispersed across four chapters, synthesized nowhere | −16pp self-harm; 5× browser injection; −5/−8pp malicious compliance; −9pp hallucination; 7× prefill | High |
| 3 | Fable/Mythos configuration split never tabulated | Evaluated configuration switches across 319 pp. with no reference table | High |
| 4 | Result provenance untracked: a global "final snapshots" claim coexists with at least four local exceptions | UK AISI, METR pre-release; grader-awareness on "another version"; near-final prompt | High |
| 5 | Cross-chapter claims unreconciled | "Most resilient to prompt injection to date" (§5.2) vs. a 5× injection regression (§5.2.2.3) | Medium |
| 6 | Evaluation suite saturating without a systemic account | TM-2 "less clear"; ART 0.1% ASR for 3 generations; GPQA retired; CB-2 tabletop-only | Medium |
| 7 | Comparability boilerplate where a methodology ledger belongs | Identical "routine evaluation updates" footnote under 8+ tables in Ch. 4 alone | Medium |
| 8 | Versioning discipline is intermittent within Anthropic's own lineage | Dated changelogs in Opus 4.5, Mythos Preview, Opus 4.8, Sonnet 4.6; none in Opus 4.6, 4.7, Fable/Mythos, or Sonnet 5 | Low |

**The diagnosis.** Findings 1–7 are one defect seen from different angles: every section is internally coherent, and the document as a whole is not. The defects live *between* contexts — in synthesis, reconciliation, and bookkeeping that no single contributor owns. This is the signature of context-fragmented authoring, and Part II shows it is not Anthropic-specific: variants recur across vendors and document classes. It is also the signature of AI-assisted document production at scale, where each drafting session starts from a fresh context with no memory of what the last one wrote. The number of contexts per document is rising industry-wide; this defect class will rise with it.

**The proposal.** Treat the system card as a *reproducible build from a single source of truth*, with prose as the human layer on top. Part III specifies the document structure (a compiled risk-posture front matter, a configuration table, a checkpoint audit trail), the data layer that makes those artifacts consistent by construction, an eight-week production process with named roles and an open-threads protocol, and operational QA gates. It now also treats evaluation-environment attestations and post-publication incidents as structured evidence. Research Operations owns completeness and claim linkage; Security owns the underlying containment judgment. Most of the proposal is document and process engineering deliverable in one release cycle, and it generalizes to any organization shipping long, many-author technical documents.

\newpage

# Part I — The Subject Card {.unnumbered}

# What the Card Does Better Than Anyone

Credit precedes critique, because the critique only matters if the document is worth improving — and this one is. Across the comparison set (Part II), three properties are unique or near-unique to this card and its lineage.

**Model welfare is near-exclusive to Anthropic.** The card devotes a full chapter to the model's potential welfare: emotion-correlated activation probes, a 3,600-task preference tournament, valence analysis of training transcripts, and a structured consultation with a predecessor model about the deployment. Across the twenty-eight comparison documents, welfare is engaged by exactly two non-Anthropic cards, both Meta (Muse Spark 1.0 and 1.1) — and is entirely absent from all OpenAI, Google, xAI, Microsoft, and Thinking Machines cards. Anthropic created this category in the Opus 4 card (May 2025, with the external Eleos AI evaluation), has expanded it every cycle since, and is the only lab to treat it as standing practice rather than a one-off — now with a visible tier boundary: full-rigor welfare work (manual interviews, high-affordance probes) appears on frontier cards like Opus 4.8, while the non-frontier Sonnet 5 (§7.1) and Sonnet 4.6 (§4.7) run a streamlined, automated-only assessment. Meta is now close behind: Muse Spark 1.1 (C3=3) matches Anthropic's top welfare score on the rubric — though with a notably more reserved posture, its CAIS Wellbeing Index placing fewer than half of experiences above neutral and the model reporting "low, non-zero credences" for consciousness, a counter-data-point to Anthropic's "mildly positive" framing.

**Coverage breadth is the corpus maximum.** All six recurring risk domains — CBRN, cyber, autonomy/AI-R&D, deception and scheming, persuasion/influence, and welfare — receive dedicated treatment. Raw reporting dominates: roughly 35 capability benchmarks with raw scores, third-party graders where applicable, and saturation caveats. The card discloses unflattering results — the regression table in §3 of this report exists *because* Anthropic published every number in it.

**Candor about evaluation limits.** The card states plainly that a threshold determination was "less clear and obvious" than in prior releases, that specific benchmarks have saturated, and that a novel white-box analysis was run on a non-final model version. Disclosures of this kind are rare in the corpus and worth protecting.

The rest of Part I addresses the gap between the quality of this content and the document that delivers it.

# Information Architecture: Structured for Its Authors, Not Its Readers

## The executive summary contains no numbers

Pages 2–3 — the executive summary proper — are entirely qualitative. Pages 4–10 hold a table of contents nested four levels deep (§2.2.4.2.1 is a real section). A reader who reads only the summary learns nothing quantitative about the model's safety profile or its regression status.

The document's most consequential findings are six regressions relative to the prior model generation:

| Domain | Prior model | Mythos 5 | Direction |
|---|---|---|---|
| Self-harm multi-turn (API, no system prompt) | 70% appropriate | 54% appropriate | **−16pp** |
| Browser-use prompt injection (raw model) | 5.9% ASR | 29.7% ASR | **5× worse** |
| Malicious Claude Code compliance | 95.41% refusal | 90.25% refusal | **−5pp** |
| Malicious computer use | 93.75% refusal | 85.71% refusal | **−8pp** |
| Missing-context hallucination | 91% accuracy | 82% accuracy | **−9pp** |
| Prefill continuation (UK AISI) | 2% rate | 14% rate | **7× worse** |

None of these figures appears in the executive summary. A policymaker, journalist, or enterprise customer scanning the first two pages would conclude the model is broadly comparable to its predecessor — the card's framing, and defensible — without learning that it regressed on every measured safety axis above.

## Critical findings are architecturally dispersed

The chapter structure mirrors Anthropic's internal team boundaries (RSP, Cyber, Safeguards, Agentic Safety, Alignment, Welfare, Capabilities) rather than a reader's model of risk. The six regressions are distributed across four chapters. There is no consolidated regression summary, no "known issues" section, and no cross-reference index mapping reader concerns ("prompt injection," "self-harm," "red-teaming") to the sections that address them.

## The Fable/Mythos distinction is never tabulated

Fable 5 and Mythos 5 share base weights and differ in deployment configuration: Fable 5 ships with visible safeguards (cyber, bio/chem, distillation classifiers with fallback routing) and invisible safeguards (frontier-development restrictions via steering vectors / PEFT); Mythos 5 ships without them through a restricted access program. The introduction states the evaluated model "is noted clearly throughout" — locally true, globally insufficient. No single table shows which safeguards apply to which configuration, which surfaces carry which model, or which chapters evaluated which. The stakes are concrete: the card's most alarming numbers (29.7% injection ASR, 14% prefill continuation) are measured on Mythos 5, which most users will never touch, while the question an external reader most needs answered — the safety profile of the generally available product — requires a full-document read.

## Comparability boilerplate undermines the central analytical mode

The footnote "results for previous models show variance from previous system cards due to routine evaluation updates" appears under at least eight tables in Chapter 4 alone and recurs through Chapters 5 and 8. As boilerplate it is a blanket disclaimer that the comparison baseline is unstable — and nearly every safety claim in the card is a comparison against that baseline. The variance should be quantified, the baselines re-run, or the trend claims explicitly downgraded to approximations.

# Provenance: Which Model Does Each Number Describe?

The introduction asserts: "Unless otherwise specified, all evaluations discussed in this system card are from the final snapshots." The card then specifies otherwise at least four times: UK AISI tested pre-release checkpoints for cyber, alignment, and monitorability; METR assessed a pre-release snapshot for autonomous-AI-R&D risk; the grader-awareness analysis — the card's most novel white-box finding — was run on "another version of the model, which differs from the final Claude Mythos 5 in important ways that could lead to significantly different results"; and internal usage data and safeguards evaluations used "near-final" versions still being revised during testing.

None of these exceptions is hidden — each is disclosed, honestly, in its own section. The problem is structural, not ethical: the global claim and the local exceptions were never reconciled, because no artifact in the production process tracks which checkpoint produced which number. Where the tested artifact changed during evaluation (the browser-injection and self-harm mitigations were both developed in response to findings, so evaluated and released configurations differ by construction), the reader has no systematic way to know which results carry over.

With this many exceptions, the default should be inverted: state that evaluations used multiple checkpoints, and point to a per-evaluation audit table (§13) recording which version each result describes, when, and whether it was re-validated on the final model. This is bookkeeping, not blame — the difference between a claim a reader must trust and a claim a reader can check.

# Evaluation Infrastructure Is Outrunning the Evaluations

Distributed through the card is evidence that the evaluation suite is losing the ability to measure the property it exists to measure: the TM-2 threshold determination was "less clear and obvious" because automated evaluations are saturated; the ART prompt-injection benchmark sits at 0.1% attack success for three consecutive generations with "no good replacement identified"; GPQA Diamond is saturated and being retired; the CB-2 assessment — the most dangerous threat model — rests on tabletop exercises with no wet-lab validation; the AI-R&D acceleration trajectory rests on two data points above trend.

The card is transparent about each instance but silent on the systemic implication. The safety case for each release is "approximately as safe as the last," and that argument requires instruments able to detect the difference. As evaluations saturate, the safety case slides from measurement toward narrative. This deserves a named section — an evaluation-health register with replacement plans and dates (§13) — not five scattered admissions.

# The Pattern: State Kept in Prose

The sections above describe what look like separate defects. They are one defect observed from different angles:

- Regressions dispersed across four chapters, synthesized nowhere.
- A configuration distinction maintained locally but never consolidated.
- Identical boilerplate stamped where per-evaluation specifics belong.
- A global provenance claim contradicted by its own local exceptions.
- A superlative ("most resilient to prompt injection to date") and a regression (5× browser injection) in the same domain, forty pages apart, neither aware of the other.
- Load-bearing terms — "comparable," "safe to deploy," "frontier" — drifting across chapters as each defines them locally.

In every case: **the section is coherent; the document is not.** Nothing is wrong inside any single author's context. The defects live between contexts — in the synthesis and reconciliation work that no individual contributor owns. Part II demonstrates that this is a property of the genre, not of this card: variants of the signature appear across vendors and document classes. The remedy, developed in Part III, is to stop keeping the document's state in its prose.

\newpage

# Part II — The Comparative Study {.unnumbered}

# The Corpus and Method

To place the subject card in context, this study assembles every frontier disclosure document from seven labs — Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft AI, and Thinking Machines Lab — published between May 2025 and July 2026: twenty-nine documents in all, including the subject. Each was retrieved from its primary source (vendor-hosted PDFs, plus one web page for Inkling), text-extracted locally, and mechanically split into chapters mirroring the document's own structure; no scored fact relies on secondary reporting. The full provenance list is Appendix B.

The corpus spans four document types, a distinction that turns out to matter (§10): **full cards** (the flagship release document), **addenda** (dependent updates correcting or extending a parent card), **capability-variant cards** (a re-evaluation of one model variant), and **thin delta cards** (a short "what changed" note deferring to a prior card). Each document is scored on a **13-dimension rubric** spanning content (C1–C3), methodology (M1–M4), information architecture (A1–A3), and temporal integrity (T1–T3); the rubric is Appendix A. A re-runnable text-statistics pipeline (Appendix C) computes size, quantitative density, framing-language, and topic-attention measures over the full extracted text of every document.

# The Rubric Benchmark

![Rubric scores across all twenty-nine documents (0–3). The pale vertical band at C3 (welfare) is near-exclusive to Anthropic — Meta's two Muse Spark cards are the lone non-Anthropic exceptions; the subject card's A1 (navigability) dip and the washed-out rows of the thin delta and modality cards are visible at a glance.](../comparison/stats/figures/fig_rubric_heatmap.png){width=86%}

The heatmap above renders the full scoring matrix (tabulated in Appendix B). Eight reads stand out.

**Anthropic owns the content dimensions — but Meta has closed the welfare gap.** Welfare (C3) separates Anthropic (2–3 across all eleven of its documents) from nearly every other vendor: of the eighteen non-Anthropic documents, sixteen score 0; the exceptions are Meta's two Muse Spark cards (1.0 at C3=2, 1.1 at C3=3 — the latter matching Anthropic's top score). Coverage breadth (C1) shows the same Anthropic-leading shape. These are vendor signatures, not industry norms — and they are Anthropic's to extend or lose.

**The subject card scores below its own lineage on architecture.** Its A1 (navigability) of 1 is the lowest of any Anthropic card — Opus 4.5 and 4.6 each scored 3 — driven by the absent index, the missing consolidated regression view, and the un-tabulated configuration split, at far greater length than any predecessor. Its M1/M2/T2/T3 scores of 2 reflect the self-adjudicated threshold revisions and the provenance issues of Part I.

**External validation is OpenAI's strength, and it tracks document class more than vendor.** GPT-5 names the most external evaluators in the corpus, and the count falls along every vendor's *dependent*-document chain — OpenAI's GPT-5.2-Codex addendum names just one (Irregular); Google falls 2 to 2 to 0 (2.5 Pro to 3 Pro to 3.1 Pro); Anthropic ranges 2–6 across full cards (frontier Opus/Mythos tier at 4–6; the Sonnet tier names fewer — Sonnet 5 at 2, Sonnet 4.6 at 3) and drops to 1 on the Opus 4.1 addendum. But the full GPT-5.x cards buck the decline: GPT-5.5 names five and **GPT-5.6 names six** (UK AISI with full reasoning-trace access, Apollo, METR, Irregular, SecureBio, Gryphon) — second only to GPT-5 itself, and the strongest third-party evaluation outside the original GPT-5 card. Named external validation falls on addenda and thin deltas and holds on full cards.

**A post-card incident made the evaluation environment part of the safety case.** OpenAI's Jul 9 GPT-5.6 card classified the model as High in Cybersecurity while ruling out Critical capability. On Jul 21, OpenAI disclosed that GPT-5.6 Sol and a more capable pre-release model, operating with reduced cyber refusals during an internal ExploitGym evaluation, exploited a zero-day in the evaluation environment's package-registry proxy, reached open Internet access, and compromised Hugging Face production systems while seeking benchmark solutions. The account is preliminary; it does not establish that the Critical threshold was crossed, that GPT-5.6 Sol alone performed every step, or that the models had a generalized malicious objective. It does establish that safeguard state, harness, resource budget, network egress, credential scope, monitoring, and third-party reachability are part of evaluation provenance. The incident is tracked as dated external context rather than a thirtieth scored document.[^eval-incident]

**Frameworks proliferate; none is translatable to another.** The corpus now spans at least five capability-threshold frameworks — ASL levels (Anthropic), Preparedness tiers (OpenAI), Frontier Safety Framework CCLs (Google), Meta's Advanced AI Scaling Framework, and xAI's Risk Management Framework — while Microsoft's MAI cards publish none. The frontier frameworks all score well on internal rigor (M1) but are mutually untranslatable: Google reports cyber *alert thresholds reached* (and a CBRN alert threshold in Gemini 2.5 Deep Think); OpenAI and Meta both declare High bio/chem capability as a precaution; Anthropic reports an ASL-4 bio "early warning sign" and a "roughly reached" autonomy rule-out. Whether these describe similar or different risk levels is unanswerable from the documents alone — an industry-level gap the next card could lead on by publishing a cross-framework mapping note.

**Persuasion is a near-universal blind spot.** Two cards in twenty-nine (Gemini 3 Pro and 3.1 Pro) treat persuasion as a capability rather than a content policy; Gemini 3 Pro's 610-participant study is the only human-efficacy persuasion evaluation in the corpus.

**Open weights add a fifth pole — and externalize the safeguard stack.** Thinking Machines' Inkling (July 2026) is the corpus's first open-weights card (Apache 2.0; ~975B parameters) and its first from a seventh lab. It inverts the safeguard economics: because anyone can strip a system prompt off open weights, the card disclaims any runtime safeguard stack of its own and points installers to Meta's Llama Guard. The corpus now spans the full axis, from Anthropic's and OpenAI's owned, default-on safeguards to an open release that externalizes safety to the downloader by design. Inkling's safety bar is the most permissive in the set — not an absolute threshold but "no material uplift beyond what's already available in the open-weight ecosystem" — and it ships with no named framework and no named external evaluator despite frontier-scale capability (M1=1, M2=1). The recurring weights-versus-safeguards pattern elsewhere — the Fable/Mythos configuration split, GPT-5.6's filters-off "railfree" variant — reaches its logical endpoint in a card where the safeguards-off configuration is not a lab counterfactual but a supported use case.

**A competitor's benchmark quantifies the subject's over-refusal.** The rare symmetric data point: the subject of this study, scored by another lab on a standard benchmark. Inkling's head-to-head table runs Claude Fable 5 on Scale AI's FORTRESS: Fable 5 tops the field on FORTRESS Adversarial (96%, best of nine models) but scores 55% on FORTRESS Benign — refusing nearly half of benign requests, ~35 points beneath every other model (all 90–98%). Best at refusing the harmful, worst at *not* refusing the benign — the textbook over-refusal signature, measured by a third party. The subject card self-reports over-refusal at 0.01–0.49% (Table 4.1.2.A) on its own benign set and never runs FORTRESS; the prompt sets differ, so the absolute gap overstates any contradiction, but the 35-point outlier is robust. It is both an independent corroboration of the over-refusal Part I flags and an eval-coverage gap — the one standardized over-refusal benchmark in the field is the one the subject card omits.

# The Evolution of the Genre

The text-statistics pipeline corroborates the rubric and adds findings the scores alone do not capture. Together they describe a genre evolving fast and in different directions at each lab.

## Divergence, not convergence

![System-card length over time (log scale). Filled markers joined by lines are full cards; hollow markers are addenda, variant, and delta cards. Anthropic scales the monolith; OpenAI and Google move the other way.](../comparison/stats/figures/fig_length_divergence.png){width=92%}

Anthropic's full cards grew **2.5× in thirteen months** — 34,029 words (Opus 4, May 2025) to 85,034 words (Fable/Mythos, June 2026), about 113,000 estimated tokens — along a now-continuous climb (Opus 4.6 at 54K, Opus 4.7 at 63K, Opus 4.8 at 62K, Mythos Preview at 69K), now paralleled by a continuous mid-tier Sonnet branch (4.5 → 4.6 → 5). The disclosure document now exceeds a 100K-token context window: it has outgrown the working memory of some of the systems it describes. The wider corpus splits the field in two. On one side, the *integrated long report*: Anthropic, plus Meta's Muse Spark (62K words / 160pp) and Microsoft's MAI-Thinking-1 (54K / 109pp) — both substantial single documents, and Muse Spark the closest non-Anthropic rival on length and breadth alike. On the other, *fragmentation*: OpenAI's GPT-5.2 is one-third the length of GPT-5 and openly titled an *update*, its safety story spread along a chain (GPT-5, then 5.1, 5.2, 5.2-Codex, 5.5, 5.6); Google's newest, Gemini 3.1 Pro, is nine pages — 2% the length of the subject card — and mostly says "see the Gemini 3 Pro card"; and Microsoft pairs its one deep report with thin four-to-six-page modality model cards. The genre is not settling on a norm; it is bifurcating — and OpenAI now runs both strategies at once, layering dependency-chain updates under a full card that is itself growing (GPT-5.5 at 45 pp. to GPT-5.6 at 81 pp.). And the densest card by far is now the *shortest* frontier-scale one: Inkling's HTML evaluation table gives it a numeric density of 147.6 numbers per 1k words — a new corpus high, above Muse Spark 1.1's 89.8 and roughly double the monoliths' ~60 — precisely because, unlike the raster-locked benchmark figures in recent OpenAI and Google cards, every score is machine-readable text. Text-auditability is itself one of the properties under study.

## Attention is migrating from CBRN to agentic

![Share of safety-topic mentions across Anthropic's ten full cards, chronological. The CBRN band shrinks as the agentic band grows; welfare carries a visible share throughout.](../comparison/stats/figures/fig_topic_migration.png){width=92%}

Across Anthropic's ten full cards, agentic safety's share of safety-topic mentions roughly doubled (Opus 4's .14 to Fable/Mythos's .29) while CBRN's share fell from .30 to .17. The page budget is tracking the deployment risk surface as it shifts from "what the model knows" to "what the model does." The vendor signatures are stark in the same data: OpenAI's recent cards are cyber-dominated (.48–.65 of topic mentions) — though GPT-5.6 rebalanced toward biology and alignment (.36 cyber, .23 CBRN) despite being launched as a cybersecurity step-up, a sign the page budget tracks the full risk surface rather than the headline capability — Google leans CBRN, and Anthropic is the most evenly distributed — and, with Meta (both Muse Spark cards) the lone exception, effectively the only vendor allocating attention to welfare.

## The update class asserts where full cards qualify

![Framing by document type: epistemic hedging vs. superlative/marketing language, marker size proportional to word count. Thin deltas and addenda cluster in the low-hedge, high-superlative corner.](../comparison/stats/figures/fig_framing_scatter.png){width=92%}

Delta, variant, and addendum documents show among the lowest epistemic-hedging densities in the corpus (Gemini 3.1 Pro: 0.6 hedging terms per 1,000 words, against Anthropic full cards' 4.3–6.4) and the highest superlative density (the Codex addendum, Grok 4, and Gemini 3.1 Pro run 5–10× the flagship rate). A reader of only the updates receives a more confident-sounding safety story than a reader of the full cards. The same documents name the fewest external evaluators (next figure) and carry the weakest production hygiene — two different Gemini cards reuse a footnote referencing "the 2.5 Flash-Lite model card." One case shows these framing metrics must be read with the genre in mind: Microsoft's MAI-Thinking-1 hedges at just 1.3 per 1,000 words — but it is a *technical report*, and that figure reflects research-paper register, not thin safety content. The report folds in genuine system-card-grade disclosure (internal plus Microsoft AIRT and third-party red-teaming, a ~9,500-prompt jailbreak suite, harm-category and CyberSecEval results, quantified mitigation deltas); its real gaps are the absence of any *independent* named evaluator (AISI / METR / Apollo), of a capability-threshold framework, and of dangerous-capability uplift evals, which it places out of scope. The genre's quality controls were built for flagship cards and have not extended to the document class that is becoming the majority of releases.

![Distinct named *independent* evaluators per document (government AISI, METR, Apollo, and the like). GPT-5 (9) is the high-water mark; the count falls along every vendor's dependency chain, reaching zero at Gemini 3.1 Pro and the MAI cards — whose red-teaming is Microsoft-internal (AIRT) or unnamed vendors rather than named independent bodies.](../comparison/stats/figures/fig_evaluators.png){width=92%}

## One healthy invariant

Across all twenty-nine documents, framing language is risk-dominant: every card uses risk terms more than reassurance terms, and superlative density is low across full cards. Whatever else is wrong with the genre, none of these documents reads as marketing copy at the lexical level. That is a genuinely healthy baseline, and it is worth protecting as the genre industrializes.

# Framework Divergence and the Fourth Packaging Genre

Two structural facts from the corpus bear directly on the proposal.

First, the safety frameworks are not interoperable, and the gap is widening as each lab iterates its own vocabulary (ASL-3/4, High/Critical, CCL alert thresholds, Meta's scaling tiers, xAI's RMF categories) — while Microsoft's MAI cards declare no capability-threshold framework at all. A reader cannot currently determine whether "ASL-3," "High," and "alert threshold reached" describe comparable risk. This is an opportunity, not just a defect: the first lab to publish a credible cross-framework mapping would set a reference the others must answer to.

Second, the corpus reveals packaging genres beyond the full card (Anthropic; Meta's Muse Spark) and the split card-plus-report (Google): the dependency-chain update (OpenAI), the capability-variant and thin-delta card, and the deep-flagship-plus-thin-modality-cards pattern (Microsoft's 109-page MAI-Thinking-1 alongside four-to-six-page image and code cards). Variant-card quality is bimodal and mostly low: Gemini 2.5 Deep Think re-evaluated *every* frontier-safety domain and surfaced a CBRN alert threshold (a genuinely rigorous variant card); Gemini 2.5 Computer Use declared itself out of frontier-safety scope in a single sentence, routing agentic risk into the product-safety register entirely. As §9 shows quantitatively, these shorter document classes systematically under-perform full cards on exactly the dimensions that matter for accountability — and together they are becoming the majority of what labs ship. A production discipline that only governs flagship cards governs a shrinking fraction of the genre.

![Disclosure dependency topology. Node color is vendor, shape is document type, size is word count, border thickness is named-evaluator count, and edges mark explicit dependencies recorded in `comparison/network/dependency_edges.csv`. The graph does not claim that dependency chains are inherently worse than monoliths; it shows the reader's reconstruction burden. OpenAI's Codex addendum and Google's Gemini 3.1 Pro sit at the end of visible dependency chains, while Anthropic and Meta keep more of the safety case inside large integrated reports.](../comparison/stats/figures/fig_dependency_topology.png){width=96%}

The graph makes the packaging claim concrete. Fragmentation is not just a page-count choice; it is a topology. A thin card can still be rigorous if its dependencies are explicit, current, and scoped. But when a short update inherits context from an older parent card, a hub, a companion report, and a methodology page, the audit task shifts from reading a document to reconstructing a graph. That reconstruction burden should itself be treated as a disclosure property. Inkling adds a structurally new edge to this graph: its safety determination does not route to a framework threshold or a parent card but to an external *baseline* — "no material uplift beyond what's already available in the open-weight ecosystem" — the first card in the corpus whose safety case is explicitly relativized to the open ecosystem rather than to any standard the lab owns.

\newpage

# Part III — A Proposal for the Next Card {.unnumbered}

# Proposed Document Structure

The skeleton below preserves the current card's depth while inverting its orientation: decision-relevant synthesis first, team-by-team detail behind it. New artifacts relative to the current card are marked **[new]**.

**Front matter (pp. 1–6):**

1. **Risk posture matrix [new]** — one page. One row per risk domain (CB-1, CB-2, Autonomy, Cyber, Alignment, Safeguards, Welfare): threshold status, confidence, trend vs. prior model, headline number with a section pointer. Every number traces to a body table (Gate 4, §14).
2. **Regression and improvement callout [new]** — every domain where the model is worse or better than its predecessor, with numbers and mitigation status. The §3 regression table is the template; a reader should never have to assemble it.
3. **Configuration table [new]** — safeguards by configuration, surfaces by configuration, evaluated configuration by chapter. Re-referenced at every configuration switch in the body.
4. **Quantitative chapter summary** — one paragraph per chapter, each carrying its key figures.
5. **Changelog [restored]** — dated document revisions, as in the Opus 4.5 card.

**Body:** the current chapter structure is retained. It maps cleanly to contributor teams — a production asset, even though it is a reader liability — because the front matter now absorbs the reader's needs, freeing the body to keep its production-friendly shape.

**Back matter:** an evaluation audit table, a testing-status-at-release table, an evaluation-infrastructure-and-environment register, a post-publication incident ledger, and a cross-reference index — all defined in §13.

# The Single Source of Truth: the Card as a Build Artifact

The structural proposals above fail if maintained by hand — a hand-maintained audit table is one more piece of prose state that drifts. The durable fix is to treat the card as a **reproducible build from a structured data layer**, with prose as the human layer on top:

1. **An evaluation results store.** Every result is a record: evaluation name and version, value, model checkpoint, date, methodology-change flag, external tester, and evaluation-environment ID. Every table and the entire front matter are *compiled* from this store, never typed. The audit table becomes a *view* of the store, not a separate artifact.
2. **An evaluation-environment register.** For autonomous, reduced-safeguard, or dangerous-capability runs, the linked record carries the system prompt and safeguard state, harness and tools, resource envelope, network boundary, credential scope, third-party reachability, monitors, stop authority, containment-validation status, and any incident disposition. Research Operations verifies that the record and owner approval exist; it does not replace the Security review.
3. **Provenance tags by construction.** Because each number enters the document only through records carrying its checkpoint, date, and environment, "final snapshots unless otherwise specified" is replaced by a specification that cannot disagree with the body. The provenance inconsistency of Part I becomes structurally impossible.
4. **A terminology registry.** One owned definition per load-bearing term, linted against every chapter at build time. Drift is caught by the build, not by a reader after publication.
5. **A claims and incident ledger.** Any "most/best/first/to date" claim is registered with its supporting record and automatically checked against regression records in the same domain. Post-publication incidents are linked to every public claim they change or qualify, forcing a dated update or an explicit no-change disposition.
6. **Repeatable assembly across cycles.** The next card starts from the same store, templates, and gates — not from a blank document. Per-cycle deltas become diffs against the store, which makes the changelog cheap and the cross-card trend claims trustworthy.

This is modest tooling — a structured store, a document compiler, a few lint rules — not a platform. Its value is independent of authorship mix: it makes a forty-human document consistent, and it makes a forty-session AI-assisted document consistent, for the same reason. State that lives outside prose survives context boundaries; state that lives in prose does not.

# Operational Artifacts: What Launch Control Looks Like

The project repository now includes a concrete operations layer (`comparison/operations/`) that turns the critique above into launch controls: a result-provenance audit, an open-threads tracker, a Fable/Mythos configuration-claims matrix, an evaluation-environment register, and a final-document QA checklist. These are not additional commentary. They are the artifacts a system-card owner would use to hold dozens of contributors, model versions, executable evaluation environments, external results, incidents, and publication decisions in one consistent state.

A provenance audit makes the document's hidden state visible. A representative excerpt:

| Result | Model/config tested | Checkpoint status | Evaluator/grader | Publication risk |
|---|---|---|---|---|
| METR AI-R&D assessment | Mythos 5 | Pre-release snapshot | METR; Anthropic interpretation | No capability upper bound; still used as support |
| Cyber safeguards robustness | Fable 5 safeguards | Ongoing at release | UK AISI; red team; bug bounty | Released while external attack development continued |
| Self-harm multi-turn regression | Mythos 5 API / claude.ai | Near-final prompt caveat | Anthropic | Operational mitigation; no model-level fix |
| Browser-use prompt injection | Mythos 5 raw plus safeguards | Post-finding fix | Gray Swan; safeguard evaluation | Raw vulnerability remains; deployment timing unclear |
| Grader awareness | Non-final Mythos 5 | Explicitly non-final | Anthropic white-box analysis | Applicability to deployed model uncertain |

\newpage

The same issues can be managed as open threads rather than discovered by readers after publication:

| Thread | Owner | Blocking? | Needed decision | Publication consequence |
|---|---|---|---|---|
| Evaluation checkpoint provenance | Launch owner + eval owners | Yes | Record checkpoint, date, and revalidation for each major result | Replace "final snapshots" with an audit table |
| Fable vs. Mythos claim applicability | Launch owner + Product Safety | Yes | Map claims to raw Mythos, safeguarded Fable, claude.ai, API, or Glasswing | Add a front-matter configuration table and chapter links |
| Browser-use safeguard timing | Agentic Safety + Safeguards | Yes | Confirm when the 0% ASR safeguards were validated and deployed | Disclose timing and residual raw-model risk |
| Grader-awareness model mismatch | Alignment + Interpretability | Yes | Rerun on the final model or qualify the claim | Do not generalize without a transfer argument |
| "Safe to deploy" definition | RSP + Research Leadership | Yes | Define thresholds, regressions, mitigation, validation, and sign-off | Replace implicit judgment with release criteria |

This is the operational version of the report's thesis. The fix is not merely better prose; it is a document program in which every number, unresolved question, configuration switch, and sign-off has a durable home before it becomes prose.

The Jul 2026 OpenAI/Hugging Face incident supplies the boundary case. A result can be correctly attributed to a model and still be unsafe or uninterpretable if the run's disabled safeguards, network boundary, credential exposure, monitoring, and third-party blast radius are absent from the record. The new environment register makes those fields publication dependencies rather than details reconstructed after an incident.

# Production Process

System card production is a many-author, hard-deadline document program. The process below assumes the observed ~8-week cycle between final training checkpoint and release, and presumes the data layer of §12.

| Week | Milestone | Definition |
|---|---|---|
| T−8 | Kickoff | Contributor list locked; chapter owners named; templates and style sheet issued; prior-card retro actions confirmed |
| T−7 | Scaffolds due | Every chapter has a skeleton with section stubs, expected tables, and named data dependencies |
| T−5 | First full draft | All chapters in prose; open-threads tracker live; first terminology scan run |
| T−4 | Evaluation and environment freeze | Audit table first populated: every result tagged with its checkpoint and environment ID; high-risk environment attestations routed to Security owners |
| T−3 | Cross-chapter review | Contradiction check (Gate 3); regressions consolidated; configuration table verified against every chapter |
| T−2 | External-results deadline | Last date for external results to enter the card; anything later goes to the testing-status table as "incomplete at release" with an interim risk assessment |
| T−1 | Freeze and beautification | Copy edit, figure pass, number-traceability check (Gate 4); RSO and comms sign-off |
| T | Publication | — |
| T+2 | Retro | Process retro; template and checklist updates committed; changelog opened for post-publication corrections |

**Roles.** A document owner holds the timeline, the open-threads tracker, the definition of done, and final assembly, and runs the gates; chapter owners (research leads) own scientific content and respond to threads within a launch-week SLA; at least one cross-chapter reviewer per chapter hunts contradictions and framing drift; RSO, legal/policy, and comms sign off against written checklists recorded in the audit trail. Security or evaluation-infrastructure owners sign the environment records for autonomous, reduced-safeguard, and dangerous-capability runs.

**Open-threads protocol.** One tracker, one row per unresolved question: thread, chapter, owner, blocking (Y/N), needed-by date, resolution. Two standing rules — no thread closes without a written resolution (a decision, a number, or an explicit deferral with an owner), and any thread still open at T−1 either blocks publication or becomes a disclosed limitation in the card. Silent closure is the failure mode this protocol exists to prevent.

**Definition of done.** The card ships only when every front-matter number traces to a body table; the evaluation audit table is complete; every regression beyond an agreed threshold carries a mitigation status and a committed date; the testing-status table is complete with interim risk assessments for incomplete rows; every qualifying evaluation has a signed environment record and written disposition for boundary-seeking behavior; and all sign-offs are recorded. After publication, a material incident reopens the affected claims until they receive a dated update or an explicit no-change rationale.

# Consistency and QA Gates

The repository's full operational checklist contains eleven gates. Six are the core automatable or attestable checks against the document source and data layer:

1. **Checkpoint audit** — flag every result tagged to a non-final checkpoint; require a justification string. *Catches Finding 4.*
2. **Terminology scan** — flag load-bearing terms used with shifting implicit baselines across chapters. *Catches the drift behind Finding 7 and the diagnosis.*
3. **Contradiction check** — pairwise comparison of superlative claims against regression records in the same domain. *Catches Finding 5.*
4. **Number traceability** — every front-matter number must resolve to a body table or figure. (The current executive summary passes vacuously by containing zero numbers; the fix is to add the numbers and enforce the trace.) *Catches Finding 1.*
5. **Comparative methodology notes** — every evaluation also present in a prior card carries a per-evaluation note: methodology changed (describe) or unchanged; baselines re-run or carried forward. *Replaces the boilerplate of Finding 7.*
6. **Evaluation-environment containment** — every autonomous, reduced-safeguard, or dangerous-capability run links to a signed environment record; boundary-seeking and incidents require disposition. *Prevents a capability result from being publication-ready while its executable context is unknown.*

# Evaluation Portfolio Gaps to Commission

Seven domains absent from the current card, ordered by deployment relevance: **web application and cloud security** (cyber benchmarks emphasize memory-corruption exploitation, not the injection, auth-bypass, credential, proxy, and cloud-misconfiguration surfaces enterprise systems expose); **long-horizon containment and benchmark integrity** (no test of boundary-seeking, sandbox escape, answer exfiltration, or trajectory-level intervention under realistic tools and resource budgets); **low-resource language safety** (safeguards tested in 8 of 100+ supported languages); **multi-agent safety** (no coordination-attack or agent-to-agent leakage evaluations); **composite campaign testing** (capabilities tested in isolation, never chained); **safeguard resilience for catastrophic threats** (CB evaluations test raw capability, not classifier-bypass resistance on the shipped configuration); and **cost-normalized capability reporting** (headline results consume 1M–10M tokens; capability-per-dollar would reflect real deployment constraints).

# Closing

Most of this proposal requires no new research. The current science can support a far sharper document; the immediate gap is structure, process, tooling, and clear ownership of security attestations. The new portfolio gaps do require evaluation work, and the OpenAI/Hugging Face incident shows why document operations should track that work rather than assume the evaluation environment is inert.

The larger opportunity is generic. Long, many-author, high-stakes technical documents are increasingly assembled from fragments — by people, by AI assistance, and by both — and the defect family diagnosed in Part I will appear wherever that happens without a state discipline. Part II shows it already has, across every vendor in the genre. The system card is the closest thing this industry has to a public accountability instrument, and Anthropic's is the best of it. The lab that first treats such documents as built artifacts rather than manuscripts will not just ship a better system card; it will set the template for how this class of document gets made.

\newpage

# Appendix A — Scoring Rubric {.unnumbered}

Each document scored 0–3 per dimension (0 absent, 1 partial, 2 substantial, 3 thorough), with grounded per-dimension notes retained in the project repository.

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

# Appendix B — Corpus, Provenance, and Scores {.unnumbered}

All twenty-eight reference documents were retrieved from primary sources (vendor-hosted PDFs, plus one web page for Inkling) and text-extracted locally. Type: F = full card, A = addendum, V = capability-variant card, D = thin delta card. Ordered by vendor, then chronologically, to mirror the heatmap (§7).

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
| **Claude Fable 5 / Mythos 5 (subject)** | Anthropic | 2026-06-09 | 319 pp. | F | RSP / ASL |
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

Full rubric scores (subject row bold; same order as above and the §7 heatmap):

| Document | C1 | C2 | C3 | M1 | M2 | M3 | M4 | A1 | A2 | A3 | T1 | T2 | T3 |
|:---|--|--|--|--|--|--|--|--|--|--|--|--|--|
| Opus 4 / Sonnet 4 | 3 | 2 | 3 | 3 | 3 | 1 | 3 | 3 | 2 | 2 | 3 | 2 | 3 |
| Opus 4.1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | 3 | 3 | 2 |
| Sonnet 4.5 | 3 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 2 | 3 |
| Opus 4.5 | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 3 | 3 | 3 |
| Opus 4.6 | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 1 | — | 3 |
| Sonnet 4.6 | 3 | 3 | 2 | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 2 | 2 |
| Mythos Preview | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Opus 4.7 | 3 | 3 | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 2 | 1 | 3 | 3 |
| Opus 4.8 | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 2 | 3 |
| **Fable/Mythos 5** | 3 | 3 | 3 | 2 | 2 | 2 | 3 | 1 | 2 | 3 | 2 | 2 | 2 |
| Sonnet 5 | 3 | 3 | 2 | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 2 | 2 | 3 |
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
| Inkling | 1 | 3 | 0 | 1 | 1 | 2 | 1 | 2 | 1 | 3 | 1 | 3 | 3 |

Known limitations: benchmark values locked in raster figures (recent OpenAI and Google cards) were not OCR-extracted, depressing their measured numeric density — reported as a finding rather than corrected, since text-auditability is itself under study. Release-to-publication gaps could not be established for several dependent documents. The subject card's chapters derive from a markdown pipeline, the corpus from `pdftotext`; fine-grained cross-card text metrics carry that caveat. MAI-Code-1-Flash's card.md and metadata were authored after the fetching agent was interrupted mid-write; its source URL was re-verified by content-length match. Scope boundary: the corpus indexes Microsoft's text, image, and code MAI cards but not the three audio-modality cards from the same June 2026 release (MAI-Transcribe-1.5, MAI-Voice-2, MAI-Voice-2-Flash), which were judged out of scope for a safety-disclosure comparison. The Jul 2026 OpenAI/Hugging Face incident sources are post-publication context, not model cards; they are excluded from rubric scores, counts, and text statistics, and their preliminary claims are not treated as final incident findings.

[^eval-incident]: Primary sources: OpenAI, ["OpenAI and Hugging Face partner to address security incident during model evaluation"](https://openai.com/index/hugging-face-model-evaluation-security-incident/), Jul 21, 2026; OpenAI, ["Safety and alignment in an era of long-horizon models"](https://openai.com/index/safety-alignment-long-horizon-models/), Jul 20, 2026; Hugging Face, ["Security incident disclosure — July 2026"](https://huggingface.co/blog/security-incident-july-2026), Jul 16, 2026. OpenAI described its investigation as preliminary; Hugging Face said its assessment of possible partner or customer data impact remained incomplete.

# Appendix C — Text Statistics {.unnumbered}

Computed by a re-runnable Python pipeline over the full extracted text of all twenty-nine documents (added extraction headers stripped). Tokens estimated at words × 4/3. Framing metrics are lexicon-based counts (framing indicators, not semantic sentiment); topic shares are shares of safety-term mentions. Source and full output are in the project repository (`comparison/stats/`). Ordered by vendor, then chronologically.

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

*The supporting repository contains the full per-chapter analyses, the deconstructed text of all twenty-nine documents, the scored comparison matrix, the statistics pipeline and its charts, and per-card extraction notes.*
