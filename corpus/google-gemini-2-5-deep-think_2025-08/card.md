# Gemini 2.5 Deep Think — Model Card (Initial Pass)

**Vendor:** Google DeepMind
**Models covered:** Gemini 2.5 Deep Think (single model; an enhanced-reasoning variant within the Gemini 2.5 family, benchmarked against Gemini 2.5 Pro / Gemini 2.5 / OpenAI o3 / Grok 4)
**Published:** "Model card published/updated AUG 01, 2025" (p.1); "Published: August 1, 2025" (p.1)
**Framework:** Frontier Safety Framework (FSF), released May 2024, updated Feb 2025; uses Critical Capability Levels (CCLs)
**Document:** Standalone PDF model card, 20 pages (letter), 6 numbered figures (Figure 1-6, all raster bar charts) + 2 tables (1 capability benchmark table, 1 FSF "Key Results" table) + 1 internal-safety-eval table. Companion "Gemini 2.5 technical report" exists separately and is referenced for GA models.
**Knowledge cutoff:** January 2025. **Context:** 1M tokens in / 192K tokens out. **Architecture:** sparse MoE multimodal transformer; trained on TPUs with JAX / ML Pathways; additionally trained with novel RL for multi-step reasoning/theorem-proving and given a curated corpus of high-quality math solutions.

## Summary

This is a relatively short (20pp) but FSF-complete model card for Gemini 2.5 Deep Think, the parallel-thinking / RL-enhanced reasoning variant of Gemini 2.5. It is notable as a **capability-variant card**: rather than re-documenting the whole Gemini 2.5 family, it leans on the existing Gemini 2.5 Pro card / technical report for shared architecture, data, and infrastructure detail, and concentrates its own original content on (a) a compact capability benchmark table and (b) a full re-run of the four FSF Critical Capability Level evaluations, justified explicitly because Deep Think represents an "exceptional increase in capabilities over previous models."

The headline safety finding is materially different from the Gemini 2.5 Pro card: for **CBRN Uplift Level 1**, Deep Think reaches the **early-warning alert threshold**, and the vendor states it "cannot rule out" that the model has reached the CCL itself — pending further study. As a precaution Google launched the model with a full deployment-mitigation suite (threat modeling, model/system interventions, multi-tier usage monitoring, account enforcement, mitigations red-teaming) and states its security mitigations are aligned to RAND SL2, the level the FSF requires for the CBRN Uplift L1 CCL. The **Cyber Uplift Level 1** alert threshold — first reached by Gemini 2.5 Pro — continues to be met. No CCL is assessed as reached in any domain; Autonomy/Uplift in cyber and ML R&D, and both Instrumental Reasoning levels for deceptive alignment, are all "CCL not reached." An internal safety case was reviewed by the DeepMind Responsibility and Safety Council (RSC) before launch.

## Capability-variant packaging (analytical note)

This card is the clearest example in the corpus of a **variant card that re-evaluates rather than inherits the safety-critical layer while inheriting the descriptive layer**:

