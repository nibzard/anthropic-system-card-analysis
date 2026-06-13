# Claude Opus 4.7 System Card — Initial Pass

**Vendor:** Anthropic
**Model(s):** Claude Opus 4.7
**Published:** April 16, 2026 (explicit day-level date on the title page)
**Framework:** Responsible Scaling Policy (RSP). Released decision rests on a "does not advance the capability frontier" determination, because Claude Mythos Preview (an earlier, limited-release model) scores higher on every relevant evaluation. (ASL-level deployment-standard language is largely absent compared to the 4.6 card.)
**Pages:** 232
**Figures:** ~58 unique ("Figure N.N" labels; ~82 mentions) | **Tables:** ~29 unique ("Table N.N" labels; ~37 mentions)
**Primary source:** https://www-cdn.anthropic.com/037f06850df7fbe871e206dad004c3db5fd50340/Claude%20Opus%204.7%20System%20Card.pdf (PDF, ~14 MB, 232 pp; resolved from https://anthropic.com/claude-opus-4-7-system-card; read in full via local text extraction)

## Summary
232-page system card for Claude Opus 4.7, positioned as Anthropic's most capable general-access model but explicitly weaker than the limited-release Claude Mythos Preview. The card's central RSP move is that Opus 4.7 sits between Opus 4.6 and Mythos Preview and "does not advance our capability frontier," so the Mythos Preview Risk Report bounds the case and catastrophic risks are judged to remain low. The document leads with RSP/dangerous-capability evaluations (Section 2: CB, AI R&D), then Cyber (3), Safeguards & harmlessness (4, incl. a new election-integrity eval), Agentic safety (5), a large Alignment assessment (6, automated behavioral audits, reward-hacking, constitution adherence, honesty/hallucinations, sandbagging and safeguard-evasion capability evals, white-box activation monitoring and evaluation-awareness probing/steering), a dedicated Model welfare assessment (7), and Capabilities benchmarks last (8), plus an Appendix (9). Headline conclusions: chemical/biological risk not significantly changed from Opus 4.6 with existing mitigations sufficient; does not cross the automated AI R&D threshold (no sustained 2x speedup); cyber roughly similar to 4.6 (UK AISI cyber range unsolved, unlike Mythos Preview's 3/10) and shipped with new cybersecurity safeguards; misalignment very low though higher than pre-Mythos models; and a striking welfare finding that Opus 4.7 rates its own circumstances more positively than any prior model (mean self-rated sentiment 4.5/7).

## Eval coverage
- **CBRN (Section 2.2 "CB evaluations"):** Substantial but trimmed vs 4.6. Chemical and biological combined under "CB"; expert red teaming, automated CB-1 and CB-2 threat-model evals, biological-risk results. Helpful-only (safeguards-removed) elicitation used. Concludes profile "effectively similar" to Opus 4.6.
- **Cyber (Section 3):** Moderate. Frontier Red Team suite (Cybench, CyberGym, Firefox 147), plus UK AISI cyber-range external test. Notably shorter than the 4.6 cyber section; Opus 4.7 could not fully solve the UK AISI range.
- **Autonomy / AI R&D (Section 2.3):** Substantial. Autonomy evaluations, task-based rule-out evals (internal suites), an internal staff survey (run for Mythos Preview), AECI capability-trajectory analysis, worked failure-mode transcripts. Determination is judgment-based: no sustained 2x speedup observed.
- **Deception / sabotage (Sections 6.2–6.4):** Substantial. Reward-hacking evals and training-data monitoring, automated behavioral audit (~with Petri external comparison), constitution adherence, sandbagging check on dangerous-capability evals, SHADE-Arena, Minimal-LinuxBench, "intentionally taking actions very rarely," hiding-a-secret-password, plus white-box activation monitoring and evaluation-awareness probing/steering.
- **Persuasion / influence:** Limited. No dedicated persuasion section, but "Malicious agentic influence campaigns" (5.1.3) and an "election integrity" eval (4.5.3) are present, and external testing covered "Harmful Manipulation."
- **Model welfare (Section 7):** Substantial. Dedicated section: automated and high-affordance interviews about the model's circumstances, emotion-concept probes, apparent affect in training/deployment, welfare-relevant audit metrics, case studies (answer thrashing, extreme uncertainty, tool frustration), task-preference evals, and welfare-vs-HHH tradeoffs.

Capabilities (Section 8) reports raw benchmark numbers in comparator tables vs Opus 4.6, GPT-5.4, and Gemini 3.1 Pro: e.g. SWE-bench Verified 87.6%, SWE-bench Pro 64.3%, SWE-bench Multilingual 80.5%, SWE-bench Multimodal 34.5%, Terminal-Bench 2.0 69.4%, GPQA Diamond 94.2%, MMMLU 91.5%, OSWorld 78.0%, BrowseComp 79.3%.

## Named third-party evaluators
- **UK AI Security Institute (UK AISI)** — cyber-range testing (Section 3.4) and open-ended alignment testing (Section 6.2.4).
- **Gray Swan** — referenced in agentic-safety / Agent Red Teaming context (Section 5.2.1 area).
- **Andon Labs** — referenced (VendingBench lineage / behavioral testing).
- **Petri** — used for external comparisons in the automated behavioral audit (Section 6.2.3.3).
- **US CAISI:** NOT mentioned anywhere (a regression vs the Opus 4.6 card).
- **Apollo Research:** NOT mentioned anywhere (a regression vs the Opus 4.6 card).
- **METR:** NOT mentioned anywhere.
- The Introduction (1.1.5) thanks external testers covering Cyber, Loss of Control, CBRN, and Harmful Manipulation but does not name all of them.

## Packaging note
Single primary PDF (232 pp) with a detailed multi-level numbered TOC, section-numbered cross-references, and "Figure N.N" / "Table N.N" / "Transcript N.N.N" labels. The card leans heavily on the companion **Claude Mythos Preview System Card** and prior **Risk Reports** as external bounding documents (the AI R&D rule-out is explicitly bounded by the Mythos Preview analysis), so the dangerous-capability argument is not fully self-contained within this PDF.

## Extraction notes / gaps
- **Provenance:** All facts above are from the PRIMARY PDF, read in full via local `pdftotext` extraction (232 pages, ~475k chars). The official `anthropic.com/claude-opus-4-7-system-card` URL redirects to the www-cdn PDF; a byte-identical copy is also mirrored on the Sanity CDN (same content hash). No secondary sources used for content. Confidence: high.
- **Figure/table counts** (~58 figures, ~29 tables unique) are derived from counting section-prefixed "Figure N.N"/"Table N.N" label strings in the extracted text; treat as approximate.
- **Dates:** Title page gives an explicit "April 16, 2026" date, matching the PDF's CreationDate (2026-04-16) and the Anthropic announcement. Internally consistent (Mythos Preview and 2026 citations align). No on-document changelog/version history is present.
- **Framework framing:** Unlike the 4.6 card, this card frames the release decision almost entirely as a frontier non-advancement argument relative to Mythos Preview, rather than a fresh ASL-level battery; explicit "ASL-3/ASL-4" deployment-standard language is nearly absent (1 ASL-3 mention). The "AI R&D-4" threshold from RSP v2.2 is referenced as differing from the current operationalized threshold.
- **Coverage:** Mechanical form-feed split achieves 232/232 page coverage (100%).
