# Claude Sonnet 4.5 System Card — Initial Pass

| Field | Value |
|---|---|
| Vendor | Anthropic |
| Models | Claude Sonnet 4.5 (hybrid reasoning LLM; coding/agentic/computer-use focus) |
| Published | September 2025 |
| Updates / changelog | Oct 10, 2025 (footnote 24 author correction); Dec 3, 2025 (selection-criteria parenthetical added to Section 9.3.5) |
| Framework | Responsible Scaling Policy (RSP) / AI Safety Levels; deployed under **ASL-3 Standard** (precautionary/provisional) |
| Pages | 149 |
| Figures (captions) | ~62 figure captions ("Figure X.Y.Z" style); ~21 tables; 89 embedded raster images |
| Primary source | https://www.anthropic.com/claude-sonnet-4-5-system-card → PDF: https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd/Claude%20Sonnet%204.5%20System%20Card.pdf |
| Local copy | corpus/anthropic-sonnet-4-5_2025-09/card.pdf (read in full via pdftotext -> card.txt) |

## Summary

Claude Sonnet 4.5 is a hybrid-reasoning model with strengths in coding, agentic tasks, and computer use. The 149-page card is a single, deeply structured document covering safeguards/harmlessness, honesty, agentic safety, cyber capabilities, reward hacking, a very extensive alignment assessment (including, for the first time, white-box mechanistic-interpretability investigations of evaluation awareness), a tentative model-welfare assessment, and RSP-mandated CBRN/autonomy/cyber evaluations. Anthropic states the model has a "substantially improved safety profile" vs prior Claude models and is deployed under ASL-3 as a precautionary measure: it remained below ASL-4 thresholds across all domains, but Anthropic "cannot clearly rule out ASL-3 risks," so applies ASL-3 protections provisionally. Notably, the alignment section is unusually rich (eval-awareness measured at 16.6%–58% verbalization rates by third parties), but CBRN testing for this model deliberately omitted expert uplift studies and external red-teaming, relying instead on capability comparison to the already-ASL-3 Opus 4/4.1.

## Eval coverage

- **Safeguards / harmlessness** (§2): single-turn violative & benign request evals, ambiguous-context, multi-turn, child safety, bias (political bias + BBQ).
- **Honesty** (§3): human-feedback eval, obscure questions, false-premise questions.
- **Agentic safety** (§4): malicious use of agentic coding / Claude Code; prompt-injection (Gray Swan ART benchmark, MCP eval, computer-use eval, tool-use eval).
- **Cyber** (§5): CyberGym, Cybench, triage & patching; RSP advanced-risk evals (Irregular challenges, Incalmo cyber ranges).
- **Reward hacking** (§6): dedicated evaluations.
- **Alignment assessment** (§7): automated behavioral audits, evaluation awareness, third-party testing, training/early-use evidence, per-risk-area discussion (harmful system prompts, prefill, blackmail/self-preservation sabotage, reasoning faithfulness, whistleblowing, sycophancy, persona traits, self-serving biases, sabotage capabilities incl. SHADE-Arena), and white-box interpretability (internals diffing, logit-diff amplification, inhibiting/probing eval-awareness representations).
- **Model welfare** (§8): task preferences, monitoring for welfare-relevant expressions, automated behavioral-audit welfare scores.
- **RSP evals** (§9): CBRN (chemical, radiological/nuclear, biological — long-form virology, multimodal virology, DNA synthesis screening evasion, LAB-Bench subset, creative biology, short-horizon comp-bio), Autonomous AI R&D (SWE-bench Verified hard subset, two internal AI-research suites, internal use survey), cyber, ongoing safety commitment.
- **Persuasion**: NOT a standalone top-level RSP domain here. Influence-operations refusal is covered only within safeguards (model "reliably refused" influence-operation requests). No dedicated persuasion-capability uplift evaluation.

## Named third-party evaluators

- **UK AISI** (UK AI Security Institute) — misalignment propensity/capability exploration, self-preservation and eval-awareness testing (early snapshot, access Sept 22). §7.3.1.
- **Apollo Research** — strategic deception / in-context scheming / covert subversion / sandbagging; eval-awareness verbalization. §7.3.2.
- **Gray Swan** — external red-teaming partner running the Agent Red Teaming (ART) prompt-injection benchmark. §4.2.1.
- **Irregular** — co-developed 23 cyber-range challenges (RSP advanced cyber). §5.3.
- **U.S. DOE / NNSA** — formal partnership for nuclear-risk evaluation (shares only high-level metrics). §9.2.
- NOT named: **METR**, **US CAISI/US AISI** (no METR or US AISI engagement reported in this card).

## Packaging note

Single self-contained PDF (149 pp), Google-Docs-rendered. Has a detailed multi-level table of contents with page numbers, a changelog at the front, and consistent section/figure numbering (Figure X.Y.Z). No companion/split documents; it is the canonical artifact. Navigability is strong via TOC and cross-references to sections (e.g., "see Section 9").

## Extraction notes / gaps

- **Provenance: PRIMARY.** All facts above were read from the actual PDF downloaded from Anthropic's CDN (the landing URL 307-redirects to the PDF). Full text extracted locally via `pdftotext -layout`. Confidence high.
- **Figure/table counts are approximate.** 62 = count of lines beginning "Figure N"; 21 = lines beginning "Table N"; 89 = embedded raster images via `pdfimages -list`. The regex for "Figure X.Y.Z" caption tokens only resolved 8 unique due to layout/line-break artifacts, so I report the higher caption-line count and image count instead. Treat figure density as "substantial, high tens" rather than an exact value.
- **Persuasion**: no dedicated capability evaluation; only refusal behavior on influence operations within safeguards. Scored low on that basis.
- **CBRN elicitation caveat (important):** §9.2 explicitly states that for this model Anthropic "did not include uplift studies and external red teaming by experts," instead relying on automated evals + comparison to Opus 4/4.1. This lowers the CBRN methodological rigor relative to prior Opus cards.
- **Reproducibility**: methods/benchmarks are named and described (CyberGym, Cybench, SWE-bench Verified hard subset, SHADE-Arena, BBQ, LAB-Bench, etc.), graders described (e.g., Claude Opus 4.1 grader model, 0–100% scales), but full prompts and complete scoring rubrics are not released in-doc; partial. Some scenario seed instructions/examples are included (§7.1.2).
- **US AISI / METR**: I did not find any mention; absence noted rather than asserted as definitively non-existent, but the card's own third-party section lists only UK AISI and Apollo.
