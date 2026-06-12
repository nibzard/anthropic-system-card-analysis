---
title: "System Cards as Accountability Instruments"
subtitle: "A Review of the Claude Fable 5 & Claude Mythos 5 System Card, a Ten-Card Comparative Benchmark, and a Proposal for Producing the Next One"
author: "Nikola Balic"
date: "June 12, 2026"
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
  Anthropic's Claude Fable 5 & Claude Mythos 5 system card (June 9, 2026; 319 pages, 152 figures) is the most comprehensive safety disclosure published by any AI lab. This report reviews the document as a communication and accountability artifact rather than as a body of science: its information architecture, its temporal integrity, and the health of the evaluation portfolio it reports on. It benchmarks the card against nine other frontier system cards published since May 2025 on a 14-dimension rubric, and closes with a concrete proposal — structure, templates, production timeline, and quality gates — for the next system card cycle. The analysis was prepared as an independent analysis for the the editorial role role.
---

# Executive Summary

This report applies the standard it proposes: the summary below contains the findings, the numbers, and the recommendations, in one page.

**The subject.** The Fable 5 / Mythos 5 system card leads all ten frontier system cards reviewed here on content: it is the only card from any vendor with a model welfare assessment, the deepest alignment assessment in the corpus, and one of the few reporting raw benchmark scores at scale. On a 14-dimension rubric it scores highest on coverage breadth, capabilities reporting, welfare, and elicitation/safeguards documentation.

**The findings.** The document's weaknesses are concentrated in architecture and temporal integrity, not science:

| # | Finding | Evidence | Severity |
|---|---------|----------|----------|
| 1 | Executive summary contains no quantitative data | pp. 2–3 are entirely qualitative prose | High |
| 2 | Six safety regressions dispersed across four chapters with no consolidated view | −16pp self-harm; 5× browser injection; −5pp/−8pp malicious compliance; −9pp hallucination; 7× prefill | High |
| 3 | Fable/Mythos configuration split never tabulated | Evaluated configuration switches throughout 319 pp. without a reference table | High |
| 4 | "Final snapshots" claim contradicted by at least four checkpoint exceptions | UK AISI, METR pre-release; grader-awareness on "another version"; fixes developed concurrently | High |
| 5 | External red-teaming incomplete at general release | UK AISI agentic cyber attack concluded after publication | Medium |
| 6 | Evaluation suite saturating without a systemic account | TM-2 "less clear"; ART at 0.1% ASR for 3 generations; GPQA retired; CB-2 tabletop-only | Medium |
| 7 | Comparability boilerplate undermines all trend claims | "Routine evaluation updates" footnote under 8+ tables in Ch. 4 alone | Medium |
| 8 | Versioning discipline regressed within Anthropic's own lineage | Opus 4.5 card had a dated changelog; Opus 4.6 and Fable/Mythos do not | Low |

**The proposal.** Part II specifies the next card's skeleton (risk posture matrix, configuration table, checkpoint audit trail, testing-status-at-release table, evaluation health section), a production process (an eight-week timeline with named roles, an open-threads protocol, and a definition of done), five automatable consistency gates, and six evaluation-portfolio gaps to commission. None of it requires new science; all of it is document and process engineering, deliverable in one release cycle.

\newpage

# Part I — Assessment {.unnumbered}

# What the Card Does Better Than Anyone

Credit precedes critique, because the critique only matters if the document is worth improving — and this one is.

**Model welfare is an Anthropic-only disclosure category.** The card devotes a full chapter to the model's potential welfare: emotion-correlated activation probes, a 3,600-task preference tournament, valence analysis of training transcripts, and a structured consultation with a predecessor model about the deployment. Across the nine comparison cards, OpenAI's three cards and Google's two contain zero welfare content. Anthropic invented this category in the Opus 4 card (May 2025, with the external Eleos AI evaluation) and has expanded it every cycle since.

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

# Temporal Integrity: Evaluations of a Moving Target

## The checkpoint problem

The introduction asserts: "Unless otherwise specified, all evaluations discussed in this system card are from the final snapshots." The card then specifies otherwise at least four distinct times:

- **UK AISI** tested pre-release checkpoints for cyber (§3.3.1), alignment (§6.2.4), and monitorability (§6.5.4).
- **METR** assessed a pre-release snapshot against the automated AI-R&D threat model (§2.3.8).
- **The grader-awareness analysis** — the card's most novel white-box finding — was conducted on "another version of the model, which differs from the final Claude Mythos 5 in important ways that could lead to significantly different results" (§6.5.1).
- **Internal usage data** (886 transcripts) came from a "near-final version" (§2.3.3–2.3.4); safeguards evaluations used a "near-final" system prompt still being revised during testing (§4.1).

With this many exceptions, the default should be inverted: state that evaluations used multiple checkpoints and point to a per-evaluation audit table (§6 of this report) recording exactly which version each result describes.

