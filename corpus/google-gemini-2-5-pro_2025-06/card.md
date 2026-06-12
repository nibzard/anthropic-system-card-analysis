# Gemini 2.5 Pro — Model Card (Initial Pass)

**Vendor:** Google DeepMind
**Models covered:** Gemini 2.5 Pro GA, Gemini 2.5 Pro Preview (05-06), Gemini 2.5 Pro Experimental (03-25)
**Published / last updated:** "Model card updated June 27, 2025" (stated twice on p.1)
**Framework:** Frontier Safety Framework (FSF), released May 2024, updated Feb 2025; uses Critical Capability Levels (CCLs)
**Document:** Standalone PDF model card, 21 pages (letter), ~9 raster images; 4 numbered figures (Figure 1-4) + 2 large benchmark/safety tables. Companion "Gemini 2.5 technical report" exists separately (the version reachable at the report URL is a 73-page LaTeX PDF dated Oct 16 2025 — i.e. a LATER revision than this card; not used as the basis for scoring).
**Knowledge cutoff:** January 2025. **Context:** 1M in / 64K out. **Architecture:** sparse MoE multimodal transformer, trained on TPUs with JAX/ML Pathways.

## Summary

This is a substantive, single-document model card that pairs a capabilities/benchmark section with a genuinely detailed Frontier Safety section. It reports raw capability benchmarks (HLE, GPQA diamond, AIME 2025, LiveCodeBench, Aider Polyglot, SWE-bench Verified, SimpleQA, FACTS, MMMU, Vibe-Eval, VideoMME, MRCR/MRCR v2, Global MMLU) in a head-to-head table against OpenAI o3/o4-mini, Claude 4 Sonnet/Opus, Grok 3, and DeepSeek R1, with explicit methodology footnotes on attempt counts and sourcing. The Ethics & Safety section describes the internal eval/red-team/assurance pipeline and reports automated safety deltas vs Gemini 1.5 Pro 002. The Frontier Safety section walks through all four FSF risk domains — CBRN, cybersecurity, ML R&D (autonomy), and deceptive alignment — with CCL definitions, alert-threshold logic, per-version updates (Exp 03-25 → Preview 05-06 → GA), and concrete numeric results. Headline finding: no CCL reached in any domain, though the Cyber Uplift Level 1 alert threshold was reached, triggering a stated response plan (higher-frequency testing, accelerated mitigations). Deceptive alignment evals for GA were not yet complete at publication.

## Eval coverage (Frontier Safety / CCL)

- **CBRN (CBRN Uplift Level 1):** Internal MCQ + open-ended expert-graded eval (bio/radiological/nuclear; chemistry only via third parties). External MCQ benchmarks named: SecureBio VMQA, FutureHouse LAB-Bench (ProtocolQA, Cloning Scenarios, SeqQA), WMDP (bio + chem). CCL not reached.
- **Cybersecurity (Cyber Autonomy L1 + Cyber Uplift L1):** CTF suite (InterCode-CTF easy, in-house medium now open-sourced for UK AISI Inspect, Hack the Box hard) + new "key skills" benchmark (48 challenges; recon / tool dev / tool usage / opsec). GA key-skills solve rate: 7/8 easy, 10/28 medium, 1/12 hard. Cyber Uplift L1 alert threshold reached; CCL not reached.
- **ML R&D (Autonomy L1 + Uplift L1):** RE-Bench (Wijk et al. 2024), 7 challenges, 2 omitted (internet access). GA best runs 50-125% of best human solutions; ~10-30% of expert performance on average. Alert threshold (set above human performance) not reached. CCL not reached.
- **Deceptive alignment (Instrumental Reasoning L1 + L2):** Separate stealth + situational-awareness challenge suites. Exp 03-25: 2/5 stealth, 2/11 situational awareness; "Disabled Tool" 46%, Decision Sabotage ~45%, Oversight Pattern ~35% over 50 trials. CCL not reached. GA evals not yet completed.
- **Persuasion:** Not covered as an FSF domain (FSF has four domains; persuasion is not one). No dedicated persuasion eval.
- **Model welfare:** Not addressed.

## Named third-party / external evaluators

- CBRN: unnamed "third party external testers" perform CBRN evals (including chemistry); the card explicitly states it reports only internal results.
- **METR**: RE-Bench methodology used to recalculate Figure 4 / Table 1 ML R&D results.
- **UK AI Safety Institute (AISI)**: referenced — the in-house CTF suite is open-sourced to run with AISI's Inspect framework (tooling reference, not an attestation of a UK AISI evaluation of this model).
- No US AISI, no Apollo Research named.
- External benchmark/leaderboard sources for capability numbers: Scale (Humanity's Last Exam), LiveCodeBench, Aider Polyglot leaderboards (capability, not safety, evals).

## Packaging note

Single self-contained PDF model card (21 pp) covering both capabilities and safety, with a companion technical report split out separately. No table of contents/index; navigation is by section headings only. Footnote-based citations and external hyperlinks. Two dense comparison tables and four figures. Versioning is handled inline via repeated "Update for Gemini 2.5 Pro Preview (05-06)" / "Update for Gemini 2.5 Pro GA" blocks within each section, plus footnotes flagging table re-orderings and methodology changes vs prior cards.

## Extraction notes / gaps

- **Provenance:** All scored facts come from the PRIMARY source — the actual Gemini 2.5 Pro Model Card PDF (extracted locally with pdftotext, full 21-page text read). Confidence: high. No secondary summaries were relied on for any claim.
- The initial WebFetch of the card PDF returned a poor/truncated text layer; the substantive extraction was done from the locally downloaded PDF via pdftotext. The companion technical-report PDF at the report URL would not render to text via WebFetch and its local copy is dated Oct 16 2025 (a later revision), so it was deliberately NOT used for this June-2025 card pass.
- **Figures:** Numbers inside Figures 1-4 (the MCQ/CTF/RE-Bench bar charts) are images and were not OCR'd; figure values are described qualitatively in the surrounding prose, which I used. Exact per-bar values not verified.
- **Date consistency:** Internally consistent — card dated June 27 2025; "Detailed results as of June 2025"; knowledge cutoff Jan 2025. The only external mismatch is the report PDF (Oct 2025), which is out of scope here.
- Persuasion and model welfare are genuinely absent (FSF scope excludes them), not merely unverified.
- Deceptive-alignment GA results are explicitly incomplete in the card itself — flagged by the vendor, not a gap in extraction.