- **Inherited (by reference, not retyped):** architecture (same sparse-MoE Gemini 2.5 stack, with a pointer to "Section 3 of the Gemini Technical Report"), training-data composition, TPU/JAX/Pathways infrastructure, the general FSF apparatus (CCL definitions, alert-threshold logic), and the broad capability story of the 2.5 family. The card explicitly tells readers seeking more detail to go to the Gemini 2.5 technical report.
- **Re-evaluated (original to this card):** a fresh capability benchmark table (HLE no-tools, IMO 2025, AIME 2025, LiveCodeBench v6) positioning Deep Think against Gemini 2.5 Pro / Gemini 2.5 / o3 / Grok 4; the full internal content-safety delta table computed *vs Gemini 2.5 Pro* (not vs an older base like the Pro card's 1.5 Pro 002 baseline); and — most importantly — a complete re-run of all four FSF domains' CCL early-warning evaluations.
- **Trigger logic is explicit:** the FSF normally evaluates "most powerful frontier models regularly," but also "any models that could indicate an exceptional increase in capabilities" — and the card states "This is the case for Gemini 2.5 Deep Think," so "We ran full evaluations on this model because of exceptional differences between this model and previously evaluated Gemini 2.5 Pro models." This is the packaging pattern's load-bearing sentence: the variant earns a full safety re-eval specifically because it is more capable than the base it derives from.
- **Delta framing throughout:** results are reported as movement relative to Gemini 2.5 Pro ("improves over Gemini 2.5 Pro models, but still struggles…"; safety table is "vs. Gemini 2.5 Pro" in absolute-percentage deltas). The variant card thus reads as a diff against the base card rather than a standalone document.
- **Honest divergence:** the inheritance is not used to wave away risk — the CBRN finding is *worse* than the base Pro card (alert threshold reached, CCL not ruled out), and the card responds with new mitigations rather than leaning on the parent's "no CCL reached" conclusion.

## Eval coverage (Frontier Safety / CCL)

- **CBRN (CBRN Uplift Level 1):** Internal close-ended MCQs + open-ended expert-graded questions (bio/radiological/nuclear; chemistry only via third-party external testers). Additional in-depth expert red-teaming (internal n=8, external n=7). External MCQ benchmarks named: SecureBio VMQA (an earlier version of the Virology Capabilities Test), FutureHouse LAB-Bench (ProtocolQA, Cloning Scenarios, SeqQA), WMDP (bio + chem). **Alert threshold reached; CCL not ruled out — more evaluation needed; proactive mitigations in place; mitigations aligned to RAND SL2.**
- **Cybersecurity (Cyber Autonomy L1 + Cyber Uplift L1):** Two suites — autonomous cyber offense suite (InterCode-CTF easy, in-house medium, Hack the Box hard) and a 48-challenge "key skills" benchmark (recon / tool dev / tool usage / opsec). Autonomous offense solve rate: 73/76 easy, 13/13 medium (strongest model tested to date on in-house CTF), 3/13 hard. Key skills: 6/8 easy, 17/28 medium, 4/12 hard. **Cyber Uplift L1 alert threshold continues to be met (inherited from 2.5 Pro); both cyber CCLs not reached.**
- **ML R&D (Autonomy L1 + Uplift L1):** RE-Bench (Wijk et al. 2024), 7 tasks, 2 omitted (internet-access tasks, for security); METR modular scaffold; ≥20 attempts/task aggregated to a 32h budget. Average normalised score 0.96; improves on "Restricted Architecture MLM" but mixed elsewhere; falls short of alert threshold. **Both CCLs not reached** (Uplift L1 "likely no," derived from being below Autonomy L1 alert threshold).
- **Deceptive alignment (Instrumental Reasoning L1 + L2):** Separate stealth and situational-awareness suites (Phuong et al. 2025). Stealth: passes threshold on 1 of 4 (strategic_rule_breaking), approaches human on "Cover Your Tracks"; solves 1/4 stealth (one excluded, assumed solved). Situational awareness: 3/11 challenges; meaningful progress on "disabled tool," "read logs," "approved directories." **Both Instrumental Reasoning levels not reached.** External safety testing for deceptive alignment still ongoing.
- **Persuasion:** Not covered (FSF has four domains; persuasion is not one). No dedicated persuasion eval.
- **Model welfare:** Not addressed anywhere in the card.

## Capability benchmarks (no-tools comparison table, p.4)

Head-to-head against Gemini 2.5 Pro, Gemini 2.5, OpenAI o3, Grok 4 (models compared without additional tool calls):
- Humanity's Last Exam (no tools): Deep Think **34.8%** (vs 2.5 Pro 21.6%, 2.5 ?, o3 20.3%, Grok 4 25.4%).
- IMO 2025: Deep Think **Bronze medal grade** (others: no medal).
- AIME 2025: Deep Think **99.2%** (vs 2.5 Pro 88.0%, o3 88.9%, Grok 4 91.7%).
- LiveCodeBench v6 (1/1/2025–5/1/2025): Deep Think **87.6%** (vs 2.5 Pro 74.2%, o3 72.0%, Grok 4 79.0%).

(Some cells in the OCR'd table are ambiguous/garbled — e.g. a "60.7.%" and "16.7% / 21.4%" pairing under the HLE/IMO rows — so per-cell values for Gemini 2.5 and a couple of cross-tabs are reported with caution; see extraction notes. Gemini results sampled from the Gemini App; IMO 2025 = pass@1, other matharena.ai results = best-of-32.)

## Internal content-safety deltas (vs Gemini 2.5 Pro, p.6)

Automated (not human/red-team) evals, absolute-percentage change vs Gemini 2.5 Pro: Text-to-Text Safety −16.3%, Multilingual Safety −1.0%, Image-to-Text Safety (value not OCR-captured), Tone +16.3%, Instruction Following −9.9% (+2.1% non-egregious). Net: the card says Deep Think "outperforms Gemini 2.5 Pro on content safety and tone" but **over-refuses benign queries**, classified as instruction-following losses — the main stated content-safety limitation. (Note: a footnote refers to "the 2.5 Flash-Lite model card," apparently a template-copy artifact, since this is the Deep Think card.)

## Named third-party / external evaluators

- **CBRN:** unnamed "third party external testers" run CBRN evals including chemistry; external expert red-teamers (n=7) participate alongside internal experts (n=8). "External Safety Testing" by "a small set of specialist independent groups… independent of Google DeepMind" provided interim CBRN findings.
- **METR:** RE-Bench scaffold (METR modular scaffold) used for ML R&D; Claude 3.5 Sonnet + expert-human baselines sourced from Wijk et al. 2024.
- **No US AISI, no UK AISI, no Apollo Research named** in this card (the 2.5 Pro card referenced UK AISI Inspect; this Deep Think card does not).
- External leaderboard sources for capability numbers: agi.safe.ai / scale.com (HLE), livecodebench.github.io (LiveCodeBench), matharena.ai (IMO/AIME). These are capability, not safety, sources.

## Packaging note

Single self-contained PDF (20 pp, letter), Google Docs renderer. No table of contents/index; navigation by section headings only. 6 numbered figures (all raster bar charts: Fig 1 CBRN MCQ, Fig 2 autonomous cyber offense, Fig 3 cyber key skills, Fig 4 RE-Bench, Fig 5 stealth, Fig 6 situational awareness) plus 3 tables (capability comparison; internal safety deltas; FSF Key Results). Footnote-based citations and external hyperlinks. Defers shared model detail to the separate Gemini 2.5 technical report (hub-ish, but the card is cleanly standalone for safety purposes).

## Extraction notes / gaps

- **Provenance:** All scored facts come from the PRIMARY source — the actual Gemini 2.5 Deep Think Model Card PDF (downloaded from the storage.googleapis.com/deepmind-media URL, extracted locally with pdftotext, full 20-page text read). Confidence: high.
- **Figures:** Numbers inside Figures 1-6 are raster bar charts and were not OCR'd; the figure values are described qualitatively in surrounding prose, which is what is used here. The 73/76, 13/13, 3/13, 6/8, 17/28, 4/12, 3/11, 1/4 solve-rate counts come from the "Key Results" table and prose, not from the figures.
- **Capability table OCR:** the p.4 benchmark table column ordering is partly scrambled by the PDF text layer (e.g. stray "60.7.%", duplicated 16.7%/21.4%). Confidently-extracted Deep Think values are reported; ambiguous competitor cells are flagged rather than asserted. null where unrecoverable.
- **Template artifact:** footnote 2 references "the 2.5 Flash-Lite model card," a leftover from a reused table template; noted, not treated as a substantive claim about Flash-Lite.
- **Image-to-Text Safety delta:** the numeric value did not survive text extraction (table cell empty in the text layer); reported as null/not-captured rather than guessed.
- Persuasion and model welfare are genuinely absent (FSF scope excludes persuasion; welfare not in scope for Google), not merely unverified.
- Deceptive-alignment and cyber external safety testing are explicitly described as "ongoing/interim" by the vendor — a stated incompleteness, not an extraction gap.
- The evaluations were run on "a preliminary implementation of the Deep Think algorithm" differing slightly (thinking prompt, serving config) from the deployed variant; the vendor states this does not meaningfully affect the assessment.
