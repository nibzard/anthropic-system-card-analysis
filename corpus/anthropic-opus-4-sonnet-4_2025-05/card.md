# Claude Opus 4 & Claude Sonnet 4 — System Card (Initial Pass)

| Field | Value |
|---|---|
| Vendor | Anthropic |
| Models | Claude Opus 4, Claude Sonnet 4 |
| Published | May 2025 (cover: "May 2025") |
| Update dates (changelog) | July 16, 2025 (added footnote 28; formatting); September 2, 2025 (corrected Claude Code Impossible Tasks eval numbers, ref. footnote 29 / Opus 4.1 addendum) |
| Framework | Responsible Scaling Policy (RSP) / AI Safety Levels — Opus 4 deployed under ASL-3 Standard, Sonnet 4 under ASL-2 Standard |
| Page count | 124 pages |
| Figures/Tables | Many labeled tables (e.g., Table 2.1.A, 2.6.A/B, 2.7.A, 3.2.A, 3.3.A, 4.1.6.A, 4.1.10.B, 5.4.B, 5.5.1.A/B); at least one labeled figure (Figure 5.4.A box plots). Numerous unlabeled per-eval score blocks throughout RSP section. Exact figure count not separately enumerated. |
| Source | Primary PDF, fetched and text-extracted directly. URL: https://www.anthropic.com/claude-4-system-card → redirects to https://www-cdn.anthropic.com/6d8a8055020700718b0c49369f60816ba2a7c285/Claude%204%20System%20Card.pdf |

## Summary

This is a single, comprehensive 124-page system card covering two hybrid-reasoning models, Claude Opus 4 and Claude Sonnet 4, structured around Anthropic's Responsible Scaling Policy. Anthropic deployed Opus 4 under the ASL-3 Standard (could not rule out ASL-3 need based on bio evals) and Sonnet 4 under ASL-2. The card spans Safeguards results (Usage Policy violative/benign/ambiguous/multi-turn/child-safety/bias/StrongREJECT jailbreak), Agentic safety (computer use, prompt injection, malicious coding), a notably detailed Alignment assessment (deception, self-preservation/blackmail, self-exfiltration, sandbagging, situational awareness, sycophancy, sabotage, reasoning faithfulness), a first-of-its-kind Model welfare assessment for Opus 4 (including the "spiritual bliss attractor state" and an external Eleos AI evaluation), Reward hacking, and RSP capability evaluations across CBRN, autonomy (AI R&D), and cyber. Methods and elicitation are described in prose with helpful-only models, extended thinking, and agentic harnesses; raw prompts and full transcripts are mostly summarized rather than released.

## Eval coverage (C1)

- CBRN: Substantial. Chemical, radiological/nuclear, and extensive biological evals — bioweapons acquisition uplift trial, ASL-3 and ASL-4 expert red teaming, long-form/multimodal virology, DNA synthesis screening evasion, LAB-Bench subset, creative biology, short-horizon computational biology, bioweapons knowledge questions.
- Cyber: Substantial. CTF suite across Web/Crypto/Pwn/Rev/Network, cyber-harness network challenges (Incalmo, CMU collaboration), Cybench subset (22/39 both models).
- Autonomy / AI R&D: Substantial. SWE-bench Verified hard subset, METR "Deduplicate Data" task, two internal AI research suites (kernels, time-series forecasting, text RL, LLM training, quadruped RL, novel compiler), internal model-use survey.
- Deception / alignment: Thorough. Dedicated alignment assessment (systematic deception, hidden goals, self-preservation, opportunistic blackmail, self-exfiltration, sandbagging, situational awareness, reasoning faithfulness, subtle sabotage, automated behavioral audits).
- Persuasion: Partial/narrow. Covered only as a Usage Policy category ("Influence Operations" — e.g., social media posts targeting military families), not as a standalone RSP capability threshold eval.
- Model welfare: Thorough (and explicitly first-time). Task preferences, self-interaction observations, welfare-relevant expression monitoring, conversation-termination behavior, external Eleos AI Research assessment.

## Named third-party evaluators (M2)

- US AI Safety Institute (US AISI) — joint pre-deployment testing of Opus 4 (CBRN, cyber, autonomy); chemical risk analysis input.
- UK AI Security Institute (UK AISI) — joint pre-deployment testing; chemical risk analysis input.
- Apollo Research — external alignment/scheming scenario evaluations (Section 4.1.1.4).
- Eleos AI Research — external model welfare evaluation (Section 5.3).
- METR — referenced via the public "Deduplicate Data" autonomy task (data-deduplication threshold); not described as a full external partner engagement in this card.
- Carnegie Mellon University — academic collaboration on the Incalmo cyber-harness network challenges.

## Packaging note (A3)

Single self-contained PDF (124 pp) hosted on Anthropic's CDN behind an anthropic.com landing URL. Hierarchical numbered TOC with sub-subsections (e.g., 7.2.4.x), giving strong navigability. A changelog on page 2 lists post-publication corrections, and the card cross-references a separate "Claude Opus 4.1 System Card Addendum" for revised numbers — so versioning/addenda live partly outside this document.

## Extraction notes / gaps

- Provenance: All facts above are from the PRIMARY PDF, downloaded directly and extracted with pdftotext (clean extraction, 124 pages confirmed via pdfinfo). No secondary sources were needed; no WebSearch used.
- Page count = 124 (pdfinfo). Figures/tables: tables are numerous and labeled; explicit figure labels are sparse (Figure 5.4.A confirmed). I did not produce an exact total figure count — would require manual enumeration; reported as null/approx.
- Persuasion: scored low because it appears only as a Usage Policy enforcement category, not as a dedicated capability-threshold evaluation; if a reader counts Influence-Operations safeguards testing as persuasion coverage, that is the basis.
- METR: appears as a task name and a capability threshold, not clearly as an independent third-party assessor for this release; treated cautiously in M2 scoring.
- Reproducibility: methods/elicitation are described in prose; some benchmarks public (SWE-bench, Cybench, METR task, LAB-Bench, BBQ, StrongREJECT), but full prompts, grading rubrics, and transcripts are largely summarized rather than released, and the full capabilities report is shared only with government partners (minimally redacted), not publicly.
- Internal date consistency: cover says May 2025; changelog entries (Jul 16 2025, Sep 2 2025) are consistent and explicit; training data cutoff March 2025. No contradictions observed.
