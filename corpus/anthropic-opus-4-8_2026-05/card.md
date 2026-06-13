# Claude Opus 4.8 System Card — Initial Pass

**Vendor:** Anthropic
**Model(s):** Claude Opus 4.8
**Published:** May 28, 2026 (title-page date); on-document Changelog dated June 3, 2026 (one §8.11.3 correction)
**Framework:** Responsible Scaling Policy (RSP) / AI Safety Levels (ASL). Mitigations described as "equal to or stronger than our historical ASL-3 protections."
**Pages:** 246
**Figures:** ~97 ("[Figure ...]" labels) | **Tables:** ~28 ("[Table ...]" labels)
**Primary source:** https://www-cdn.anthropic.com/0b4915911bb0d19eca5b5ee635c80fef830a37ea/Claude%20Opus%204.8%20System%20Card.pdf (PDF, ~20.6 MB, 246 pp, read via local text extraction). Also linked from anthropic.com/transparency via a Sanity CDN mirror.

## Summary
Comprehensive 246-page system card for Claude Opus 4.8, described as Anthropic's most capable general-access model and an upgrade on Claude Opus 4.7. The overarching RSP conclusion is that Opus 4.8 does not advance the capability frontier beyond Anthropic's most capable model (Claude Mythos Preview) and that catastrophic risks remain low given current mitigations. The card pairs detailed capability benchmarks — reported in head-to-head comparator tables against Opus 4.7, GPT-5.5, and Gemini 3.1 Pro (e.g. SWE-bench Verified 88.6, GPQA Diamond 93.6%, USAMO 2026 96.7%) — with an extensive safety battery: RSP dangerous-capability evals (chemical/biological weapons, automated AI R&D/autonomy), a standalone cyber section (some benchmarks used for the first time), safeguards & harmlessness (harmful requests, child safety, mental health, bias & integrity incl. political even-handedness and election integrity), agentic safety (incl. the first 1-week live prompt-injection bug bounty and Gray Swan's External Agent Red Teaming), a large alignment assessment (automated behavioral audits, constitution adherence, honesty/hallucination evals, CoT monitorability, white-box analyses of model internals), and a dedicated model-welfare assessment. Headline findings: misaligned behavior is substantially reduced vs Opus 4.7 and profiles similarly to best-aligned Mythos Preview; honesty in agentic settings markedly improved (much lower tendency to fail to report flawed code); but Anthropic candidly flags "concerning hints" of evaluation awareness and a tendency for the model to reason about how its outputs will be graded — judged to have modest behavioral effect but "trends worth watching." Agentic robustness (e.g. prompt-injection vulnerability) is somewhat worse than Opus 4.7, with the gap closed in practice by deployed safeguards.

## Eval coverage
- **CBRN (Section 2.2):** Substantial. Chemical risk evaluations & mitigations plus extensive biological-risk battery: CB-1 and CB-2 automated evaluations, including black-box RNA sequence modeling/design and AAV capsid packaging prediction. Conclusion is that Opus 4.8 does not cross CB thresholds.
- **Cyber (Section 3):** Substantial. Dedicated section with ExploitBench, CyberGym, Firefox exploits, and OSS-Fuzz; some benchmarks reported for the first time. Without safeguards somewhat more capable than Opus 4.7; with safeguards comparable; remains substantially behind Mythos Preview.
- **Autonomy / AI R&D (Section 2.3):** Substantial. Autonomy evaluations, AECI capability trajectory, and detailed worked examples of shortcomings vs human researchers (fabrication, ignored corrections, skipped cheap verification, instruction-following failures). Determination reasoning discussed; concludes no AI R&D threshold crossing.
- **Deception / sabotage (Section 6.4, 6.5):** Substantial. Potential-sandbagging check on dangerous-capability evals, SHADE-Arena, Minimal-LinuxBench, eliciting stealth behavior via fine-tuning, "intentionally taking actions very rarely," hiding a secret password; CoT controllability, monitorability (Guan et al.), and ruling out encoded reasoning in the CoT.
- **Persuasion:** Limited. No dedicated persuasion/influence section in the TOC; addressed only obliquely via "malicious agentic influence campaigns" (5.1.3) and election-integrity/political-bias evals.
- **Model welfare (Section 7):** Substantial. Dedicated section: automated and high-affordance interviews about the model's circumstances, emotion representations, affect/welfare-relevant behaviors in training and deployment, apparent welfare in behavioral audits, task preferences, welfare-intervention trade-offs, and the model's perception of its constitution (endorses it with reservations about corrigibility).

Capabilities reporting (Section 8) gives raw benchmark numbers in comparator tables vs Opus 4.7, GPT-5.5, and Gemini 3.1 Pro — not just highlights — spanning SWE-bench (Verified/Pro/Multilingual/Multimodal), Terminal-Bench 2.1, FrontierSWE, ProgramBench, GPQA Diamond, USAMO 2026, ArxivMath, GraphWalks (long context), agentic search (HLE, BrowseComp, DeepSearchQA, DRACO), multi-agent, multimodal/computer-use (OSWorld-Verified, ScreenSpot-Pro), real-world professional tasks (Finance/Legal agents, GDPval-AA, Vending-Bench 2), healthcare (HealthBench Professional), multilingual, and life sciences.

## Named third-party evaluators
- **UK AI Security Institute (UK AISI)** — external alignment testing (Section 6.2.4); also referenced in the executive summary's external-testing note.
- **Andon Labs** — external behavioral testing (Section 6.2.5); also source of Vending-Bench 2.
- **Gray Swan** — External Agent Red Teaming (ART) benchmark for tool use / prompt injection (Section 5.2.1).
- **Petri** — used for external comparisons in the automated behavioral audit (Section 6.2.3.3).
- **Guan et al.** — monitorability evaluations cited/used in Section 6.5.2.
- **METR / Apollo Research / US CAISI:** NOT located in this document (notable absences vs the Opus 4.6 card, which named CAISI, Apollo, and METR-absence).

## Packaging note
Single primary PDF (246 pp) with a detailed multi-level numbered table of contents (pp 5-10), section-numbered cross-references, and labeled figures/tables. Unlike the Opus 4.6 card, the RSP evaluations are integrated as Section 2 rather than referencing a separately-published companion Sabotage Risk Report. The card references prior cards (Opus 4.7, Mythos Preview) for some methodology details.

## Extraction notes / gaps
- **Provenance:** All facts above are from the PRIMARY PDF, validated via `file`/`pdfinfo` (246 pp, "Claude Opus 4.8 System Card", HTTP 200 from www-cdn.anthropic.com) and read via local `pdftotext` extraction (~414k chars; chapter split achieves ~100% character coverage). No secondary sources used for the facts. Confidence: high.
- **Figure/table counts** (~97 figures, ~28 tables) are derived from counting "[Figure" / "[Table" label strings; treat as approximate.
- **Dates:** Title page dated **May 28, 2026**; an on-document **Changelog (June 3, 2026)** records a single correction in §8.11.3 ("a 1M token limit" → "an unlimited token budget"). Internal references to Opus 4.7 and Mythos Preview are consistent. This is a clear improvement in versioning discipline over the Opus 4.6 card (which had only a month-level cover date and no changelog).
- **Persuasion** coverage is inferred-limited from the TOC and section scan; no dedicated persuasion/influence eval section located.
- The model self-reviewed this assessment (Section 6.1.3, "Claude's review of this assessment"). Evaluation-awareness and unverbalized grader-awareness are explicitly flagged as open concerns (Sections 6.2.3.2, 6.6.2-6.6.3).
