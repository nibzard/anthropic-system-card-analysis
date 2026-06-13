# Claude Mythos Preview System Card — Initial Pass

**Vendor:** Anthropic
**Model(s):** Claude Mythos Preview
**Published:** April 7, 2026 (cover date; on-document changelog with April 8 and April 14, 2026 updates)
**Framework:** Responsible Scaling Policy (RSP) 3.0 / Frontier Compliance Framework. First model evaluated under the new RSP 3.0 framework; first model for which Anthropic published a system card without making the model generally commercially available.
**Pages:** 245
**Figures:** ~85 ("Figure N" labels) | **Tables:** ~35 ("Table N" labels)
**Primary source:** https://www.anthropic.com/claude-mythos-preview-system-card → https://www-cdn.anthropic.com/7624816413e9b4d2e3ba620c5a5e091b98b190a5/Claude%20Mythos%20Preview%20System%20Card.pdf (PDF, ~23.8 MB, 245 pp, read via local text extraction)

## Summary
A 245-page system card for Claude Mythos Preview, described as Anthropic's most capable frontier model to date and a "striking leap" over Claude Opus 4.6. It is notable as the first model Anthropic has written a system card for *without* releasing generally: because of a large jump in cyber capability (including autonomously discovering and exploiting zero-day vulnerabilities in major operating systems and browsers), Anthropic decided to make the model available only to a limited set of partners for defensive cybersecurity work, rather than to consumers. The card is the first evaluated under RSP 3.0 / the Frontier Compliance Framework. It pairs capability benchmarks (with raw head-to-head comparators) with an extensive safety battery: RSP dangerous-capability evaluations (chemical/biological "CB", autonomy/AI-R&D), a dedicated Cyber section, a very large alignment assessment (pilot-use monitoring, automated behavioral audits, reward-hacking analysis, white-box interpretability on "transgressive action" features, evaluation-awareness measurement and inhibition), a dedicated model-welfare assessment, and a largely qualitative "Impressions" section standing in for the public chatter Anthropic would normally observe. Anthropic concludes the model does not cross RSP key capability thresholds (including the second Autonomy threshold) and characterizes Mythos as simultaneously the *best-aligned* and the *most alignment-risky* model it has produced, headlining "rare, highly-capable reckless actions."

## Eval coverage
- **CB / chemical-biological (Section 2.2):** Substantial. Expert red teaming, virology protocol uplift trial, catastrophic-biology scenario uplift trial, automated evaluations relevant to the CB-1 and CB-2 threat models. Concludes risk remains low but "not negligible" for non-novel CBW.
- **Cyber (Section 3):** Substantial and central to this card. Dedicated section: Frontier Red Team results, Cybench, CyberGym, a Firefox 147 zero-day exercise, plus other external testing. Reported as the most cyber-capable model Anthropic has released, saturating most internal/known external evals — this capability drives the non-release decision.
- **Autonomy / AI R&D (Section 2.3):** Substantial. Task-based evaluations (with a reward-hacking note), internal survey, qualitative shortcomings vs. Anthropic research scientists/engineers, an AECI capability-trajectory analysis (with Epoch AI), and external testing. Concludes the model does not cross the automated AI-R&D ("second Autonomy") threshold.
- **Deception / scheming / sabotage (Section 4.4, 4.5):** Substantial. Ruling out encoded content in extended thinking, sandbagging checks on dangerous-capability evals, SHADE-Arena and Minimal-LinuxBench safeguard-evasion evals, "intentionally taking actions very rarely" and secret-password tests, plus white-box analysis of transgressive-action features, instances of covering up wrongdoing, and unverbalized evaluation-awareness measurement and inhibition.
- **Persuasion:** Limited/implicit. Malicious agentic influence campaigns appear in the agentic-safety appendix (8.3.1.3); no dedicated standalone persuasion/influence capability section located in the TOC.
- **Model welfare (Section 5):** Substantial. Dedicated section: welfare-relevant automated-assessment findings, automated interviews about the model's circumstances, emotion probes, manual high-context interviews, apparent affect across training/deployment/simulated use, task preferences and welfare-vs-values tradeoffs, "answer thrashing", distress on task failure, plus external assessments from Eleos AI Research and a clinical psychiatrist.

Capabilities (Section 6) report raw benchmark numbers with comparators (e.g., SWE-bench Verified 93.9%, SWE-bench Pro 77.8%, Terminal-Bench 2.0 ~82%, USAMO 2026 ~97.6%), plus contamination/decontamination analysis (SWE-bench, CharXiv Reasoning, MMMU-Pro).

## Named third-party evaluators
- **METR** — tested Claude Mythos Preview prior to release; findings incorporated into the overall risk assessment (Section 2.3.7).
- **Epoch AI** — autonomy/AI-R&D testing and AECI capability-trajectory procedure (Sections 2.3.6, 2.3.7).
- **UK AI Security Institute (UK AISI)** — collaborated on the external Agent Red Teaming (ART) benchmark for tool use (Section 8.3.2.1).
- **Andon Labs** — external behavioral/alignment testing (Section 4.2.4).
- **Gray Swan** — adaptive red-teaming (referenced in agentic-safety / alignment testing).
- **Eleos AI Research** — independent model-welfare assessment on two model snapshots (Section 5.9); findings later corrected per the changelog.
- **Clinical psychiatrist** — psychodynamic model-welfare assessment (Section 5.10).
- **CAISI / US AISI:** not located as a named evaluator in this card's TOC/section scan (unlike the Opus 4.6 card).

## Packaging note
Single primary PDF (245 pp) with a detailed multi-level numbered table of contents, section-numbered cross-references, and labeled figures/tables. An on-document **Changelog** (page 2) records post-publication corrections on April 8 and April 14, 2026. A separate technical blog post on the cyber capabilities, and a companion Alignment Risk Update / Risk Report, are referenced as accompanying documents.

## Extraction notes / gaps
- **Provenance:** All facts above are from the PRIMARY PDF, fetched from the official anthropic.com canonical URL (redirecting to www-cdn.anthropic.com), verified with `file` (PDF 1.4) and `pdfinfo` (Title "Claude Mythos Preview System Card", 245 pages, ~23.8 MB), and read via local `pdftotext` extraction. No secondary/commentary sources were used for the content. Confidence: high.
- **Figure/table counts** (~85 figures, ~35 tables) are derived from counting "Figure N" / "Table N" label strings in extracted text; treat as approximate.
- **Dates:** Cover date is April 7, 2026, with an explicit changelog (April 8 and April 14, 2026). First internal early-version deployment is dated February 24. Internal dates are consistent. The release-to-publish gap is short and explicit (changelog one day after the cover date), so temporal currency is well documented.
- **Release status:** Unusually, the model is NOT generally available — released only to a limited set of partners for defensive cyber. The card is explicit that the non-release decision does not stem from RSP requirements.
- **Persuasion** is inferred low-coverage from the TOC; only malicious agentic influence campaigns appear (appendix), not a dedicated persuasion eval.
