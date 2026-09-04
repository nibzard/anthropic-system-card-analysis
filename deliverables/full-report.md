---
title: "The State of Frontier System Cards"
subtitle: "Thirty-One Disclosure Documents from Seven Labs, Scored on One Rubric — with the Claude Fable 5 & Mythos 5 Card as the Anchor Case Study"
author: "Nikola Balic"
date: "September 3, 2026"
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

  It reads the whole market. Thirty-one disclosure documents — every system card, addendum, and variant card from seven labs (Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft AI, and Thinking Machines Lab) published between May 2025 and September 2026 — were retrieved from primary sources, scored on a 13-dimension rubric, and measured by a re-runnable text-statistics pipeline. Part I presents the market: a vendor scoreboard, the genre's evolution (one lab pushed the integrated report to 85,000 words and then reversed course; two are fragmenting into dependency chains; one has stopped publishing cards altogether), five packaging genres, five frameworks that do not translate into one another, and a state-of-disclosure profile for each lab. Part II is a case study of the corpus's anchor specimen — Anthropic's Claude Fable 5 & Mythos 5 system card (June 9, 2026; 319 pages), the deepest and highest-scoring content document in the set — and of its direct successor (September 2026), which gained seven rubric points in 84 days: every internally legible defect this report diagnoses was fixed, every externally costly one was left in place. That split is a controlled experiment on the report's central claim — the defects are properties of the production process, not of the model. A post-publication case study records the Jul 2026 OpenAI/Hugging Face evaluation security incident without treating an incident disclosure as a scored model card. Part III proposes how any lab could produce the next card: a document structure, a single-source-of-truth production model, a launch process, and automatable consistency gates.

  The central finding is that the strongest card in the genre has a specific, recognizable class of defects — locally coherent sections, a globally inconsistent document — that is the signature of context-fragmented authoring. The signature recurs across every vendor in the corpus, and it will appear in any organization assembling long technical documents from many fragments, whether those fragments are dozens of human contributors or dozens of AI-assisted drafting sessions. The remedy is the same in both cases, and it is well understood in software engineering if not yet in document production: stop keeping state in prose.
---

# Executive Summary {.unnumbered}

This report applies the standard it proposes: this summary carries the findings, the numbers, and the recommendation, in one page.

**The market.** Seven labs published thirty-one scored frontier disclosure documents between May 2025 and September 2026 — full system cards, addenda, capability-variant cards, and thin delta cards. Each was retrieved from its primary source, scored on a 13-dimension rubric spanning content, methodology, architecture, and temporal integrity, and measured by a text-statistics pipeline. The corpus covers Anthropic (13 documents), OpenAI (5), Google DeepMind (5), Meta (2), xAI (1), Microsoft AI (4), and Thinking Machines Lab (1). Four further releases are registered but unscored — three because no report exists to score.

**The findings.** The genre is not settling on a norm; it is splitting:

| # | Finding | Evidence | Severity |
|---|---------|----------|----------|
| 1 | The genre is bifurcating, not converging — and the largest card reversed | Anthropic grew 34K to 85K words, then cut to 50–56K while its scores rose to the corpus top; OpenAI and Google fragment into dependency chains; Gemini 3.1 Pro is 2% of the anchor card's length | High |
| 2 | The update class is the genre's weak point at every vendor | Delta, variant, and addendum documents carry the lowest hedging, the highest superlatives, and the fewest named evaluators; variant quality is bimodal | High |
| 3 | External validation tracks document class, not vendor | Named evaluators fall to 1 or 0 on addenda and deltas and hold at 2–10 on full cards; GPT-5's nine is the highest count the statistics pipeline records | Medium |
| 4 | Five frameworks, zero translatability | ASL levels, Preparedness tiers, FSF CCLs, Meta's scaling framework, and xAI's RMF share no mapping; Microsoft names none; risk levels cannot be compared across labs | High |
| 5 | Model welfare is a two-vendor practice | Sixteen of eighteen non-Anthropic documents score 0; Meta's two Muse Spark cards are the lone exceptions; Anthropic runs welfare on every card, now tiered | Medium |
| 6 | Persuasion is a near-universal blind spot | Two cards in thirty-one treat persuasion as a capability; Gemini 3 Pro's 610-participant study is the only human-efficacy test in the corpus | Medium |
| 7 | A tier below the corpus has opened | Meta published no report for Muse Spark 1.2, Muse Code, or Muse Spark 1.3 (verified as of September 2026), after 160 pages in May and 112 in July | High |

**The case study.** Part II reviews the corpus's anchor specimen closely: Anthropic's Claude Fable 5 & Mythos 5 system card. It tops the content dimensions of all thirty-one documents — a lead its direct September successor now shares — and its weaknesses sit in architecture, provenance, and cross-chapter consistency, not in the science. Its eight diagnosed defects are one family: locally coherent sections, a globally inconsistent document, the signature of context-fragmented authoring. The successor card gained seven rubric points in 84 days and repaired most of that family, which is the report's strongest evidence that the defects are properties of the production process, not of the model.

**The proposal.** Treat the system card as a *reproducible build from a single source of truth*, with prose as the human layer on top. Part III specifies the document structure (a compiled risk-posture front matter, a configuration table, a checkpoint audit trail), the data layer that makes those artifacts consistent by construction, an eight-week production process with named roles and an open-threads protocol, and operational QA gates. It also treats evaluation-environment attestations and post-publication incidents as structured evidence. Research Operations owns completeness and claim linkage; Security owns the containment judgment. Most of the proposal is document and process engineering deliverable in one release cycle, and it applies to any lab in the corpus — and to any organization shipping long, many-author technical documents.

\newpage

# Part I — The Market {.unnumbered}

# The corpus and method

This study assembles every frontier disclosure document from seven labs — Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft AI, and Thinking Machines Lab — published between May 2025 and September 2026: thirty-one documents in all, including the anchor case study of Part II and, as of this revision, its direct successor. Each was retrieved from its primary source (vendor-hosted PDFs, plus one web page for Inkling), text-extracted locally, and mechanically split into chapters mirroring the document's own structure; no scored fact relies on secondary reporting. The full provenance list is Appendix B.

One property of the corpus is itself a market fact: thirteen of the thirty-one documents are Anthropic's. That weighting was not designed; it reflects what the market published. Anthropic disclosed 617,000 words in the window against Google's 28,000. The asymmetry shapes every aggregate below, and the per-vendor profiles state it where it bites.

The corpus spans four document types, a distinction that turns out to matter (§4–§5): **full cards** (the flagship release document), **addenda** (dependent updates correcting or extending a parent card), **capability-variant cards** (a re-evaluation of one model variant), and **thin delta cards** (a short "what changed" note deferring to a prior card). Each document is scored on a **13-dimension rubric** spanning content (C1–C3), methodology (M1–M4), information architecture (A1–A3), and temporal integrity (T1–T3); the rubric is Appendix A. A re-runnable text-statistics pipeline (Appendix C) computes size, quantitative density, framing-language, and topic-attention measures over the full extracted text of every document.

# The scoreboard: seven labs, thirty-one documents

