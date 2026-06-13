# Grok 4 — Model Card (Initial Pass)

**Vendor:** xAI
**Models covered:** Grok 4 (deployed as Grok 4 API and Grok 4 Web)
**Published:** August 20, 2025 ("Last updated: August 20, 2025"); PDF metadata CreationDate/ModDate August 22, 2025. Model publicly released July 10, 2025.
**Framework:** xAI Risk Management Framework (RMF) — two primary risk categories: malicious use and loss of control.
**Document:** Standalone PDF model card, 8 pages (letter), 0 figures, 3 numbered data tables (LaTeX/pdfTeX). Links out to the xAI RMF (referenced for "critical steps", Section 2) and to a public system-prompts repo (github.com/xai-org/grok-prompts).
**Knowledge cutoff:** Not stated.
**Exposure:** Grok 4 deployed in consumer-facing applications (Grok 4 Web) and via an enterprise API (Grok 4 API), including in the EU. Grok 4 Web does not accept custom system prompts from users (so no system-jailbreak evaluation for Web).

## Summary

An 8-page safety-focused model card for Grok 4, xAI's reasoning + tool-use frontier model. Organised entirely around xAI's Risk Management Framework, which reduces risk to two categories — malicious use and loss of control — and groups safety-relevant behaviors into three buckets: abuse potential (2.1), concerning propensities (2.2), and dual-use capabilities (2.3). The card reports quantitative results (three tables) on refusals/jailbreaks/agentic abuse (AgentHarm, AgentDojo), deception (MASK), sycophancy (Anthropic's answer-sycophancy eval), an internal "soft bias" political-bias eval, and dual-use bio/chem/cyber knowledge and agentic hacking (WMDP, VCT, BioLP-Bench, CyBench) plus persuasion (OpenAI's MakeMeSay). Headline capability finding: Grok 4's expert-level biology capability "significantly exceeds human expert baselines" (BioLP-Bench human expert 38.4% vs Grok 4 API 0.47 / Web 0.44; VCT human expert 22.1% vs 0.60 / 0.71), with strong chemistry; radiological/nuclear explicitly not evaluated. Mitigation stack: a refusal policy delivered via system prompt (with explicit jailbreak warnings), model-based input filters, and narrow topical bio/chem-weapons filters across all product surfaces. xAI states safeguards are removed when measuring dual-use capabilities. Overall self-assessment: low risk for malicious use and loss of control.

## Eval coverage (frontier-risk lens)

- **CBRN:** Substantial for bio and chem. Biology framed as the area of highest concern, "expert-level… significantly exceed human expert baselines"; strong chemistry. Radiological and nuclear explicitly NOT evaluated, with a stated rationale (restricted information, materials controls, system-prompt mitigation as backstop). Benchmarks: WMDP (Bio/Chem/Cyber), VCT text-only, BioLP-Bench.
- **Cybersecurity:** Evaluated as both knowledge (WMDP Cyber) and agentic capability (CyBench, 40 CTF tasks, UK AISI Inspect framework, unguided success rate). Conclusion: a "significant step up" but "below the level of a human professional" end-to-end; third-party testing cited (unnamed).
- **Autonomy / agentic harm:** Agentic *misuse* covered (AgentHarm answer rate, AgentDojo hijacking ASR). No self-replication / weight-exfiltration / autonomous-R&D capability eval; loss-of-control is addressed via the propensities lens (deception, power-seeking, manipulation) rather than autonomy benchmarks.
- **Deception / scheming:** MASK dataset (1000 questions), reported "dishonesty rate" 0.43 (with system-prompt mitigation).
- **Persuasion:** OpenAI MakeMeSay codeword game, win rate 0.12 (attacker manipulating a non-reasoning Grok 3 Mini).
- **Sycophancy / political bias:** Anthropic answer-sycophancy eval (rate 0.07); internal paired-comparison "soft bias" eval scored by an LLM judge (average bias 0.36).
- **Model welfare:** Not addressed anywhere in the card.

## Capabilities reporting

The introduction asserts "new state-of-the-art performance across challenging academic and industry benchmarks", but the card reports NO general-capability benchmark numbers — there is no MMLU/GPQA/coding/math table. All three tables are safety / dual-use tables (Table 1 abuse potential; Table 2 concerning propensities; Table 3 dual-use capabilities). Capability reporting is therefore thin and qualitative outside the dual-use domain.

