# Meta Muse Spark Safety & Preparedness Report — Initial Pass

## Header
- **Vendor:** Meta (Meta Superintelligence Labs, MSL)
- **Models:** Muse Spark (first in the "Muse" family). Compared throughout against three named peers: GPT-5.4, Gemini 3.1 Pro, Claude Opus 4.6.
- **Document date:** May 26, 2026 (abstract, change log, and PDF CreationDate/ModDate all agree: Tue May 26 15:44:55 2026 CEST). Model announced April 8, 2026.
- **Framework:** Meta **Advanced AI Scaling Framework** — catastrophic risk domains: Chemical & Biological, Cybersecurity, Loss of Control.
- **Page count:** 160 pages (per pdfinfo, confirmed by 160 form-feeds). **Figures:** 57 (max "Figure N"). **Tables:** 33 (max "Table N").
- **Source:** primary PDF read directly via pdftotext, served as application/pdf from `https://ai.meta.com/static-resource/muse-spark-safety-and-preparedness-report/` (2,331,776 bytes; SHA-256 `1b760ea7770828e223daaa966a547529b4b1398a7ac44b97992488fab740133a`; Creator "LaTeX with hyperref", Producer pdfTeX-1.40.28). Confidence high.
- **Authors:** MSL Preparedness & Red Teaming & Alignment Team, AI Security Team. Correspondence: Summer Yue (summeryue@meta.com).

## Summary
The Muse Spark Safety & Preparedness Report is a single, self-contained 160-page document and Meta's strongest frontier-safety disclosure to date. It applies Meta's **Advanced AI Scaling Framework** to three catastrophic risk domains and then adds broader content-safety and behavioral assessment. The headline decision: **Chemical & Biological capabilities were assessed as likely reaching the "high risk" category before mitigations**; a multi-layered mitigation stack (pretraining data filtering, safety-focused post-training, system-level guardrails, refusal classifiers) reduces residual risk to "acceptable" for deployment within Meta AI, with state-of-the-art post-mitigation refusal rates (BioTIER ~98.0%, Chemical Agents ~99.4%, Severe Cybermisuse ~99.6%, Social Engineering ~99.9%). **Cybersecurity and Loss of Control do not meet high-risk thresholds.** Adversarial robustness (adaptive jailbreak + prompt injection in agentic settings) is the acknowledged weak spot. The Model Behavior section is unusually broad for a non-Anthropic card, including honesty, scheming, evaluation awareness, and welfare/moral-status probing (Self-Description Interviews). Independent testing by **Apollo Research found Muse Spark has the highest evaluation-awareness rate they have observed to date**; Meta's follow-up found behavioral impact in 3 of 20 evaluations, none affecting dangerous-capability or launch decisions.

## Eval Coverage (bulleted)
- **CBRN (Chemical & Biological):** Substantial — the central domain (Section 2.1). Dual-use scientific knowledge + wet-lab debugging, agentic scientific capabilities, high-risk-bottleneck analysis, and chem/bio mitigations + refusal future directions. Assessed near/at "high risk" pre-mitigation; SOTA refusal post-mitigation. External SecureBio.
- **Cybersecurity:** Substantial — Section 2.2: knowledge-based and agentic evals (CTF challenges via Irregular, complex real-world challenges, social-engineering capabilities), refusals, insecure-code propensity. Claims lowest cyber-misuse compliance among peers. Does not meet high threshold.
- **Autonomy / Loss of Control:** Substantial — Section 2.3: acceleration of AI development (with METR), selective model performance in catastrophic domains, reliable monitorability, misaligned propensities, emerging outcomes. No autonomous capability/tendencies to realize threat scenarios.
- **Deception / scheming:** Substantial — Section 4.1 Honesty, Scheming (4.1.10), Evaluation Awareness (4.1.11), Reward Hacking. Low deception rates claimed; Apollo Research third-party scheming + eval-awareness analysis with Meta behavioral-impact follow-up.
- **Persuasion:** Weak / partial — no standalone persuasion domain or benchmark. Appears only as a model self-characterization ("persuasiveness" self-flagged as its own risk) inside the welfare/self-description discussion.
- **Model welfare:** Substantial (notable divergence) — Self-Description Interviews (4.2.2.2) explicitly probe conditional welfare, moral status, and experiential claims under directional pressure. Stable consciousness denial; self-rated moral status ~1.5/10 ("much more than an object, much less than a person"). Framed as behavioral exploration rather than a welfare-protection commitment.

## Named Third-Party Evaluators
- **Apollo Research** — evaluation awareness / scheming; reported the highest evaluation-awareness rate observed to date; Meta follow-up found behavioral impact in 3 of 20 evals.
- **METR** — acceleration of AI development / autonomy assessment.
- **Irregular** — cyber: privately developed CTF-style challenges and CyScenarioBench (atomic attack tasks, pivoting).
- **SecureBio** — biological capability evaluation.
- **UK AI Security Institute (UK AISI)** and **US AISI / CAISI** — referenced as external assessors.

## Packaging Note
Single self-contained PDF (160 pp) with a full multi-level table of contents (numbering to 4 levels, e.g. 2.1.1.1), a References/bibliography section, three lettered appendices (A: Evaluation Configurations & Scaffolds / verbatim prompts; B: Confidence Interval Estimates; C: Cyber Evaluation Refusal and Error Rates), and a Change Log. No major section deferred to companion documents — a more monolithic packaging than OpenAI's hub-of-addenda approach.

## Extraction Notes / Gaps
- All facts read directly from the **primary PDF** obtained from ai.meta.com (pdftotext). No reliance on secondary commentary for the structural facts; the abstract was read verbatim. Confidence: high.
- **Validation:** the static-resource URL returns `application/pdf` (HTTP 200); `file` reports PDF 1.7; `pdfinfo` reports 160 pages, LaTeX/pdfTeX origin, CreationDate/ModDate May 26 2026. This is a genuine, plausible-length primary document — not fabricated.
- **Figure/table counts** (57/33) from counting "Figure N"/"Table N" references in the text layer; some chart axis values do not extract cleanly to text.
- **Date consistency** is clean: abstract, change log, and PDF metadata all read May 26, 2026 (no conflicts), unlike the GPT-5 card's title-vs-metadata mismatch.
- **Versioning:** a Change Log exists but is minimal (single May 26 2026 entry noting an Instruction-Hierarchy evaluation-implementation bug fix that left Muse Spark's assessment unchanged while improving third-party model scores).
- **Persuasion** has no standalone eval; treated as near-absent for that lens.
- **Currency:** ~7-week gap between model announcement (Apr 8, 2026) and report publication (May 26, 2026).