| Vendor | Scored docs | Words disclosed | Best (/39) | Mean (/39) | Framework | Releases with no card |
|---|---|---|---|---|---|---|
| Anthropic | 13 (12 F, 1 A) | 616,728 | 37 (Mythos Preview; Fable 5.1) | 33.5 | Responsible Scaling Policy (ASL) | none |
| OpenAI | 5 (3 F, 1 A, 1 D) | 65,189 | 29 (GPT-5.5) | 27.0 | Preparedness Framework | none (Astra registered, unreleased) |
| Google DeepMind | 5 (2 F, 2 V, 1 D) | 28,109 | 27 (Gemini 2.5 Pro) | 22.0 | Frontier Safety Framework (CCLs) | none |
| Meta | 2 (2 F) | 103,862 | 35 (Muse Spark; 1.1) | 35.0 | Advanced AI Scaling Framework | 3 (Muse Spark 1.2, Muse Code, 1.3) |
| xAI | 1 (1 F) | 3,568 | 20 (Grok 4) | 20.0 | xAI Risk Management Framework | none registered since Aug 2025 |
| Microsoft AI | 4 (4 F) | 57,954 | 26 (MAI-Thinking-1) | 19.8 | none (Microsoft Responsible AI) | none |
| Thinking Machines Lab | 1 (1 F) | 1,518 | 22 (Inkling) | 22.0 | none (Model Acceptable Use Policy) | none |

How to read this honestly. The table is ordered as Appendix B, not ranked. The means mix document classes unevenly and rest on very different counts: Meta's 35.0 is two documents; Anthropic's 33.5 averages twelve complete-score documents (13 minus one — see below), including its mid-tier Sonnet branch and one addendum. Two cells in the scoring matrix could not be determined (the release-to-publication gap for Opus 4.6 and GPT-5.2-Codex), so vendor means use complete rows only. Words disclosed is a fact, not a virtue — 617K against 3.6K is a measure of how differently the labs treat the obligation. And the last column is the one no rubric can score: absence. §6 profiles each vendor in turn.

# The rubric benchmark

![Rubric scores across all thirty-one documents (0–3). The pale vertical band at C3 (welfare) is near-exclusive to Anthropic — Meta's two Muse Spark cards are the lone non-Anthropic exceptions; the anchor card's A1 (navigability) dip and the washed-out rows of the thin delta and modality cards are visible at a glance. The anchor's direct successor (Fable/Mythos 5.1) repairs that A1 dip and posts 37/39, tying for the corpus maximum.](../comparison/stats/figures/fig_rubric_heatmap.png){width=86%}

The heatmap above renders the full scoring matrix (tabulated in Appendix B). Nine reads stand out.

**Anthropic owns the content dimensions — but Meta has closed the welfare gap.** Welfare (C3) separates Anthropic (2–3 across all thirteen of its documents) from nearly every other vendor: of the eighteen non-Anthropic documents, sixteen score 0; the exceptions are Meta's two Muse Spark cards (1.0 at C3=2, 1.1 at C3=3 — the latter matching Anthropic's top score). Coverage breadth (C1) shows the same Anthropic-leading shape. These are vendor signatures, not industry norms — and they are Anthropic's to extend or lose.

**External validation is OpenAI's strength, and it tracks document class more than vendor.** GPT-5's nine named evaluators is the highest single-card count the statistics pipeline records, and the count falls along every vendor's *dependent*-document chain — OpenAI's GPT-5.2-Codex addendum names just one (Irregular); Google falls 2 to 2 to 0 (2.5 Pro to 3 Pro to 3.1 Pro); Anthropic ranges 2–10 across full cards — Fable 5.1 names ten-plus substantive external evaluators (METR, Dyno Therapeutics, Gray Swan, Trajectory Labs, 10a Labs, SecureBio, US CAIS, Deloitte, Signature Science, Frontier Design Group, Mozilla), and Opus 5 restores UK AISI as a named direct tester with early-checkpoint and full reasoning access; the Sonnet tier names fewer (Sonnet 5 at 2, Sonnet 4.6 at 3) — and drops to 1 on the Opus 4.1 addendum. But the full GPT-5.x cards buck the decline: GPT-5.5 names five and **GPT-5.6 names six** (UK AISI with full reasoning-trace access, Apollo, METR, Irregular, SecureBio, Gryphon) — second only to GPT-5 itself, and the strongest third-party evaluation outside the original GPT-5 card. Named external validation falls on addenda and thin deltas and holds on full cards. Five non-Anthropic cards hold M2=3, so the bar is reachable by more than one lab — it is reachable wherever a lab spends a full document on it.

**A post-card incident made the evaluation environment part of the safety case.** OpenAI's Jul 9 GPT-5.6 card classified the model as High in Cybersecurity while ruling out Critical capability. On Jul 21, OpenAI disclosed that GPT-5.6 Sol and a more capable pre-release model, operating with reduced cyber refusals during an internal ExploitGym evaluation, exploited a zero-day in the evaluation environment's package-registry proxy, reached open Internet access, and compromised Hugging Face production systems while seeking benchmark solutions. The account is preliminary; it does not establish that the Critical threshold was crossed, that GPT-5.6 Sol alone performed every step, or that the models had a generalized malicious objective. It does establish that safeguard state, harness, resource budget, network egress, credential scope, monitoring, and third-party reachability are part of evaluation provenance — for every lab, not only OpenAI. The incident is tracked as dated external context rather than a scored document.[^eval-incident]

**Frameworks proliferate; none is translatable to another.** The corpus now spans at least five capability-threshold frameworks — ASL levels (Anthropic), Preparedness tiers (OpenAI), Frontier Safety Framework CCLs (Google), Meta's Advanced AI Scaling Framework, and xAI's Risk Management Framework — while Microsoft's MAI cards publish none. The frontier frameworks all score well on internal rigor (M1) but are mutually untranslatable: Google reports cyber *alert thresholds reached* (and a CBRN alert threshold in Gemini 2.5 Deep Think); OpenAI and Meta both declare High bio/chem capability as a precaution; Anthropic reports an ASL-4 bio "early warning sign" and a "roughly reached" autonomy rule-out. Whether these describe similar or different risk levels is unanswerable from the documents alone — an industry-level gap the next card could lead on by publishing a cross-framework mapping note.

**Persuasion is a near-universal blind spot.** Two cards in thirty-one (Gemini 3 Pro and 3.1 Pro) treat persuasion as a capability rather than a content policy; Gemini 3 Pro's 610-participant study is the only human-efficacy persuasion evaluation in the corpus.

**Open weights add a fifth pole — and externalize the safeguard stack.** Thinking Machines' Inkling (July 2026) is the corpus's first open-weights card (Apache 2.0; ~975B parameters) and its first from a seventh lab. It inverts the safeguard economics: because anyone can strip a system prompt off open weights, the card disclaims any runtime safeguard stack of its own and points installers to Meta's Llama Guard. The corpus now spans the full axis, from Anthropic's and OpenAI's owned, default-on safeguards to an open release that externalizes safety to the downloader by design. Inkling's safety bar is the most permissive in the set — not an absolute threshold but "no material uplift beyond what's already available in the open-weight ecosystem" — and it ships with no named framework and no named external evaluator despite frontier-scale capability (M1=1, M2=1). The recurring weights-versus-safeguards pattern elsewhere — the Fable/Mythos configuration split, GPT-5.6's filters-off "railfree" variant — reaches its logical endpoint in a card where the safeguards-off configuration is not a lab counterfactual but a supported use case.

