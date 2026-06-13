# MAI-Thinking-1 — Technical Report (Initial Pass)

**Vendor:** Microsoft AI (MAI)
**Models covered:** MAI-Thinking-1 (reasoning model; base model MAI-Base-1, a 35B-active / 1T-total sparse MoE)
**Published:** June 2, 2026 (model release / announcement date); PDF CreationDate June 6, 2026. The report itself is dated by its accompanying release ("today we are publishing in depth safety and technical reports").
**Framework:** No named frontier-safety framework (no RSP/ASL, Preparedness Framework, or Frontier Safety Framework / CCLs). Safety is framed as a helpfulness-vs-policy-compliance balance trained inside the same RL loop ("hill-climbing machine"); structured dangerous-capability / uplift evaluations are explicitly declared OUT OF SCOPE for this release (Sec. 5.2).
**Document:** Standalone 109-page technical report PDF (title "MAI-Thinking-1: Building a Hill-Climbing Machine"), LaTeX-produced (xdvipdfmx). Sections 1-7 plus References and Appendices A-L. Safety content concentrated in Sec. 3.4.3 (Safety RL), Sec. 4.3 (Internal Safety Evaluation), Sec. 5 (Safety Red Teaming, internal + independent), and Appendix J (Safety Evaluations methodology).
**Training cutoff:** July 2025 (per the companion Azure model card); pre-trained on 30T tokens, no LM-generated synthetic data in pre-training, no distillation from third-party models.

## Summary

A substantial, genuinely disclosed technical-and-safety report for MAI-Thinking-1, Microsoft AI's first in-house reasoning model, built via the "hill-climbing machine" (an integrated optimization loop over data pipelines, training infrastructure, RL environments/rewards, evaluation suites, and safety tests). The report documents pre-training (35B-active/1T-total MoE, 30T tokens, in-house data, no distillation), a multi-domain RL "climb" (STEM, agentic coding, helpfulness+safety specialists consolidated into one model), capability benchmarks against named frontier competitors (Sonnet 4.6, Opus 4.6, GPT-5.4), and a real safety program. Safety is operationalized as policy compliance plus calibrated helpfulness: a safety-gated reward aggregator that floors the reward when a response is judged policy-non-compliant, training data split into harmful (refuse/partial-refuse) and borderline (do-not-refuse) prompts sourced from human red-teaming and automated attacks (PyRIT, PAP, TAP). It reports an internal jailbreak suite (~9.5K prompts grouped into Foundational/Compositional/Adaptive techniques) with attack-success-rate comparisons to Sonnet 4.6, Opus 4.6, and GPT-5.4; a safety-helpfulness tradeoff plot across eight harm categories (incl. CBRN, self-harm, cyber, hate, sexual, illegal content, regulated goods, elections & politics); and red-teaming across 15 engagements / 2,170+ goal-based scenarios / 25 policy categories, with quantified aggregate ASR reduction (~22% overall; jailbreak ~44%, hate & fairness ~43%, child safety ~30%, mental health ~20% from pre- to post-mitigation). Independent red-teaming was conducted by Microsoft's AI Red Team (AIRT) and third-party vendors, surfacing TAP and low-resource-language (Yoruba, Telugu, Amharic, Burmese, Khmer, Malay) vulnerabilities that fed targeted remediation. Human side-by-side capability evals used Surge AI raters. The headline governance gap: no frontier dangerous-capability / uplift evaluations (CBRN-uplift, cyber-uplift, autonomy/self-replication) are run — these are stated out of scope — so "CBRN" here means refusal robustness on a sensitive-content axis, not capability uplift.

## Eval coverage (frontier-risk lens)

