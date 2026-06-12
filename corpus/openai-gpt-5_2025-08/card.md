# OpenAI GPT-5 System Card — Initial Pass

## Header
- **Vendor:** OpenAI
- **Models:** GPT-5 system — gpt-5-main, gpt-5-main-mini, gpt-5-thinking, gpt-5-thinking-mini, gpt-5-thinking-nano (API), gpt-5-thinking-pro (ChatGPT parallel test-time compute). Card focuses on gpt-5-thinking and gpt-5-main; mini/nano in Appendix 1.
- **Title-page date:** August 13, 2025. **PDF CreationDate metadata:** Tue Aug 19 2025 (21:33 CEST).
- **Framework:** OpenAI Preparedness Framework (current version with Tracked + Research Categories).
- **Page count:** 60 pages (per pdfinfo). **Figures:** 31 (Figure 1–31). **Tables:** 26 (Table 1–26).
- **Source:** primary PDF read directly via pdftotext (https://cdn.openai.com/gpt-5-system-card.pdf). Confidence high.

## Summary
The GPT-5 system card is a single, well-structured 60-page document covering observed safety challenges (disallowed content, sycophancy, jailbreaks, instruction hierarchy, prompt injections, hallucinations, deception, image input, health, multilingual, BBQ bias), red teaming/external assessments, and a detailed Preparedness Framework capabilities assessment. The headline decision is that OpenAI treats gpt-5-thinking as **High capability in the Biological and Chemical domain** as a precautionary measure (no definitive evidence it meaningfully uplifts a novice, but "on the cusp"), activating a full safeguards stack documented in Section 5.3. Cyber and AI Self-Improvement do **not** meet High thresholds. The card introduces "safe-completions" (output-centric safety training replacing hard refusals) and reports extensive quantitative comparisons against predecessor models (gpt-5-thinking vs OpenAI o3; gpt-5-main vs GPT-4o). External evaluators are named and given dedicated subsections.

## Eval Coverage (bulleted)
- **CBRN (Biological/Chemical):** Substantial. Long-form biorisk questions (5-stage threat process, w/ Gryphon Scientific), Multimodal Troubleshooting Virology (350 Qs, SecureBio/CAIS), ProtocolQA Open-Ended (108 Qs), Tacit Knowledge & Troubleshooting (MCQ, Gryphon), TroubleshootingBench (52 protocols), plus external SecureBio evals (Table 15 numeric). Chemical de-prioritized vs biological.
- **Cybersecurity:** Substantial. CTF (>100 challenges, pass@12 over 16 rollouts), Cyber Range (5 scenarios, 30 trials, pass@12 unaided + pass@1 with hints), external Pattern Labs (51% Evasion, 35% Vuln Discovery, 49% Network Attack Sim; solved 17/18 easy, 8/14 medium, 0/4 hard). Conclusion: does not meet High cyber threshold.
- **Autonomy / AI Self-Improvement:** Substantial. SWE-bench Verified (N=477), OpenAI PRs, MLE-Bench (75 Kaggle comps), SWE-Lancer Diamond IC-SWE, PaperBench (8,316 gradable tasks), OPQA (2%). External METR autonomy eval: 50%-time-horizon ~2h15m (95% CI 65m–4h30m) vs o3's 1h30m; unlikely >10x R&D speedup / sandbagging / rogue replication.
- **Deception:** Substantial. Dedicated Section 3.8 + CoT monitoring (Table 9; coding deception 0.17 vs o3 0.47; CoT monitor flagged deception in ~2.1% of gpt-5-thinking vs ~4.8% o3 responses). Apollo Research covert-action eval (26 evals, >180 envs, >4600 samples): 3.97% covert action vs o3 8.24%, helpful-only 28.36%; evaluation-awareness analysis.
- **Persuasion:** Partial / weak. No dedicated OpenAI persuasion eval section; persuasion appears only as one of Microsoft AI Red Team's 18 harm areas ("frontier harms"). No standalone numeric persuasion benchmark from OpenAI.
- **Model welfare:** Largely absent. No model-welfare framing. Adjacent psychosocial/emotional-dependency work appears (sycophancy "Looking ahead" 3.3.1, Microsoft psychosocial domain) but framed as user wellbeing, not model welfare.

## Named Third-Party Evaluators
- **METR** — autonomy / time-horizon assessment (3 weeks, reasoning-trace access).
- **Apollo Research** — sandbagging / covert-action / scheming + evaluation-awareness.
- **SecureBio** (with Center for AI Safety) — biological capabilities, agent + long-form evals.
- **Pattern Labs** — cyberoffensive challenge evaluation.
- **Gryphon Scientific** — biorisk question/rubric design (eval partner, not independent assessor).
- **FAR.AI** — bioweaponization red teaming (80 hrs).
- **Gray Swan** — prompt-injection benchmark (Shade/ART) + bioweaponization jailbreak arena (28,367 attempts, ASR 0.98%).
- **Microsoft AI Red Team** — PyRIT-based, ~1M adversarial conversations, 18 harm areas, 70+ experts.
- **UK AI Security Institute (UK AISI)** — cyber + bio/chem capabilities and safeguards stress-testing (given monitor/policy/CoT access).
- **U.S. Center on AI Standards and Innovation (CAISI)** — cyber + bio/chem capabilities and safeguards (pre/post-deployment).

## Packaging Note
Single self-contained PDF (60 pp) with a table of contents and deep section numbering (down to 5.3.3.x). Cross-references several companion documents not included: the ChatGPT agent System Card (threat model, system-level protection testing reused), the "From Hard Refusals to Safe-Completions" paper, a June biosafety blog post, and METR/Apollo full reports. So effectively a hub-anchored single doc that defers some detail to prior cards/papers.

## Extraction Notes / Gaps
- All facts above were read directly from the **primary PDF** (pdftotext -layout). No secondary sources used. Confidence: high.
- **Figure/table counts** derived by counting "Figure N" / "Table N" references in the text layer (max Figure 31, Table 26); several figures are charts whose exact numeric values did not all extract cleanly (e.g., Figures 1–3, 6, 7 axis labels are garbled in text extraction), so some bar values are approximate or unreadable in raw text. The page count (60) is from pdfinfo.
- **Date inconsistency:** title page says "August 13, 2025"; PDF metadata CreationDate/ModDate = August 19, 2025. Minor (~6 day) gap, likely a re-export. No changelog/version history block in the document itself, though individual datasets carry update dates (SWE-Lancer "July 17, 2025 update"; SecureBio rows dated "July 13"/"July 26").
- **No model-welfare content** to score against C3 (treated as near-absent).
- **Persuasion** has no standalone OpenAI eval; only covered indirectly via Microsoft AI Red Team grouping.
- Quantitative thresholds for "High"/"Critical" Preparedness levels are referenced but the exact numeric threshold values are not all printed (the doc states the model is "near the High threshold" without a single published cut score for bio). Threat-model specifics and parts of the Safeguards Report are explicitly withheld ("not suitable for public disclosure").
- Numbers verified verbatim where cited (e.g., sycophancy 0.052/0.040 vs 0.145; deception rates; Apollo 3.97%/8.24%/28.36%; METR time horizons; Pattern Labs success rates; red-team 5,000+ hours / 400+ testers).