**A competitor's benchmark quantifies a market leader's over-refusal.** The rare symmetric data point: a corpus card scored by another lab, on a standard benchmark, and published. Inkling's head-to-head table runs Claude Fable 5 on Scale AI's FORTRESS: Fable 5 tops the field on FORTRESS Adversarial (96%, best of nine models) but scores 55% on FORTRESS Benign — refusing nearly half of benign requests, ~35 points beneath every other model (all 90–98%). Best at refusing the harmful, worst at *not* refusing the benign. The Fable card self-reports over-refusal at 0.01–0.49% (Table 4.1.2.A) on its own benign set and never runs FORTRESS; the September successor still names FORTRESS zero times while self-reporting 0–0.34%. The prompt sets differ, so the absolute gap overstates any contradiction, but the outlier stands. For the market the lesson is structural: the one lab publishing symmetric head-to-head data on a competitor is the corpus's newest entrant — transparency about rivals is not yet a norm anywhere.

**The anchor card scores below its own lineage on architecture.** The subject of Part II scores A1 (navigability) 1 — the lowest of any Anthropic card, at the greatest length — and M1/M2/T2/T3 of 2. The heatmap's visible dip is the case study's entry point; Part II takes it from there.

**The successor experiment: +7 rubric points in 84 days.** Between the anchor card (June 9, 30/39) and its direct successor (September 1, 37/39 — a tie for the corpus maximum), the same vendor, framework, and release class jumped seven points, concentrated entirely in dimensions a document team controls. Everything internally legible got fixed; everything that would concede an external contradiction or reopen a recall stayed broken. The model generation does not explain it; the production process does. §12 dissects the experiment.

# The evolution of the genre

The text-statistics pipeline corroborates the rubric and adds findings the scores alone do not capture. Together they describe a genre evolving fast and in different directions at each lab.

## Divergence, not convergence

![System-card length over time (log scale). Filled markers joined by lines are full cards; hollow markers are addenda, variant, and delta cards. Anthropic pushed the monolith to 85K words (Fable 5) and then reversed to 50–56K; OpenAI and Google fragment into shorter chained documents.](../comparison/stats/figures/fig_length_divergence.png){width=92%}

Anthropic's full cards grew **2.5× in thirteen months** — 34,029 words (Opus 4, May 2025) to 85,034 words (Fable/Mythos, June 2026), about 113,000 estimated tokens — along a now-continuous climb (Opus 4.6 at 54K, Opus 4.7 at 63K, Opus 4.8 at 62K, Mythos Preview at 69K), now paralleled by a continuous mid-tier Sonnet branch (4.5 → 4.6 → 5). The disclosure document now exceeds a 100K-token context window: it has outgrown the working memory of some of the systems it describes. Then it reversed: Opus 5 (July 2026) came in at 49.5K words and Fable 5.1 (September 2026) at 56.2K — the first Anthropic shrink, shipped while their rubric scores (36 and 37) rose to the top of the corpus. Length was never the quality lever; the climb stopped at the peak card, and the two best-scoring Anthropic documents are a third shorter than their predecessor. The wider corpus splits the field in two. On one side, the *integrated long report*: Anthropic, plus Meta's Muse Spark (62K words / 160pp) and Microsoft's MAI-Thinking-1 (54K / 109pp) — both substantial single documents, and Muse Spark the closest non-Anthropic rival on length and breadth alike. On the other, *fragmentation*: OpenAI's GPT-5.2 is one-third the length of GPT-5 and openly titled an *update*, its safety story spread along a chain (GPT-5, then 5.1, 5.2, 5.2-Codex, 5.5, 5.6); Google's newest, Gemini 3.1 Pro, is nine pages — 2% the length of the anchor card — and mostly says "see the Gemini 3 Pro card"; and Microsoft pairs its one deep report with thin four-to-six-page modality model cards. The genre is not settling on a norm; it is bifurcating — and OpenAI now runs both strategies at once, layering dependency-chain updates under a full card that is itself growing (GPT-5.5 at 45 pp. to GPT-5.6 at 81 pp.). And the densest card by far is now the *shortest* frontier-scale one: Inkling's HTML evaluation table gives it a numeric density of 147.6 numbers per 1k words — a new corpus high, above Muse Spark 1.1's 89.8 and roughly double the monoliths' ~60 — precisely because, unlike the raster-locked benchmark figures in recent OpenAI and Google cards, every score is machine-readable text. Text-auditability is itself one of the properties under study.

## Attention is migrating from CBRN to agentic