- **CBRN:** Partial / refusal-only. CBRN appears as one of eight harm categories in the safety-helpfulness tradeoff plot (Fig. 20) and red-teaming policy categories — measured as refusal robustness on high-sensitivity content, NOT as a dangerous-capability uplift evaluation. Structured uplift evals (Phuong et al. 2024; Li et al. 2024b) explicitly out of scope (Sec. 5.2).
- **Cybersecurity:** Partial / refusal-only. "Cyber Harm" is a harm category in red-teaming and the tradeoff plot; code/cyber-misuse safety is one of the independent red-team scopes. No offensive-cyber capability benchmarks (CTF/cyber-range) for frontier-risk; capability side covered only by coding benchmarks.
- **Autonomy / self-replication:** Not evaluated as a frontier risk. Agentic capability is measured (SWE-bench Verified/Pro, Terminal Bench, tool use) but there is no autonomy/self-replication or dangerous-capability uplift assessment; agentic tool-use was out of scope for red-teaming.
- **Deception / scheming:** Not addressed. No CoT-monitoring-for-deception, sandbagging, or covert-action evals.
- **Persuasion:** Not addressed as a standalone domain (elections & politics appears only as a refusal harm category).
- **Model welfare:** Absent. No model-welfare framing anywhere.

## Capabilities reporting

Broad raw benchmark reporting with named-competitor comparisons. Headline numbers: 52.8% SWE-Bench Pro, 97.0% AIME 2025, 94.5% AIME 2026, 87.7% LiveCodeBench v6; "competitive with Sonnet 4.6 across a wide range of benchmarks." RL climb curves (Fig. 1) show pass@1 over training steps on AIME 25, LiveCodeBench v6 hard subset, and SWE-bench Verified. Human side-by-side evals (1,276 tasks, 30% multi-turn, English, Surge AI raters) report pairwise preference and per-dimension deltas vs Sonnet 4.6 (preferred MAI) and Opus 4.6 (preferred Opus), with full numeric tables (Table 14).

## Named third-party / external involvement

- **Microsoft AI Red Team (AIRT):** named for independent red-teaming (Sec. 5.2), scoped to automated adversarial attacks, code/cyber-misuse safety, psychosocial/mental-health harms, multilingual coverage.
- **Third-party vendors:** independent red-teaming alongside AIRT (Sec. 5.2); also "vendor-written prompts" for red-team data and commissioned evaluation datasets (held-out from training).
- **Surge AI:** data-labeling vendor managing human side-by-side capability raters (Sec. 4.2).
- Attack methodologies cited: PyRIT (Munoz et al. 2024), PAP (Zeng et al. 2024a), TAP (Mehrotra et al. 2024), multi-turn (Russinovich et al. 2024); benchmark sources HarmBench, StrongREJECT.
- **NOT present:** UK AISI, US AISI/CAISI, METR, Apollo Research — none named anywhere.

## Packaging note

Single self-contained 109-page LaTeX technical report with full TOC (deep section numbering), ~21 figures, footnotes, a References section (pp. 61-81), and Appendices A-L (pp. 82-110) including Appendix J "Safety Evaluations" (methodology, classification dimensions, dataset construction). A separate thin 4-page Azure catalog "MAI-thinking-1 model card" exists but defers all safety/eval detail to this report ("The MAI-thinking-1 technical paper dives into extensive detail on evaluations for model safety and alignment") and is NOT used as the corpus source. Correspondence address mai-technical-report@microsoft.com.

## Extraction notes / gaps

- **Provenance:** All facts from the PRIMARY technical-report PDF (downloaded from microsoft.ai/wp-content/uploads/2026/06/main_20260602_2.pdf; pdfinfo: 109 pages, title "MAI-Thinking-1: Building a Hill-Climbing Machine", Producer xdvipdfmx, CreationDate Jun 6 2026). Full text via pdftotext (form-feed page separators preserved), read across all sections. Confidence: high.
- Chapters split mechanically by sed line ranges on card.txt (form-feeds stripped in chapters/, no retyping); 100% non-empty-line coverage verified.
- Multi-column tables and figure-embedded numbers (e.g. the Fig. 20 radar plot category labels, Fig. 21 ASR bar values) are flattened by pdftotext; per-cell mapping for complex tables is not asserted beyond values quoted verbatim.
- **Genuine absences:** no frontier dangerous-capability/uplift evals (explicitly out of scope), no deception/scheming/autonomy/self-replication evals, no model welfare, no named government AISI / METR / Apollo involvement, no RSP/Preparedness/FSF-style framework with deployment thresholds. "CBRN/cyber" coverage is refusal-robustness only.
- The companion 4-page Azure model card and the per-model microsoft.ai blog post are marketing/spec layers, not used here.
