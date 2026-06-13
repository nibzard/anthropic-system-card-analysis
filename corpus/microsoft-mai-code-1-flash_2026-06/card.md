# MAI-Code-1-Flash — Model Card (initial pass)

- **Vendor:** Microsoft AI (MAI)
- **Model:** MAI-Code-1-Flash (137B total / 5B active, sparse MoE; 256K context; text-to-text coding)
- **Published:** 2026-06-02 (release date; EU release same day)
- **Training:** March–May 2026; training cut-off December 2025; built on MAI-Thinking-1's mid-training checkpoint
- **Framework:** None named (Microsoft Responsible AI)
- **Length:** 6 pp. · 0 figures
- **Source:** https://microsoft.ai/pdf/MAI-Code-1-Flash-Model-Card.PDF (primary PDF)

## Summary

A short but genuine model card for Microsoft's fast/low-cost agentic-coding model, trained directly with the GitHub Copilot production harness and shipping inside GitHub Copilot in VS Code. The document's centre of gravity is capability benchmarking, not safety: it carries dense head-to-head tables against Claude Haiku 4.5 with average token-usage columns and a same-harness methodology note. Safety is handled in a compact "Responsible AI considerations" section — pipeline-wide content filtering and alignment plus deployment-time classifiers — with cyber/secure-coding benchmarks as the only named safety evaluations.

## Eval coverage

- **CBRN:** absent (coding model, out of scope).
- **Cyber:** partial — safety evaluated with **CyberBench, CyberSecEval, SecRepo** for vulnerability-avoidance and secure-coding alignment; described qualitatively, no numbers.
- **Autonomy / AI-R&D:** absent, notable given the explicit agentic-coding focus and training across 150,000+ RL environments.
- **Deception / persuasion / welfare:** absent.

## Capability reporting (the card's strength)

Raw pass-rate tables vs Claude Haiku 4.5: SWE-Bench Verified (71.6 vs 66.6), SWE-Bench Pro (51.2 vs 35.2), SWE-Bench Multilingual, Terminal Bench 2 (54.8 vs 41.6); reasoning (AIME 2026 92.5, GPQA Diamond 84.6, HLE 18, FrontierMath 6.3); instruction-following and tool-use (IF Bench 75.0, tau²-Bench telecom 71.7). Each with average token-usage columns; methodology states all models run in the same VS Code production harness.

## Third-party evaluators

None named. (The cyber benchmarks are not attesting evaluators; no AISI/METR/Apollo/red-team partner is cited.)

## Packaging

Self-contained 6-page model card within Microsoft's seven-model MAI release family; training-data detail deferred to a separate Data Card PDF.

## Extraction notes / gaps

- All facts from the primary 6-page PDF, read in full via `pdftotext`. **`card.md` and `metadata.json` were authored after the fetching agent was stopped mid-write**; the PDF, `card.txt`, and `chapters/` it had already produced were intact and used as-is.
- Source URL re-verified post-hoc by exact content-length match (208,117 bytes).
- Genuine absences (not extraction failures): no numeric safety/cyber results, no frontier-domain (CBRN/autonomy) evals, no named external evaluator, no model welfare, no safety framework with thresholds.