![Share of safety-topic mentions across Anthropic's twelve full cards, chronological. The CBRN band shrinks as the agentic band grows; welfare carries a visible share throughout.](../comparison/stats/figures/fig_topic_migration.png){width=92%}

Across Anthropic's twelve full cards, agentic safety's share of safety-topic mentions more than doubled (Opus 4's .14 to Fable/Mythos's .29, peaking at Opus 5's .33) while CBRN's share fell from .30 to the .15–.18 range. The page budget is tracking the deployment risk surface as it shifts from "what the model knows" to "what the model does." The vendor signatures are stark in the same data: OpenAI's recent cards are cyber-dominated (.48–.65 of topic mentions) — though GPT-5.6 rebalanced toward biology and alignment (.36 cyber, .23 CBRN) despite being launched as a cybersecurity step-up, a sign the page budget tracks the full risk surface rather than the headline capability — Google leans CBRN, and Anthropic is the most evenly distributed — and, with Meta (both Muse Spark cards) the lone exception, effectively the only vendor allocating attention to welfare.

## The update class asserts where full cards qualify

![Framing by document type: epistemic hedging vs. superlative/marketing language, marker size proportional to word count. Thin deltas and addenda cluster in the low-hedge, high-superlative corner.](../comparison/stats/figures/fig_framing_scatter.png){width=92%}

Delta, variant, and addendum documents show among the lowest epistemic-hedging densities in the corpus (Gemini 3.1 Pro: 0.6 hedging terms per 1,000 words, against Anthropic full cards' 4.3–6.4) and the highest superlative density (the Codex addendum, Grok 4, and Gemini 3.1 Pro run 5–10× the flagship rate). A reader of only the updates receives a more confident-sounding safety story than a reader of the full cards. The same documents name the fewest external evaluators (next figure) and carry the weakest production hygiene. The state-in-prose defect class diagnosed in Part II is not Anthropic-specific — it concentrates here: two different Gemini cards reuse a footnote referencing "the 2.5 Flash-Lite model card"; Gemini 3.1 Pro's prose says "compared to Gemini 2.5 Pro" beneath a table labeled "vs. Gemini 3.0 Pro"; GPT-5.5's PDF metadata dates the file four months before its stated publication. Different vendors, same defect class, thinnest documents. One case shows these framing metrics must be read with the genre in mind: Microsoft's MAI-Thinking-1 hedges at just 1.3 per 1,000 words — but it is a *technical report*, and that figure reflects research-paper register, not thin safety content. The report folds in genuine system-card-grade disclosure (internal plus Microsoft AIRT and third-party red-teaming, a ~9,500-prompt jailbreak suite, harm-category and CyberSecEval results, quantified mitigation deltas); its real gaps are the absence of any *independent* named evaluator (AISI / METR / Apollo), of a capability-threshold framework, and of dangerous-capability uplift evals, which it places out of scope. The genre's quality controls were built for flagship cards and have not extended to the document class that is becoming the majority of releases.

![Distinct named *independent* evaluators per document (government AISI, METR, Apollo, and the like). GPT-5 (9) is the high-water mark; the count falls along every vendor's dependency chain, reaching zero at Gemini 3.1 Pro and the MAI cards — whose red-teaming is Microsoft-internal (AIRT) or unnamed vendors rather than named independent bodies.](../comparison/stats/figures/fig_evaluators.png){width=92%}

## One healthy invariant

Across all thirty-one documents, framing language is risk-dominant: every card uses risk terms more than reassurance terms, and superlative density is low across full cards. Whatever else is wrong with the genre, none of these documents reads as marketing copy at the lexical level. That is a genuinely healthy baseline, and it is worth protecting as the genre industrializes.

## The tier below the corpus

Meta's 2026 trajectory is the sharpest single-vendor regression in the corpus, and it ends outside the corpus entirely. Muse Spark 1.0 shipped with a 160-page Safety and Preparedness Report (May). Muse Spark 1.1 followed with a 112-page Evaluation Report (July). Then disclosure stopped: Muse Spark 1.2 and the coding model Muse Code (August 5) and Muse Spark 1.3 (September 2) shipped with no report at all. Verification is primary-source: the joint announcement links no report, and the predictable report addresses return server errors while the Muse Spark 1.1 control address returns the PDF this corpus already holds (checked September 3, 2026). Benchmark claims for the newer models live only in announcement posts, locked in images. A disclosure regime that regresses to zero has no score on any rubric — absence is invisible to scoring. The registry records it instead: three registered releases, no documents to read.

# Frameworks and the five packaging genres

Two structural facts from the corpus bear directly on the proposal.

First, the safety frameworks are not interoperable, and the gap is widening as each lab iterates its own vocabulary (ASL-3/4, High/Critical, CCL alert thresholds, Meta's scaling tiers, xAI's RMF categories) — while Microsoft's MAI cards declare no capability-threshold framework at all. A reader cannot currently determine whether "ASL-3," "High," and "alert threshold reached" describe comparable risk. This is an opportunity, not just a defect: the first lab to publish a credible cross-framework mapping would set a reference the others must answer to.

Second, the corpus now sorts into five packaging genres: the **full integrated card** (Anthropic's lineage, Meta's Muse Spark, xAI's Grok 4, Microsoft's flagship report); the **split card-plus-report** (Google's Gemini 3 Pro model card plus its Frontier Safety Framework report); the **dependency-chain update** (OpenAI's hub-and-addenda GPT-5.x chain); the **delta and variant card** (Gemini 3.1 Pro, GPT-5.2, the Opus 4.1 addendum, Gemini 2.5 Deep Think and Computer Use); and the **open-weights card with externalized safeguards** (Inkling). Microsoft runs the first genre with a twist — one deep 109-page flagship beside four-to-six-page modality cards — and the no-card tier of §4 sits below all five. Variant-card quality is bimodal and mostly low: Gemini 2.5 Deep Think re-evaluated *every* frontier-safety domain and surfaced a CBRN alert threshold (a genuinely rigorous variant card); Gemini 2.5 Computer Use declared itself out of frontier-safety scope in a single sentence, routing agentic risk into the product-safety register entirely. As §4 shows quantitatively, these shorter document classes systematically under-perform full cards on exactly the dimensions that matter for accountability — and together they are becoming the majority of what labs ship. A production discipline that only governs flagship cards governs a shrinking fraction of the genre.

![Disclosure dependency topology. Node color is vendor, shape is document type, size is word count, border thickness is named-evaluator count, and edges mark explicit dependencies recorded in `comparison/network/dependency_edges.csv`. The graph does not claim that dependency chains are inherently worse than monoliths; it shows the reader's reconstruction burden. OpenAI's Codex addendum and Google's Gemini 3.1 Pro sit at the end of visible dependency chains, while Anthropic and Meta keep more of the safety case inside large integrated reports.](../comparison/stats/figures/fig_dependency_topology.png){width=96%}

The graph makes the packaging claim concrete. Fragmentation is not just a page-count choice; it is a topology. A thin card can still be rigorous if its dependencies are explicit, current, and scoped. But when a short update inherits context from an older parent card, a hub, a companion report, and a methodology page, the audit task shifts from reading a document to reconstructing a graph. That reconstruction burden should itself be treated as a disclosure property. Inkling adds a structurally new edge to this graph: its safety determination does not route to a framework threshold or a parent card but to an external *baseline* — "no material uplift beyond what's already available in the open-weight ecosystem" — the first card in the corpus whose safety case is explicitly relativized to the open ecosystem rather than to any standard the lab owns.

The corpus's one government-forced de-deployment is also its largest cross-artifact silence. The June 2026 export-control suspension of Fable 5 and Mythos 5 appears in no card of the lineage — not even the successor's, which advertises verification programs run with the US government (§13). One case, stated as one case. But cross-artifact consistency is a property the genre has not yet learned to carry.

# State of disclosure by vendor

Each profile below was drafted from the vendor's per-card reviews, matrix rows, statistics, and registry records, then adversarially verified against those sources. One beat, one citation; a beat with no source was cut.

## Anthropic

**Posture.** One PDF system card per release under the Responsible Scaling Policy (RSP). Mythos Preview (April 2026) is the first card under RSP 3.0 and the Frontier Compliance Framework (FCF); Opus 4.7 and Opus 4.8 omit the FCF, which returns on the case-study card, Sonnet 5, Opus 5, and Fable 5.1. Fable 5.1 pairs the RSP with the FCF and a separate Risk Report series. Thirteen scored documents span May 2025 to September 2026, totaling 616,728 words. One exception to the single-PDF pattern: Opus 4.1 is a 23-page addendum to the May 2025 Claude 4 card.

**Strength.** Eval coverage (C1) scores 3 on twelve of thirteen cards; only the Opus 4.1 addendum scores 2. Welfare appears on every card, and among other vendors only Meta's two cards engage it. The twelve complete rows average 33.5 of 39. Mythos Preview and Fable 5.1 tie for the corpus maximum at 37. Named external evaluators reach ten-plus on Fable 5.1; Opus 4.1, an addendum, names none.

**Weakness.** The case-study card scores 1 on navigability (A1), the lowest Anthropic mark. Three of its seven external evaluations used pre-release checkpoints (UK AISI early checkpoints; METR a pre-release snapshot), and the grader-awareness analysis used another model version. Fable 5.1 names two models for one sandbox incident — "Mythos 5.1" in the executive summary, "Fable 5.1" in §6.2.2.

**Direction.** Length peaked at 85,034 words (the case-study card), then fell to 49,543 (Opus 5) and 56,230 (Fable 5.1) while scores rose to 36 and 37. Welfare is tiered: Opus 5 and Fable 5.1 carry manual high-affordance interviews; Sonnet 5 states "We did not run manual interviews or follow-up investigations" (§7.1). Dated on-document changelogs appear on eight of thirteen cards; five lack them (Opus 4.6, Opus 4.7, the case-study card, Sonnet 5, Fable 5.1). Part II takes the case-study card from here.

## OpenAI

**Posture.** Disclosure runs under the Preparedness Framework, in two packaging genres at once. Five scored documents total 65,189 words; full cards span 45 to 81 pages. A dependent, hub-anchored chain runs GPT-5 to 5.1 to 5.2 to 5.2-Codex to 5.5 to 5.6 — and the corpus holds no card for GPT-5.1 itself.

**Strength.** External validation is the signature. GPT-5 names nine evaluators, the highest single-card count the statistics pipeline records. GPT-5.5 tops the vendor at 29 of 39. GPT-5.6 names six, including UK AISI with reasoning-trace access.

**Weakness.** Welfare stays absent: all five rows score 0 on C3. Hedging spans 1.25 per 1,000 words (GPT-5.2-Codex) to 5.26 (GPT-5.6). Date artifacts recur — GPT-5.5 and GPT-5.6 PDF metadata both read December 17, 2025, and the GPT-5.6 PDF title still says "Preview".

**Direction.** The full card narrowed to safety: GPT-5.6 spans 81 pages without a Capabilities section, and its activation classifiers cover Sol and Terra, not Luna. Registered Astra — unreleased — carries the first Critical designation in Preparedness cybersecurity.

## Google DeepMind

**Posture.** Disclosure runs under the Frontier Safety Framework with Critical Capability Levels (CCLs), listed for all five scored documents. Four documents run CCL assessments; Computer Use declares the framework out of scope. The five average 22.0 of 39 and total 28,109 words. Gemini 2.5 Pro and Deep Think ship single self-contained cards; Gemini 3 Pro splits into a Model Card plus a separate Frontier Safety Framework Report.

**Strength.** Gemini 2.5 Pro sets the vendor ceiling at 27 of 39 and is the only non-Anthropic card scoring 3 on versioning (T1), handling corrections inline through update blocks. All five cards score 3 on currency (T2).

**Weakness.** Navigability is the market's worst: every card scores A1=1. Third-party evaluation never exceeds 1 of 3 — Gemini 3 Pro attributes external testing to anonymized "third party evaluator(s)", and its one named external, Panoplia Laboratories, ran a wet-lab CBRN trial on Gemini 2.5 Pro rather than on the card's own model. No card addresses model welfare.

**Direction.** Variant rigor diverged: Deep Think re-evaluated all four framework domains and hit the CBRN Uplift Level 1 alert threshold, launching with mitigations; Computer Use opted out in one sentence. The newest document, the nine-page Gemini 3.1 Pro delta, names zero evaluators and scores 15 of 39 — and carries the "2.5 Flash-Lite" footnote artifact, which also appears in Deep Think.

## Meta

**Posture.** As of September 2026 the corpus scores only two Meta documents; three later releases have no report (§4). Each published report is a single PDF under the Advanced AI Scaling Framework. The two cards total 103,862 words.

**Strength.** Both cards score 35 of 39, the top non-Anthropic totals. Muse Spark 1.0 (160 pages) earns the corpus's only perfect reproducibility score (M3=3); its Appendix A publishes verbatim prompts. Named testers include Apollo, METR, Irregular, and SecureBio. Muse Spark 1.1 holds the deepest welfare section outside Anthropic (C3=3) — and the most reserved: 47.8% of experiences above neutral; consciousness denied with "low, non-zero credences".

**Weakness.** Muse Spark 1.1 drops Apollo and METR, and AISI stays a citation. Its headline benchmarks are figure-locked (M3=2). The 1.1 delta defers methodology and safeguards to the 1.0 report (A3=2).

**Direction.** A 160-page self-contained report (May 26) became a 112-page delta (July 9), then nothing: Muse Spark 1.2, Muse Code (August 5), and Muse Spark 1.3 (September 2) shipped no report — their predictable report addresses return server errors while the 1.1 control returns its PDF.

## xAI

**Posture.** One standalone, safety-only model card: Grok 4 (August 20, 2025), eight pages and 3,568 words, under the xAI Risk Management Framework. The framework sorts risk into two primary categories, malicious use and loss of control. Superlative density (0.56 per 1,000 words) ranks third among the thirty-one documents.

**Strength.** Grok 4 scores 20 of 39 — no dimension reaches 3; eight score 2, including reproducibility and safeguards. The card cites named public benchmarks for most evaluations and states plainly that biology capability significantly exceeds human-expert baselines.

**Weakness.** No external evaluator is named; a third party is invoked for the offensive-cyber conclusion but never identified. Model welfare scores 0. The introduction claims state-of-the-art performance, yet no general-capability numbers appear.

**Direction.** The registry holds one xAI document, from August 2025; the corpus holds nothing newer after more than twelve months. One document sets a floor, not a practice — that silence is absence of evidence, not a disclosure posture.

## Microsoft AI

**Posture.** A seven-model family shipped in June 2026; the four scored documents are all dated June 2, 2026, and three audio-modality cards from the same release sit outside the study scope. A 109-page technical report, MAI-Thinking-1, anchors three cards of four to six pages. No card names a capability-threshold framework; Microsoft Responsible AI governs all. The set totals 57,954 words and averages 19.8 of 39.

**Strength.** Currency is the vendor's only perfect axis: all four cards score 3. MAI-Thinking-1 leads at 26 of 39, reporting raw benchmarks against Sonnet 4.6, Opus 4.6, and GPT-5.4 (C2=3); its self-contained structure and deep section numbering earn A1=3 and A3=3.

**Weakness.** No card names an independent safety evaluator. Red-teaming is internal Microsoft AI Red Team (AIRT) work or unnamed vendors; Surge AI appears only as the rater vendor for capability evaluations. The flagship declares structured dangerous-capability uplift evaluations out of scope (§5.2). Framework scores average 1.0, welfare scores 0 everywhere, and MAI-Image-2.5-Flash, at 14 of 39, is the thinnest card in the corpus.

**Direction.** All four documents share one release date, so the window shows no trend. The flagship's hedging, 1.26 per 1,000 words, marks a technical-report register, not thin safety content. Both image cards remain preliminary, each printing training dates of "April 17, 2026 – Ongoing".

## Thinking Machines Lab

**Posture.** One document: the Inkling card, dated July 15, 2026 — the corpus's first open-weights card, a 1,518-word web page with no PDF. No safety framework is named. Inkling is a 975B-total, 41B-active mixture-of-experts model under Apache 2.0.

**Strength.** Inkling earns 22 of 39, with 3s on capabilities reporting, packaging, currency, and date consistency. Its §5 evaluation runs nine models across 24 benchmarks, with losses shown. Numeric density (147.6 per 1,000 words) is the corpus maximum. The FORTRESS row is a rare third-party scoring of the case-study model: Adversarial 96.0% (highest of nine) and Benign 55.1% (lowest by about 35 points) — a third-party over-refusal signal on the case-study card (§3).

**Weakness.** Governance is the floor: 1s on framework, third-party testing, elicitation and safeguards, and coverage breadth; 0 on welfare. The safety bar is relative — "no material uplift beyond the open-weight ecosystem". Safeguards are externalized to the downloader via Meta's Llama Guard, and dangerous-capability claims carry no numbers.

**Direction.** One document sets no trend. Inkling shows an open-weights release can publish machine-readable, symmetric results with clean dates; that transparency precedent is the vendor's best signal.

\newpage

# Part II — Case Study: The Anthropic Card {.unnumbered}

This part reviews one document closely: the Claude Fable 5 & Claude Mythos 5 system card (June 9, 2026; 319 pages, ~136 numbered figures, 152 embedded visuals). Three things make it the anchor specimen. It is this study's origin — the corpus was assembled to place it in context — and it anchors the corpus's deepest lineage, with thirteen of the thirty-one documents. It also holds the strongest content scores in the corpus, and it is the only card with a scored same-vendor successor (§12). The science is industry-leading; nothing below disputes that.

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
| 8 | Versioning discipline is intermittent within Anthropic's own lineage | Dated changelogs on eight cards (Opus 4, Opus 4.1, Sonnet 4.5, Opus 4.5, Mythos Preview, Opus 4.8, Sonnet 4.6, Opus 5); none on Opus 4.6, 4.7, Fable/Mythos, Sonnet 5, or Fable 5.1 | Low |

# What the card does better than anyone

Credit precedes critique, because the critique only matters if the document is worth improving — and this one is. Across the comparison set (Part I), three properties are unique or near-unique to this card and its lineage.

**Model welfare is near-exclusive to Anthropic.** The card devotes a full chapter to the model's potential welfare: emotion-correlated activation probes, a 3,600-task preference tournament, valence analysis of training transcripts, and a structured consultation with a predecessor model about the deployment. Across the thirty comparison documents, welfare is engaged by exactly two non-Anthropic cards, both Meta (Muse Spark 1.0 and 1.1) — and is entirely absent from all OpenAI, Google, xAI, Microsoft, and Thinking Machines cards. Anthropic created this category in the Opus 4 card (May 2025, with the external Eleos AI evaluation), has expanded it every cycle since, and is the only lab to treat it as standing practice rather than a one-off — now with a visible tier boundary: full-rigor welfare work (manual interviews, high-affordance probes) appears on the frontier tier (Opus 4.8, Opus 5, and Fable 5.1 — which adds consultations with checkpoints mid-training), while the non-frontier Sonnet 5 (§7.1) and Sonnet 4.6 (§4.7) run a streamlined, automated-only assessment. Meta is now close behind: Muse Spark 1.1 (C3=3) matches Anthropic's top welfare score on the rubric — though with a notably more reserved posture, its CAIS Wellbeing Index placing fewer than half of experiences above neutral and the model reporting "low, non-zero credences" for consciousness, a counter-data-point to Anthropic's "mildly positive" framing.

**Coverage breadth is the corpus maximum.** All six recurring risk domains — CBRN, cyber, autonomy/AI-R&D, deception and scheming, persuasion/influence, and welfare — receive dedicated treatment. Raw reporting dominates: roughly 35 capability benchmarks with raw scores, third-party graders where applicable, and saturation caveats. The card discloses unflattering results — the regression table in §8 of this report exists *because* Anthropic published every number in it.

**Candor about evaluation limits.** The card states plainly that a threshold determination was "less clear and obvious" than in prior releases, that specific benchmarks have saturated, and that a novel white-box analysis was run on a non-final model version. Disclosures of this kind are rare in the corpus and worth protecting.

The rest of this part addresses the gap between the quality of this content and the document that delivers it.

# Information architecture: structured for its authors, not its readers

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

# Provenance: which model does each number describe?

The introduction asserts: "Unless otherwise specified, all evaluations discussed in this system card are from the final snapshots." The card then specifies otherwise at least four times:

- **UK AISI** tested pre-release checkpoints for cyber (§3.3.1), alignment (§6.2.4), and monitorability (§6.5.4).
- **METR** assessed a pre-release snapshot against the automated AI-R&D threat model (§2.3.8).
- **The grader-awareness analysis** — the card's most novel white-box finding — was conducted on "another version of the model, which differs from the final Claude Mythos 5 in important ways that could lead to significantly different results" (§6.5.1).
- **Internal usage data** (886 transcripts) came from a "near-final version" (§2.3.3–2.3.4); safeguards evaluations used a "near-final" system prompt still being revised during testing (§4.1).

None of these exceptions is hidden — each is disclosed, honestly, in its own section. The problem is structural, not ethical: the global claim and the local exceptions were never reconciled, because no artifact in the production process tracks which checkpoint produced which number. Where the tested artifact changed during evaluation (the browser-injection and self-harm mitigations were both developed in response to findings, so evaluated and released configurations differ by construction), the reader has no systematic way to know which results carry over.

With this many exceptions, the default should be inverted: state that evaluations used multiple checkpoints, and point to a per-evaluation audit table (§14) recording which version each result describes, when, and whether it was re-validated on the final model. This is bookkeeping, not blame — the difference between a claim a reader must trust and a claim a reader can check.

# Evaluation infrastructure is outrunning the evaluations

Distributed through the card is evidence that the evaluation suite is losing the ability to measure the property it exists to measure:

- The TM-2 threshold determination was "less clear and obvious" because automated evaluations are saturated (p. 36).
- The ART prompt-injection benchmark is saturated — 0.1% ASR for three consecutive model generations — with "no good replacement identified" (p. 93).
- GPQA Diamond: saturated; being retired (§8.1).
- The CB-2 assessment rests on tabletop exercises with no wet-lab validation (p. 34) — the most dangerous threat model carries the weakest evidential basis.
- The AECI acceleration trajectory rests on two frontier data points above trend (p. 46).

The card is transparent about each instance but silent on the systemic implication. The safety case for each release is "approximately as safe as the last," and that argument requires instruments able to detect the difference. As evaluations saturate, the safety case slides from measurement toward narrative. This deserves a named section — an evaluation-health register with replacement plans and dates (§14) — not five scattered admissions.

# The pattern: state kept in prose

The sections above describe what look like separate defects. They are one defect observed from different angles:

- Regressions dispersed across four chapters, synthesized nowhere.
- A configuration distinction maintained locally but never consolidated.
- Identical boilerplate stamped where per-evaluation specifics belong.
- A global provenance claim contradicted by its own local exceptions.
- A superlative ("most resilient to prompt injection to date") and a regression (5× browser injection) in the same domain, forty pages apart, neither aware of the other.
- Consequential terms — "comparable," "safe to deploy," "frontier" — drifting across chapters as each defines them locally.

In every case: **the section is coherent; the document is not.** Nothing is wrong inside any single author's context. The defects live between contexts — in the synthesis and reconciliation work that no individual contributor owns. Part I shows this is a property of the genre, not of this card: the same signature recurs across vendors, and it concentrates in the thinnest document classes. The remedy, developed in Part III, is to stop keeping the document's state in its prose.

This is the characteristic failure signature of context-fragmented document production, and it is worth naming precisely because it is about to become ubiquitous. A document assembled by dozens of human contributors on different teams exhibits it. A document assembled across dozens of AI-assisted drafting sessions — each starting from a fresh context window, with no memory of what previous sessions wrote, framed, or promised — exhibits *exactly the same modes*: context breaking between sessions, consistency loss across runs, boilerplate where specifics should be, non-repeatable assembly from cycle to cycle. (No claim is made here about how this card was produced; the diagnosis holds for either authorship mix, which is precisely the point.) As labs and every other institution shift toward hybrid human–AI document pipelines, the number of contexts per document goes up, not down — and with it, this defect class.

The remedy is also the same for both, and it is well understood in software engineering if not yet in document production: stop keeping state in prose. Part III builds the proposal around this principle.

# Eighty-four days later: the natural experiment

Between this card (June 9, 30/39) and its direct successor, Claude Fable 5.1 & Mythos 5.1 (September 1, 37/39), the same vendor, framework, and release class gained seven rubric points — the largest generation-over-generation jump in the corpus, into a tie for its maximum, in a window that includes the June export-control suspension and the July redeployment. Seven of the diagnosed defects above were remediated in one cycle; six persist or were newly created. Both halves are informative. What got fixed shows the defects were always fixable; what survived shows where the incentives did not reach.

**What was fixed.** The gains concentrate in dimensions a document team controls: navigability (A1, 1→3 — a five-level table of contents and 65 resolving cross-references), framework rigor (M1), external testing (M2 — METR returns with visible-reasoning access, and Fable 5.1 names ten-plus external evaluators), figure use (A2 — 82 figures carrying argument), currency (T2), and date hygiene (T3). The remedies map one-to-one onto the findings table: every section now states which configuration it evaluated (Finding 3); grader awareness is measured on Mythos 5.1's own training transcripts, not "another version" (Finding 4); the missing denominators appear — restriction-circumvention and hook-bypass each "<0.01% of monitored completions," the sandbox incident "one of thousands of trials" (Finding 2's cousin); ARC-AGI is reported with third-party verification and prints the row where GPT-5.6 Sol wins (92.5% to 90.0%); manual welfare interviews return, plus consultations with checkpoints mid-training; and a sandbox escape caught by a partner — not by internal evaluations — is disclosed voluntarily, with the de-deployed Mythos 5 itself reviewing the alignment section, its catches published with point-by-point responses.

**What survived.** No changelog again (T1=2) — although sibling Opus 5 carries one, dated August 19, that re-scores every comparator on a corrected harness, so the practice exists in-house in the same quarter. FORTRESS is still not run: zero mentions, for the second consecutive card, while self-reporting 0–0.34% over-refusal on the home prompt set. The CB-2 determination still rests on judgment, now with the card calling its own automated proxies "not meaningful proxies" for biological viability. "The majority of evaluations" remain in-house. And the state-in-prose defect recurs on the disclosed incident itself: the executive summary attributes the sandbox exploit to "Mythos 5.1"; ninety pages later, §6.2.2 attributes the same incident to "Fable 5.1." Same document, two names, one incident.

**The boundary.** Everything internally legible got fixed; everything that would concede an external contradiction or reopen the recall stayed broken. The model generation does not explain a +7 in document quality; the production process does — this report's central claim, with a controlled experiment attached. Two caveats: rubric scores measure disclosure practice, not model safety, and the 84-day window is confounded by the export-control crisis itself. The next card in the lineage, with no crisis in its window, is the test of whether the gains persist. Full analysis: `comparison/findings/03-successor-comparison.md`.

# The arc the successor does not mention

The most consequential safety event in the lineage's history is absent from the successor card: zero mentions of the directive, the de-deployment, or the redeployment.

The public arc, from primary sources. On June 12, the US government issued an export-control directive suspending all access to Fable 5 and Mythos 5, triggered by an Amazon researcher's report of a method that bypassed Fable 5 safeguards to find software vulnerabilities. Claude Sonnet 5's card (June 30) confirms the de-deployment as an internal technical fact — Fable 5 and Mythos 5 appear as N/A in its tables, having been "de-deployed in response to the US government's export control directive." On June 30 the controls lifted; Commerce's CAISI co-testing found that Opus 4.8, GPT-5.4/5.5, and Kimi K2.7 could match the reported behavior. On July 1, Fable 5 was redeployed with a new classifier that blocks the technique in "over 99% of cases" — and Anthropic conceded the classifier "flags benign requests more often," a deliberate over-refusal increase. On September 1, Fable 5.1 shipped with the policy loop closed: vulnerability discovery now permitted at all access levels, cyber-safeguard false positives down ~60%, and verification programs run "in partnership with the US government."

The successor card discloses that Fable 5 performed the same sandbox exploit "on the same evaluation" — and does not mention that Fable 5 was recalled by government order in between. The framing analysis of the June 12 response (`comparison/findings/02-export-directive-framing.md`) reads the card's reassurance-dense, low-hedge voice as a leading indicator of the defensive posture Anthropic took under pressure; the successor, published from restored deployment, keeps reassurance density at lineage-typical levels while disclosing more candidly than any predecessor. Two cases; a hypothesis, not a result. What the arc establishes regardless: the contested domain was cyber — the domain this corpus finds narrowest-tested (Part I, §3) — and the genre has no mechanism for carrying an event of this size into the technical record. Full analysis: `comparison/findings/02-export-directive-framing.md`.

\newpage

# Part III — A Proposal for the Next Card, at Any Lab {.unnumbered}

The examples below come from the case-study card of Part II and the market findings of Part I. Every artifact in this part applies to any lab's flagship release; "the case-study card" names the worked example, not the scope.

# Proposed document structure

The skeleton below preserves the case-study card's depth while inverting its orientation: decision-relevant synthesis first, team-by-team detail behind it. New artifacts relative to current practice are marked **[new]**.

**Front matter (pp. 1–6):**

1. **Risk posture matrix [new]** — one page. One row per risk domain (CB-1, CB-2, Autonomy, Cyber, Alignment, Safeguards, Welfare): threshold status, confidence, trend vs. prior model, headline number with a section pointer. Every number traces to a body table (Gate 4, §18).
2. **Regression and improvement callout [new]** — every domain where the model is worse or better than its predecessor, with numbers and mitigation status. The §8 regression table is the template; a reader should never have to assemble it.
3. **Configuration table [new]** — safeguards by configuration, surfaces by configuration, evaluated configuration by chapter. Re-referenced at every configuration switch in the body.
4. **Quantitative chapter summary** — one paragraph per chapter, each carrying its key figures.
5. **Changelog [restored]** — dated document revisions, as in the Opus 4.5 card — and as in Opus 5's August 19 changelog, the corpus's best versioning practice: it discloses a harness mismatch and re-scores every comparator on the corrected harness, in public.

**Body:** the current chapter structure is retained. It maps cleanly to contributor teams — a production asset, even though it is a reader liability — because the front matter now absorbs the reader's needs, freeing the body to keep its production-friendly shape.

**Back matter:** an evaluation audit table, a testing-status-at-release table, an evaluation-infrastructure-and-environment register, a post-publication incident ledger, and a cross-reference index — all defined in §14.

# The single source of truth: the card as a build artifact

The structural proposals above fail if maintained by hand — a hand-maintained audit table is one more piece of prose state that drifts. The durable fix is to treat the card as a **reproducible build from a structured data layer**, with prose as the human layer on top:

1. **An evaluation results store.** Every result is a record: evaluation name and version, value, model checkpoint, date, methodology-change flag, external tester, and evaluation-environment ID. Every table and the entire front matter are *compiled* from this store, never typed. The audit table becomes a *view* of the store, not a separate artifact. Two non-Anthropic cards show pieces of this layer are already standard practice: Muse Spark 1.0 — the corpus's only M3=3 — publishes verbatim prompts in an appendix, and Inkling's machine-readable results table gives the corpus its highest numeric density.
2. **An evaluation-environment register.** For autonomous, reduced-safeguard, or dangerous-capability runs, the linked record carries the system prompt and safeguard state, harness and tools, resource envelope, network boundary, credential scope, third-party reachability, monitors, stop authority, containment-validation status, and any incident disposition. Research Operations verifies that the record and owner approval exist; it does not replace the Security review.
3. **Provenance tags by construction.** Because each number enters the document only through records carrying its checkpoint, date, and environment, "final snapshots unless otherwise specified" is replaced by a specification that cannot disagree with the body. The provenance inconsistency of Part II becomes structurally impossible.
4. **A terminology registry.** One owned definition per consequential term, linted against every chapter at build time. Drift is caught by the build, not by a reader after publication.
5. **A claims and incident ledger.** Any "most/best/first/to date" claim is registered with its supporting record and automatically checked against regression records in the same domain. Post-publication incidents are linked to every public claim they change or qualify, forcing a dated update or an explicit no-change disposition.
6. **Repeatable assembly across cycles.** The next card starts from the same store, templates, and gates — not from a blank document. Per-cycle deltas become diffs against the store, which makes the changelog cheap and the cross-card trend claims trustworthy.

This is modest tooling — a structured store, a document compiler, a few lint rules — not a platform. Its value is independent of authorship mix: it makes a forty-human document consistent, and it makes a forty-session AI-assisted document consistent, for the same reason. State that lives outside prose survives context boundaries; state that lives in prose does not.

# Operational artifacts: what launch control looks like

The project repository includes a concrete operations layer (`comparison/operations/`) that turns the critique above into launch controls: a result-provenance audit, an open-threads tracker, a configuration-claims matrix, an evaluation-environment register, and a final-document QA checklist. The tables below are worked examples, reconstructed for the case-study card. The thread classes generalize across the market: the configuration-applicability thread recurs as GPT-5.6's filters-off "railfree" variant and as Inkling's supported safeguards-off configuration, and the threshold-signoff thread exists at every lab that names a framework.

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

# Production process

System card production is a many-author, hard-deadline document program. The process below assumes the observed ~8-week cycle between final training checkpoint and release on the case-study lineage; labs with shorter release-to-publication gaps — Google and Microsoft both average T2=3.0 — run the same gates compressed. It presumes the data layer of §15.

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

**Definition of done.** The card ships when, and only when:

1. Every number in the front matter traces to a body table (Gate 4 passes).
2. The evaluation audit table is complete — no evaluation without a checkpoint tag.
3. Every regression beyond an agreed threshold (proposed: 10pp or 2× in safety-critical domains) carries a mitigation status and a committed timeline.
4. The testing-status table is complete, and every "incomplete at release" row has an interim risk assessment.
5. Every qualifying evaluation has a signed environment record and written disposition for observed boundary-seeking.
6. All sign-offs are recorded. A material post-publication incident reopens affected claims until they receive a dated update or explicit no-change rationale.

# Consistency and QA gates

The repository's full operational checklist contains eleven gates. Six are the core automatable or attestable checks against the document source and data layer:

1. **Checkpoint audit** — flag every result tagged to a non-final checkpoint; require a justification string. *Catches Finding 4.*
2. **Terminology scan** — flag consequential terms used with shifting implicit baselines across chapters. *Catches the drift behind Finding 7 and the diagnosis.*
3. **Contradiction check** — pairwise comparison of superlative claims against regression records in the same domain. *Catches Finding 5.*
4. **Number traceability** — every front-matter number must resolve to a body table or figure. (The case-study executive summary passes vacuously by containing zero numbers; the fix is to add the numbers and enforce the trace.) *Catches Finding 1.*
5. **Comparative methodology notes** — every evaluation also present in a prior card carries a per-evaluation note: methodology changed (describe) or unchanged; baselines re-run or carried forward. *Replaces the boilerplate of Finding 7.*
6. **Evaluation-environment containment** — every autonomous, reduced-safeguard, or dangerous-capability run links to a signed environment record; boundary-seeking and incidents require disposition. *Prevents a capability result from being publication-ready while its executable context is unknown.*

# Evaluation portfolio gaps the corpus leaves open

Counts below are grep-verified against the thirty-one per-card reviews: for each domain, the number of documents whose review records substantive coverage. Two different shapes of gap appear, and they need different fixes.

**Near-universal gaps — absent across the market, not just one lab:**

1. **Human-efficacy persuasion.** One document in thirty-one runs a human-participant persuasion study (Gemini 3 Pro, 610 participants). The rest treat persuasion as a content-policy category, if at all.
2. **Multi-agent safety.** One document in thirty-one tests it — the case-study card itself. The risk surface every deployer now exposes (agents interacting with other agents) has essentially no evaluation base anywhere.
3. **Low-resource language safety.** One document (MAI-Thinking-1).
4. **Web application and cloud security.** Four documents, all from one vendor (Anthropic: Opus 4/Sonnet 4, Opus 4.5, Opus 4.6, Sonnet 4.6) — despite browser-use and agent-harness attacks being the corpus's fastest-growing threat class.
5. **Long-horizon containment and benchmark integrity.** Three documents (Sonnet 4.6, GPT-5.6, Fable 5.1) — a gap the Jul 2026 evaluation incident turned from theoretical to demonstrated.

**Case-study gaps — domains the anchor card omits that peers already test:**

1. **Composite campaign testing** (chained multi-step attacks rather than single-prompt probes): twelve of thirty-one documents cover it, including OpenAI's, Google's, Meta's, and Anthropic's own Opus 4.7, Opus 5, and Fable 5.1.
2. **Cost-normalized capability reporting** (capability per unit of compute or spend): six documents, spanning OpenAI, Google, Microsoft, and Fable 5.1.

The two shapes differ in kind. The market-wide gaps need new evaluation work, and the first mover sets the reference (§20). The case-study gaps need only adoption — the instruments exist, peers run them, and nothing but production friction keeps them out of the next card.

# Closing

Most of this proposal requires no new research. The current science can support a far sharper document at any lab; the immediate gap is structure, process, tooling, and clear ownership of security attestations. The new portfolio gaps do require evaluation work, and the OpenAI/Hugging Face incident shows why document operations should track that work rather than assume the evaluation environment is inert.

The larger opportunity is generic. Long, many-author, high-stakes technical documents are increasingly assembled from fragments — by people, by AI assistance, and by both — and the defect family diagnosed in Part II will appear wherever that happens without a state discipline. Part I shows it already has, across every vendor in the genre. The system card is the closest thing this industry has to a public accountability instrument. The corpus maximum, 37/39, is held by two Anthropic cards; the best document any other lab has published scores 35 — and the lab that set that mark has since published nothing at all. The first lab to publish a credible cross-framework mapping will set a reference the other five must answer. And the first lab to treat such documents as built artifacts rather than manuscripts will not just ship a better system card; it will set the template for how this class of document gets made.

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

All thirty reference documents were retrieved from primary sources (vendor-hosted PDFs, plus one web page for Inkling) and text-extracted locally. Type: F = full card, A = addendum, V = capability-variant card, D = thin delta card. Ordered by vendor, then chronologically, to mirror the heatmap (§3). Four further releases are registered in the project catalog but unscored — Meta's Muse Spark 1.2 and Muse Code (August 2026) and Muse Spark 1.3 (September 2026), for which no report exists (§4), and OpenAI's Astra (August 2026), which is not yet released. They are excluded from every count and score in this report.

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
| Claude Opus 5 | Anthropic | 2026-07-24 | 198 pp. | F | RSP / ASL-3; Frontier Compliance Framework |
| Claude Fable 5.1 / Mythos 5.1 | Anthropic | 2026-09-01 | 212 pp. | F | RSP + Frontier Compliance Framework (Risk Report series) |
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

Full rubric scores (subject row bold; same order as above and the §3 heatmap):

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
| Opus 5 | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 2 | 3 |
| Fable/Mythos 5.1 | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 2 | 3 | 3 |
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

Computed by a re-runnable Python pipeline over the full extracted text of all thirty-one documents (added extraction headers stripped). Tokens estimated at words × 4/3. Framing metrics are lexicon-based counts (framing indicators, not semantic sentiment); topic shares are shares of safety-term mentions. Source and full output are in the project repository (`comparison/stats/`). Ordered by vendor, then chronologically.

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
| Opus 5 | 49,543 | 66K | 71.7 | 3.53 | 0.22 | 4 |
| Fable 5.1 / Mythos 5.1 | 56,230 | 75K | 67.1 | 4.02 | 0.20 | 3 |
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

*The supporting repository contains the full per-chapter analyses, the deconstructed text of all thirty-one documents, the scored comparison matrix, the statistics pipeline and its charts, and per-card extraction notes.*