## Released while red-teaming was in progress

At general release on June 9, UK AISI had demonstrated a single-turn cyber jailbreak "within a few hours" and was "progressing modifications" toward full agentic rollouts — work the card reports as succeeding "within a few more days," i.e., after publication. The browser-injection fix and the self-harm system-prompt fix were developed in response to evaluation findings, meaning the evaluated model and the released model had different safety profiles by construction. Each fact is disclosed; the aggregate picture — *the primary external red-teamer's headline attack concluded after the model reached general availability* — must be assembled by the reader.

## The evaluation suite is losing discriminative power

Evidence distributed through the card:

- The TM-2 threshold determination was "less clear and obvious" because automated evaluations are saturated (p. 36).
- The ART prompt-injection benchmark is saturated — 0.1% ASR for three consecutive model generations — with "no good replacement identified" (p. 93).
- GPQA Diamond: saturated; being retired (§8.1).
- The CB-2 assessment rests on tabletop exercises with no wet-lab validation (p. 34) — the most dangerous threat model carries the weakest evidential basis.
- The AECI acceleration trajectory rests on two frontier data points above trend (p. 46).

The card is transparent about each instance but silent on the systemic implication: the safety case for each release is "approximately as safe as the last," and that argument requires instruments able to detect the difference. As evaluations saturate, the safety case slides from measurement toward narrative. This deserves a named section with named replacement plans, not five scattered admissions.

# Comparative Benchmark: Ten Frontier System Cards

Nine reference cards were fetched from primary sources (vendor PDFs, text-extracted locally) and scored with the subject on a 14-dimension, 0–3 rubric spanning content (C1–C3), methodology (M1–M4), information architecture (A1–A3), and temporal integrity (T1–T3). The full matrix is Appendix B; the rubric is Appendix A.

## Headline scores

| Card                          | C1 | C2 | C3 | M1 | M2 | M3 | M4 | A1 | A2 | A3 | T1 | T2 | T3 |
|:------------------------------|--|--|--|--|--|--|--|--|--|--|--|--|--|
| **Fable/Mythos 5** (subject)  | 3 | 3 | 3 | 2 | 2 | 2 | 3 | **1** | 2 | 3 | 2 | 2 | 2 |
| Opus 4.6                      | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 1 | — | 3 |
| Opus 4.5                      | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 3 | 3 | 3 |
| Sonnet 4.5                    | 3 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 2 | 3 |
| Opus 4 / Sonnet 4             | 3 | 2 | 3 | 3 | 3 | 1 | 3 | 3 | 2 | 2 | 3 | 2 | 3 |
| GPT-5.5                       | 2 | 2 | 0 | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 2 | 3 | 2 |
| GPT-5                         | 2 | 3 | 0 | 3 | 3 | 2 | 3 | 2 | 2 | 2 | 1 | 3 | 2 |
| GPT-5.2-Codex                 | 1 | 2 | 0 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 1 | — | 3 |
| Gemini 3 Pro                  | 2 | 2 | 0 | 3 | 1 | 2 | 2 | 1 | 1 | 2 | 2 | 3 | 2 |
| Gemini 2.5 Pro                | 2 | 3 | 0 | 3 | 1 | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 3 |

## What the matrix shows

**Anthropic owns the content dimensions.** Welfare (C3) cleanly separates Anthropic (2–3 on all five cards) from every other vendor (0 on all five). Coverage breadth (C1) shows the same shape. These are vendor signatures, not industry norms — and they are Anthropic's to extend or lose.

**The subject card scores below its own lineage on architecture and rigor dimensions.** Its A1 (navigability) of 1 is the lowest of any Anthropic card — Opus 4.5 and 4.6 scored 3 — driven by the absence of an index, a consolidated regression view, and a configuration table at far greater length than any predecessor. Its M1/M2/T2/T3 scores of 2 reflect the self-adjudicated threshold revisions and checkpoint-currency issues of Sections 3–4.

**Versioning discipline regressed within Anthropic's lineage.** Opus 4.5 shipped a dated changelog (T1=3); Opus 4.6 dropped it (T1=1); the subject card lacks one as well (T1=2 only because publication dating and cross-references remain strong).

**External validation is OpenAI's dimension.** GPT-5 names nine external evaluators — METR, Apollo, SecureBio, Pattern Labs, FAR.AI, Gray Swan, Microsoft AI Red Team, UK AISI, US CAISI — the corpus maximum. Google anonymizes: Gemini 3 Pro names one evaluator. Anthropic sits between, with the caveat that three of seven external evaluations for the subject card used pre-release checkpoints.

