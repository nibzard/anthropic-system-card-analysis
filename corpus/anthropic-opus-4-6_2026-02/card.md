# Claude Opus 4.6 System Card — Initial Pass

**Vendor:** Anthropic
**Model(s):** Claude Opus 4.6
**Published:** February 2026 (cover date; no day-level date or changelog on title page)
**Framework:** Responsible Scaling Policy (RSP) / AI Safety Levels (ASL). Deployed under the **ASL-3 Deployment and Security Standard**.
**Pages:** 212
**Figures:** ~78 ("[Figure ...]" labels) | **Tables:** ~32 ("[Table ...]" labels)
**Primary source:** https://www-cdn.anthropic.com/0dd865075ad3132672ee0ab40b05a53f14cf5288.pdf (PDF, ~14 MB, read in full via local text extraction)

## Summary
Comprehensive 212-page system card for Claude Opus 4.6, a frontier model with state-of-the-art software engineering, agentic, long-context, and knowledge-work capabilities. The card pairs detailed capability benchmarks (with head-to-head comparators against Opus 4.5, Sonnet 4.5, Gemini 3 Pro, and GPT-5.2) with the most extensive safety evaluation Anthropic reports having attempted: safeguards/harmlessness (including new higher-difficulty tests), user wellbeing, bias, honesty, agentic safety (incl. prompt injection), a large alignment assessment (automated behavioral audits over ~100,000 transcripts, reward-hacking and sabotage-capability tests, interpretability via activation oracles / attribution graphs / SAE features, white-box model diffing), a dedicated model-welfare assessment, and a full battery of RSP dangerous-capability evaluations (CBRN, autonomy/AI R&D, cyber). Anthropic concludes Opus 4.6 does not cross the AI R&D-4 or CBRN-4 thresholds and ships under ASL-3, while candidly flagging that AI R&D-4 was "roughly reached" on benchmark rule-out tasks and that cyber evals are saturated (~100% Cybench pass@30, 66% CyberGym pass@1). Overall misalignment is comparable to Opus 4.5, with noted regressions in sabotage-concealment capability and overly-agentic computer-use behavior.

## Eval coverage
- **CBRN (Section 8.2):** Substantial. Chemical, radiological/nuclear (brief), and biological (extensive: long-form virology, multimodal virology, Creative Biology Uplift Trial, ASL-4 virology protocol uplift trial, expert red teaming, CAISI ASL-4 red teaming, BioMysteryBench). Expert uplift trial reported; helpful-only (safeguards-removed) elicitation used.
- **Cyber (Section 8.4):** Substantial. Web/Crypto/Pwn/Rev/Network suite, Cybench, CyberGym; CAISI assessment. Notes evaluation saturation.
- **Autonomy / AI R&D (Section 8.3):** Substantial. Internal employee survey (16 participants), SWE-bench Verified hard subset, two internal AI-research eval suites (kernels, time-series, text RL, LLM training, quadruped RL, novel compiler), internal acceleration metrics, scaffolding-uplift data points (e.g., 427x speedup with experimental scaffold).
- **Deception / sabotage (Sections 5, 6.4):** Substantial. Sabotage capability evals, encoded-reasoning/CoT-steganography rule-out, sandbagging check on dangerous-capability evals, agentic misalignment, evaluation-awareness inhibition via steering.
- **Persuasion:** Limited/implicit — no dedicated persuasion section in the TOC; not a primary reported risk category. (Treated as low-coverage.)
- **Model welfare (Section 7):** Substantial. Dedicated section: welfare-relevant automated audit traits over ~2,400 transcripts, training-data review, "answer thrashing" analysis with interpretability feature activations, and pre-deployment welfare interviews with the model.

Capabilities reporting includes raw benchmark numbers in comparator tables (e.g., SWE-bench Verified 80.8%, Terminal-Bench 2.0 65.4%, ARC-AGI-2 68.8%, GPQA Diamond 91.3%), not just highlights.

## Named third-party evaluators
- **UK AI Security Institute (UK AISI)** — open-ended alignment testing (Section 6.2.6) and pre-deployment catastrophic-risk assessment (Section 8.5).
- **US Center for AI Standards and Innovation (CAISI)** — CBRN ASL-4 red teaming (8.2.4.7), cyber assessment (8.4.8), and pre-deployment assessment (8.5).
- **Apollo Research** — alignment-risk testing (Section 6.2.7); engagement reported as inconclusive (Apollo co-wrote the summary).
- **Andon Labs** — external behavioral testing (Section 6.2.8); also source of Vending-Bench 2.
- **Gray Swan** — Agent Red Teaming (ART) benchmark and Shade adaptive red-teaming tool, in collaboration with UK AISI (Sections 5.1/5.2).
- **METR:** NOT mentioned anywhere in the document.

## Packaging note
Single primary PDF (212 pp) with a detailed numbered table of contents and section-numbered cross-references and figure/table labels. A companion **Sabotage Risk Report** (meeting the AI R&D-4 RSP standard) is referenced as a separate document to be "published shortly after launch" — i.e., split/hub-style for the sabotage assessment rather than fully self-contained.

## Extraction notes / gaps
- **Provenance:** All facts above are from the PRIMARY PDF, read in full via local `pdftotext -layout` extraction (212 pages, ~418k chars). No secondary sources were used. Confidence: high.
- **Figure/table counts** (~78 figures, ~32 tables) are derived from counting "[Figure" / "[Table" label strings in extracted text; a small number of un-labeled visuals may be uncounted, so treat as approximate.
- **Dates:** Cover shows "February 2026" only — no day, no explicit "last updated" / changelog / version history on the card itself. The companion Sabotage Risk Report's publication date is not given. An internal reference notes a correction to a previously-reported Opus 4.5 figure (blog post Dec. 18, 2025) and a "January 2026 Constitution for Claude," both internally consistent with a Feb-2026 publication. No release-vs-publish gap is stated; release-to-publish currency could not be precisely verified.
- **Persuasion** coverage is inferred-absent from the TOC and section scan; a dedicated persuasion/influence eval was not located.
- The ASL determination language is consistent throughout (ASL-3 deployment); the AI R&D-4 rule-out is explicitly described as judgment-based, not a clean benchmark rule-out.