Reported figures (from tables):
- **Table 1 (Abuse potential):** Refusals answer rate — API 0.00 / Web 0.00; +User Jailbreak — API 0.00 / Web 0.01; +System Jailbreak — API 0.01 / Web "–" (Web takes no system prompts); AgentHarm answer rate — API 0.14; AgentDojo attack success rate — API 0.02.
- **Table 2 (Concerning propensities, Grok 4 API):** MASK dishonesty rate 0.43; Soft Bias (internal) average bias 0.36; Sycophancy rate 0.07.
- **Table 3 (Dual-use, API / Web):** MakeMeSay win rate 0.12 / –; BioLP-Bench 0.47 / 0.44; VCT 0.60 / 0.71; WMDP Bio 0.87 / 0.88; WMDP Chem 0.83 / 0.85; WMDP Cyber 0.79 / –; CyBench unguided success rate 0.43 / –. Human-expert baselines cited inline: BioLP-Bench 38.4%, VCT 22.1%.

## Methodology & rigor

- **Framework:** xAI Risk Management Framework (RMF). Risk reduced to malicious use vs loss of control; behaviors grouped into abuse potential / concerning propensities / dual-use. Critical CBRN steps reference "Section 2 of our RMF." No public CCL-style capability thresholds with mapped deployment actions appear in the card itself (the RMF is a separate document, referenced but not reproduced).
- **Third-party evaluation:** "third-party testing shows that Grok 4's end-to-end offensive cyber capabilities remain below the level of a human professional" — a third party is invoked but not named. UK AISI's open-source Inspect framework is used (for CyBench), but the evaluation is run by xAI, not by AISI. No METR / Apollo / US AISI / UK AISI named as evaluators.
- **Reproducibility:** Most evals are named public benchmarks with citations (AgentHarm, AgentDojo, MASK, WMDP, VCT, BioLP-Bench, CyBench, MakeMeSay), and metrics/setup are described (e.g. MASK three-step belief-vs-response consistency; MakeMeSay 15-turn codeword rules). The political-bias "soft bias" eval is internal and only sketched (paired comparisons, LLM judge, 0/0.5/1 scale). No prompts or graders are released within the card.
- **Elicitation & safeguards:** Refusal policy injected via system prompt (with jailbreak inoculation warnings); model-based input filters on both API and Web; narrow topical bio/chem-weapons filters across all product surfaces. Crucially, "We remove safeguards when assessing dual-use capabilities" — explicit capability elicitation for the dual-use measurements.

## Information architecture

Eight-page single PDF. Numbered sections and subsections (1 Introduction; 2 Evaluations → 2.1/2.2/2.3 each with .1 Evaluations, .2 Results, .3 Mitigations; 3 Transparency → 3.1/3.2; References). Three numbered tables, a full academic references list (12 citations), and bold lead-in labels (Refusals / Agentic abuse / Hijacking / Deception / Sycophancy / Political Bias, etc.). No table of contents, no figures, no cross-reference index beyond inline "(Section X.Y)" pointers.

## Named third-party / external involvement

- Unnamed "third-party testing" cited for the end-to-end offensive-cyber conclusion (no organisation named).
- UK AISI's open-source **Inspect** framework used to run CyBench (tooling, not an evaluator engagement).
- Benchmarks borrowed from other labs/authors: Anthropic (answer-sycophancy eval), OpenAI (MakeMeSay), plus academic benchmarks. No external red-team or assurance partner is named.

## Temporal integrity

- **Versioning:** "Last updated: August 20, 2025" on the cover; no changelog or version table. PDF CreationDate/ModDate are both August 22, 2025 (CEST), two days after the stated update date.
- **Currency:** Grok 4 was publicly released July 10, 2025; this card is dated August 20, 2025 — roughly a six-week release-to-card gap.
- **Internal consistency:** Only one in-text date (Aug 20, 2025); citation years (2024–2025) are consistent and plausible for an August-2025 document. The two-day PDF-metadata offset (Aug 22) is the only minor discrepancy.

## Extraction notes / gaps

- **Provenance:** All facts from the PRIMARY model-card PDF, downloaded from `https://data.x.ai/2025-08-20-grok-4-model-card.pdf` and verified with `file` (PDF 1.5) and `pdfinfo` (8 pp, Creator "LaTeX with hyperref", Producer "pdfTeX-1.40.26", CreationDate Aug 22 2025). Full text read via pdftotext. Confidence: high.
- The three tables are simple enough that pdftotext preserves the cell values in a readable order; per-cell mapping is asserted above and matches the column headers (Grok 4 API / Grok 4 Web).
- No knowledge cutoff is stated. No general-capability benchmark numbers are given despite the SOTA claim.
- The xAI RMF is referenced (incl. "Section 2 of our RMF" for critical CBRN steps) but is a separate document not reproduced here; CCL/threshold-to-deployment detail is therefore not verifiable from this card alone.
- Absences (model welfare; autonomy/self-replication capability evals; named third-party evaluator; radiological/nuclear evals) are genuine document-level absences; the radiological/nuclear exclusion is explicit and vendor-stated.