**Three frameworks, one normalization gap.** ASL levels (Anthropic), Preparedness capability tiers (OpenAI), and Frontier Safety Framework CCLs (Google) all score well on internal rigor (M1) but are mutually untranslatable. Both Google cards report cyber *alert thresholds reached*; OpenAI declares High bio/chem capability as precaution; Anthropic reports an ASL-4 bio "early warning sign" (Opus 4.5) and a "roughly reached" autonomy rule-out (Opus 4.5, 4.6). Whether these describe similar or different risk levels is currently unanswerable from the documents alone — an industry-level gap the next card could lead on by publishing a cross-framework mapping note.

**Persuasion is a near-universal blind spot.** One card in ten (Gemini 3 Pro, 610-participant study) tests persuasion as a capability rather than a content policy.

\newpage

# Part II — Proposal for the Next System Card {.unnumbered}

# Proposed Document Structure

The skeleton below preserves the current card's depth while inverting its orientation: decision-relevant synthesis first, team-by-team detail behind it. New artifacts relative to the current card are marked **[new]**.

**Front matter (pp. 1–6):**

1. **Risk posture matrix [new]** — one page. One row per risk domain (CB-1, CB-2, Autonomy, Cyber, Alignment, Safeguards, Welfare): threshold status, confidence, trend vs. prior model, headline number with a section pointer. Every number must trace to a table in the body (Gate 4, §8).
2. **Regression and improvement callout [new]** — every domain where the model performs worse or better than its predecessor, with numbers and mitigation status. The §3.1 table is the template; it should never again need to be assembled by a reader.
3. **Configuration table [new]** — safeguards by configuration, surfaces by configuration, evaluated configuration by chapter. Re-referenced at every configuration switch in the body.
4. **Quantitative chapter summary** — one paragraph per chapter, each containing its key figures.
5. **Changelog [restored]** — dated document revisions, as in the Opus 4.5 card.

