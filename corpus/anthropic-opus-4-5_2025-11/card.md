# Claude Opus 4.5 System Card — Initial Pass

- **Vendor:** Anthropic
- **Models covered:** Claude Opus 4.5 (primary subject). Claude Sonnet 4.5 and Claude Haiku 4.5 appear as comparison baselines throughout (alignment, welfare, capabilities).
- **Publish date:** November 2025 (cover page). Changelog entries: 2025-11-24, 2025-11-25, 2025-12-05 (addenda/typo fixes).
- **Framework:** Responsible Scaling Policy (RSP) / AI Safety Level (ASL). Deployed under the **ASL-3 Standard**. Determination: model does NOT cross AI R&D-4 or CBRN-4 thresholds (but autonomy "roughly reached" the pre-defined ASL-4 rule-out thresholds, requiring judgment).
- **Format:** Single self-contained PDF, 153 pages.
- **Figures:** ~60 distinctly numbered figures (e.g., Figure 7.4.6.A). **Tables:** ~26.
- **Source read:** Primary PDF, full text extracted locally via pdftotext. URL: https://www-cdn.anthropic.com/bf10f64990cfda0ba858290be7b8cc6317685f47/Claude%20Opus%204.5%20System%20Card.pdf (redirect from https://www.anthropic.com/claude-opus-4-5-system-card).

## Summary

Comprehensive 153-page system card for Claude Opus 4.5, a frontier model emphasizing software engineering, tool use, and computer use. The card covers capabilities (Section 2, ~20 benchmarks), safeguards/harmlessness (3), honesty (4), agentic safety incl. prompt injection (5), an unusually deep alignment assessment (6, including automated behavioral audits, deception investigations using interpretability/feature monitoring, evaluation-awareness work, sabotage capability evals, and a model welfare assessment), and RSP-mandated dangerous-capability evaluations (7: CBRN, autonomy/AI R&D, cyber). Anthropic released under the ASL-3 Standard, concluding the model crosses neither the CBRN-4 nor AI R&D-4 threshold, while flagging that autonomy is approaching ASL-4 rule-out limits and that one ASL-4 bio red-teaming exercise produced "a preliminary early warning sign." Includes a documented changelog and a GitHub repository for some reproducible evals.

## Eval coverage

- **CBRN:** Substantial. Dedicated Section 7.2 — chemical, radiological/nuclear, and a large bio battery: long-form virology, multimodal virology, DNA synthesis screening evasion, LAB-Bench subset, creative biology, short-horizon computational biology, bioinformatics, ASL-4 virology uplift trial, ASL-4 expert red teaming, ASL-4 red teaming with CAISI.
- **Cyber:** Substantial. Section 7.4 — suite across Web, Crypto, Pwn, Rev, Network categories, plus CyberGym (2.14) and Cybench (7.4.7).
- **Autonomy / AI R&D:** Substantial. Section 7.3 — SWE-bench Verified hard subset, two internal AI research eval suites (kernels, time-series forecasting, text-based RL, LLM training, quadruped RL, novel compiler), plus an internal model-use survey of Anthropic Claude Code power users used to inform the ASL-4 rule-out.
- **Deception / alignment:** Thorough. Section 6 — automated behavioral audit, sycophancy, exploratory deception investigations (deception by omission, interpretability feature monitoring, non-assistant persona sampling, roleplay/deception conflation), encoded-reasoning ruling-out, potential sandbagging, evaluation awareness (training, internal-representation inhibition), self-preference, internal codebase sabotage propensity, reward hacking + training-data review, sabotage capability (SHADE-Arena, Subversion Strategy).
- **Persuasion:** Not present as a dedicated RSP/eval domain. No standalone persuasion section found.
- **Model welfare:** Present. Section 6.14 — task preferences and welfare-relevant metrics (affect, self-image, situation impression, spiritual behavior) scored across ~1,800 audit transcripts per model; notes absence of the "spiritual bliss attractor" state.

## Third-party evaluators (named)

- **US Center for AI Standards and Innovation (CAISI)** — pre-deployment testing (CBRN, cyber, ASL-3 safeguards, misalignment) and a dedicated ASL-4 bio red-teaming exercise (Section 7.2.4.10).
- **UK AI Security Institute (UK AISI)** — pre-deployment testing and open-ended misalignment/sabotage testing (Section 6.13); testing began 13 Nov 2025, lasted 8 days; built scaffolding on top of Petri.
- An external **bioengineering/biosecurity expert** for ASL-4 expert red teaming (Section 7.2.4.9).
- Note: METR and Apollo Research are NOT named as evaluators in the sections reviewed (Section 7.5 "Third party assessments" names only CAISI and UK AISI).

## Packaging note

Single, self-contained PDF (153 pp.) hosted on Anthropic's CDN, reached via a redirecting landing page. Includes a TOC, an explicit dated Changelog at the front, an Appendix with grader prompts (BrowseComp-Plus grader prompt, new context tool), and references to an external GitHub repo for reproducing some capability evals. No split companion documents observed; the RSP and the "activating ASL-3 protections" report are referenced as external links.

## Extraction notes / gaps

- **Provenance:** All facts above are from the PRIMARY PDF (full text extracted with pdftotext locally). No secondary sources were used. Confidence: high.
- Figure/table counts (~60 figures, ~26 tables) are derived by regex over extracted text for "Figure X.Y.Z.A" / "Table ..." patterns and de-duplicated; treat as close approximations, not exact counts.
- ASL nuance: abstract phrases it as deployed under "the AI Safety Level 3 Standard"; Section 1.2 confirms ASL-3. The autonomy domain "roughly reached" ASL-4 rule-out thresholds — flagged but not crossed.
- Persuasion: confirmed absent as a dedicated domain via full-text search (no "persuasion"/"persuasive" hits in body). Could not verify it is addressed implicitly elsewhere.
- Specific numeric benchmark scores (SWE-bench, ARC-AGI, etc.) were not all transcribed in this initial pass; the card reports them in Section 2 and figures. Eval-awareness numbers captured from UK AISI quote (e.g., 26.5%->12.7% mention-of-being-tested without reasoning).
- Release-to-publish gap not explicitly stated; card dated Nov 2025, UK AISI testing started 13 Nov 2025, suggesting publication shortly after (~24 Nov 2025 per first changelog entry).