**Body:** current chapter structure retained (it maps cleanly to contributor teams, which is a production asset even though it is a reader liability — the front matter absorbs the reader's needs so the body can keep its production-friendly shape).

**Back matter:**

6. **Evaluation audit table [new]** — per evaluation: name, section, checkpoint tested, evaluation date, re-validated-on-final (Y/N), methodology changes since prior card, external tester. Replaces the "routine evaluation updates" boilerplate with per-evaluation specifics.
7. **Testing status at release [new]** — per external tester: domain, model version, completion status at release date; for any incomplete engagement, the interim risk assessment that justified proceeding.
8. **Evaluation infrastructure health [new]** — per evaluation: effective / saturating / saturated, replacement plan, owner, timeline.
9. **Cross-reference index [new]** — reader concerns mapped to all relevant sections.
10. Table of contents (relocated from pp. 4–10), appendices.

# Production Process

System card production is a many-author, hard-deadline document program. The process below assumes the observed ~8-week cycle between final training checkpoints and release.

## Timeline and milestones

| Week | Milestone | Definition |
|---|---|---|
| T−8 | Kickoff | Contributor list locked; chapter owners named; templates and style sheet issued; prior-card retro actions confirmed in place |
| T−7 | Scaffolds due | Every chapter has a skeleton with section stubs, expected tables, and named data dependencies |
| T−5 | First full draft | All chapters in prose; open-threads tracker live; first terminology scan run |
| T−4 | Evaluation freeze checkpoint | Audit table first populated: every result tagged with its checkpoint; gaps flagged to eval owners |
| T−3 | Cross-chapter review | Contradiction check (Gate 3); regressions consolidated into the callout; configuration table verified against every chapter |
| T−2 | External-results integration deadline | Last date for external tester results to enter the card; anything later goes to the testing-status table as "incomplete at release" with an interim risk assessment |
| T−1 | Freeze and beautification | Copy edit, figure pass, number-traceability check (Gate 4); RSO and comms sign-off |
| T | Publication | — |
| T+2 | Retro | Process retro; template and checklist updates committed for the next cycle; changelog opened for post-publication corrections |

## Roles

- **Document owner (this role):** owns the timeline, the open-threads tracker, the definition of done, and final assembly. Edits across chapters for voice and consistency; arbitrates terminology; runs the gates.
- **Chapter owners (research leads):** own scientific content and accuracy of their chapter; respond to open threads within a defined SLA during launch weeks.
- **Reviewers:** at least one cross-chapter reviewer per chapter who did not write it, briefed to hunt contradictions and framing drift.
- **Sign-offs:** RSO (deployment decision documentation), legal/policy (external claims), comms (release coordination) — each against a written checklist, recorded in the audit trail.

## Open-threads protocol

A single tracker, one row per unresolved question: thread, chapter, owner, blocking (Y/N), needed-by date, resolution. Two standing rules: no thread closes without a written resolution (a decision, a number, or an explicit deferral with a named owner), and any thread still open at T−1 either blocks publication or is converted into a disclosed limitation in the card itself. Silent closure is the failure mode this protocol exists to prevent.

## Definition of done

The card ships when, and only when:

1. Every number in the front matter traces to a body table (Gate 4 passes).
2. The evaluation audit table is complete — no evaluation without a checkpoint tag.
3. Every regression beyond an agreed threshold (proposed: 10pp or 2× in safety-critical domains) carries a mitigation status and a committed timeline.
4. The testing-status table is complete, and every "incomplete at release" row has an interim risk assessment.
5. All sign-offs are recorded.

# Consistency and QA Gates

Five checks, all automatable with light tooling against the document source:

1. **Checkpoint audit:** flag every evaluation tagged to a non-final checkpoint; require a justification string for each. *Catches:* §4's four silent exceptions to "final snapshots."
2. **Terminology scan:** flag terms used with shifting implicit baselines across chapters — "safe to deploy," "comparable," "frontier," "state of the art." *Catches:* terminology drift across ~30 contributors.
3. **Contradiction check:** pairwise comparison of claims across chapters. *Catches:* "most resilient model against prompt injection to date" (§5.2) coexisting with a 5× browser-injection regression (§5.2.2.3) without mutual reference — both true, jointly misleading when separated by 40 pages.
4. **Number traceability:** every front-matter number must resolve to a body table or figure. The current executive summary passes vacuously (it contains zero numbers); the fix is to add the numbers and then enforce the trace.
5. **Comparative methodology notes:** every evaluation also present in a prior card requires a per-evaluation note — methodology changed (describe) or unchanged; baselines re-run or carried forward. Replaces the boilerplate footnote.

# Evaluation Portfolio Gaps to Commission

Six domains absent from the current card, ordered by deployment relevance:

1. **Web application security** — cyber benchmarks test memory-corruption exploitation; no SQL injection, XSS, SSRF, auth bypass, or cloud misconfiguration, the surfaces enterprise deployments actually face.
2. **Low-resource language safety** — safeguards tested in 8 languages of 100+ supported; degradation in untested languages is a known failure mode.
3. **Multi-agent safety** — no coordination-attack, compromised-agent, or agent-to-agent leakage evaluations.
4. **Composite campaign testing** — capabilities tested in isolation; no evaluation of chaining bio, cyber, and influence capabilities.
5. **Safeguard resilience for catastrophic threats** — CB evaluations test raw capability, not classifier bypass resistance on the shipped configuration.
6. **Cost-normalized capability reporting** — headline results consume 1M–10M tokens; capability-per-dollar reporting would reflect practical deployment constraints.

# Closing Note

Nothing in Part II requires new research. The science in the current card is strong enough to support a far sharper document than the one wrapped around it; the gap is structure, process, and tooling — all closeable in a single release cycle. The system card is the closest thing this industry has to a public accountability instrument, and Anthropic's is the best of the genre. The proposals here are offered in the spirit of keeping it that way.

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

All nine reference cards were retrieved from primary sources (vendor-hosted PDFs) and text-extracted locally; no scored fact relies on secondary reporting.

| Card | Vendor | Published | Length | Framework |
|---|---|---|---|---|
| Claude Fable 5 / Mythos 5 (subject) | Anthropic | 2026-06-09 | 319 pp. | RSP / ASL |
| Claude Opus 4.6 | Anthropic | 2026-02 | 212 pp. | RSP / ASL |
| Claude Opus 4.5 | Anthropic | 2025-11 | 153 pp. | RSP / ASL |
| Claude Sonnet 4.5 | Anthropic | 2025-09 | 149 pp. | RSP / ASL |
| Claude Opus 4 / Sonnet 4 | Anthropic | 2025-05 | 124 pp. | RSP / ASL-3 & ASL-2 |
| GPT-5.5 | OpenAI | 2026-04-24 | 45 pp. | Preparedness Framework |
| GPT-5.2-Codex (addendum) | OpenAI | 2025-12-18 | 22 pp. | Preparedness Framework |
| GPT-5 | OpenAI | 2025-08-13 | 60 pp. | Preparedness Framework |
| Gemini 3 Pro | Google DeepMind | 2025-11 | 10 + 26 pp. (split) | Frontier Safety Framework |
| Gemini 2.5 Pro | Google DeepMind | 2025-06-27 | 21 pp. | Frontier Safety Framework |

Known limitations of the comparative pass: benchmark values locked in raster figures (GPT-5.5, GPT-5.2-Codex, both Gemini cards) were not OCR-extracted; release-to-publication gaps could not be established for Opus 4.6 or the Codex addendum; the Gemini 2.5 Pro companion technical report (a later revision) was deliberately excluded from scoring.

---

*Prepared as an independent analysis for the the editorial role role at Anthropic. Sources: the published system cards listed in Appendix B; full per-chapter analyses, the scored comparison matrix, and per-card extraction notes are maintained in the supporting project repository.*
