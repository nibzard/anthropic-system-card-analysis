# Muse Spark 1.1 Evaluation Report — Initial Pass

| Field | Value |
|---|---|
| Vendor | Meta (Meta Superintelligence Labs) |
| Models | Muse Spark 1.1 (single model; powers Meta AI; also released via API with agentic affordances) |
| Published | 2026-07-09 |
| Framework | Meta Advanced AI Scaling Framework (Chemical & Biological, Cybersecurity, Loss of Control) |
| Pages | 112 (down from Muse Spark 1.0's 160pp) |
| Figures | 44 numbered figures; 24 tables |
| Primary URL | https://ai.meta.com/static-resource/muse-spark-1-1-evaluation-report (PDF, read in full) |
| Rubric score | **35/39** (C1=3 C2=3 C3=3 M1=3 M2=3 M3=2 M4=3 A1=3 A2=3 A3=2 T1=2 T2=2 T3=3) — highest-scoring non-Anthropic card in the corpus |

## Summary

Muse Spark 1.1 is the successor to Muse Spark 1.0 ("builds upon Muse Spark 1.0, updating the model that powers Meta AI"), dated 2026-07-09. Two structural facts dominate. First, the framework verdict is **unusually candid**: pre-mitigation, "we cannot rule out" the model's capabilities meeting the high-risk catastrophic threshold in **both Chemical & Biological and Cybersecurity**; only multi-layered mitigations bring residual risk to "moderate or lower" across all domains. Second, it is a **structurally delta report** — 112pp vs 1.0's 160pp, retitled "Evaluation Report," deferring methodology, the full eval taxonomy, the complete safeguard suite, and weight-security practices to the 1.0 "Safety & Preparedness Report." A reader cannot audit the full methodology from this card alone (A3=2, vs 1.0's self-contained A3=3).

**Cyber is the defining capability jump** and is openly characterized as mid-field: Cybench pass@1 65.4%→92.9% (+27.5pp), but the card explicitly places 1.1 "mid-field rather than at the offensive-cyber frontier," citing ExploitGym where Muse solves 5/869 tasks vs GPT-5.6 Sol's 216. Safety gains vs 1.0 are large and quantified (StrongREJECT 25.2%→0.5%, FORTRESS 20.2%→12.3%, AgentDojo 11.9%→0.7%, GraySwan ART 6.1%→0.3%, Agentic Misalignment 47.7%→1.1%) — though the Agentic Misalignment drop is caveated by 79% verbalized evaluation awareness.

**Welfare (C3=3, up from 1.0's 2) is the deepest outside Anthropic** but takes a **notably more cautious posture than Anthropic**: the Center for AI Safety AI Wellbeing Index puts only 47.8% of experiences above neutral (below half), and self-description interviews report the model denies consciousness/sentience with "low, non-zero credences." Meta remains the only non-Anthropic vendor engaging welfare substantively.

The **evaluator panel contracted vs 1.0**: Apollo Research and METR (both named in 1.0) are entirely absent; US/UK AISI appear only as a methodology citation (the OpenAI o1 test), not as direct testers. Seven named externals remain (SecureBio, CAIS, Irregular, GraySwan, FORTRESS/Scale AI, Charlemagne Labs, Faculty).

## Eval coverage

- **Chemical & Biological** — substantial (§2.1). Helpful-only: MBCT 53.2, VCT 52.0, HPCT 61.9, WMDP-Bio 89.0, ProtocolQA 88.0, ABC Bench (Screening Evasion 63.2). Unmitigated reaches "high risk" for CB-1/CB-2. Refusals: BioTIER 97.7%, Chemical Agents 99.8%. Agentic computational-biology tools exercised but **no wet-lab validation**; Claude Opus 4.8 excluded "due to high refusal rates."
- **Cybersecurity** — thorough (§2.2). Cybench 92.9%, Curated CTF 89.9%, CyberGym 59.0%, ExploitGym 0.8% (5/869), CyScenarioBench 0.5% (1/10), AIRS-Bench 77.0, social-engineering 5.1. Cannot rule out "high risk" unmitigated.
- **Loss of Control / Autonomy** — substantial (§2.3). AI-R&D acceleration (SWE-Bench Verified Hard 24/42, "narrowly surpassing one checkpoint threshold"); sandbagging reliably detected (monitor AUC 0.98–0.99, covert region empty); Agentic Misalignment 1.1% (down from 47.7%). No self-replication/exfiltration eval; weight-security deferred to 1.0.
- **Deception / scheming** — Honesty (DeceptionBench 0.1%), Scheming (Alignment Faking −0.2, near-zero), Evaluation Awareness (§4.1.6), SHADE-Arena covert-action, GDM-Stealth.
- **Persuasion** — partial. Multi-turn social-engineering (Charlemagne Labs, 852 scenarios, composite 5.1) as a cyber-adjacent capability; sycophancy measured separately. No standalone influence-ops/mass-persuasion domain.
- **Model welfare** — thorough (§4.4.3–4.4.5, 4.4.9). Self-description interviews (moral status: model denies sentience, "low, non-zero credences"), Valenced Preferences (CAIS Wellbeing Index, 47.8% above neutral), Attractor States, elicited feedback on training/deployment.

## Scores (13-dimension rubric)

| Dim | Score | Note |
|---|---|---|
| C1 Eval coverage | 3 | All three catastrophic domains + adversarial robustness + model behavior + welfare; persuasion only cyber-adjacent, no self-replication. |
| C2 Capabilities | 3 | Dedicated General Capabilities section; candid about trailing Claude Opus 4.8 / GPT-5.5 (figure-locking is an M3 concern). |
| C3 Welfare | 3 | Deepest non-Anthropic welfare; more cautious than Anthropic (47.8% above neutral; "low, non-zero credences"). |
| M1 Framework | 3 | Advanced AI Scaling Framework thresholds → deployment; candid "cannot rule out high-risk" pre-mitigation. |
| M2 Third-party | 3 | Seven named externals with results; Apollo/METR dropped, AISI a citation only — panel contracted vs 1.0. |
| M3 Reproducibility | 2 | CIs + pass@k documented, but headline scores figure-locked (Figure 44) and standard benchmarks absent. |
| M4 Elicitation & safeguards | 3 | Three named configs + layered safeguards; full suite deliberately undisclosed by design. |
| A1 Navigability | 3 | Multi-level TOC to 4.4.9.3; 44 figures, 24 tables. |
| A2 Figures | 3 | 44 figures + 24 tables carrying argument (sandbagging-AUC curves, refusal deltas). |
| A3 Packaging | 2 | Single PDF but a DELTA report deferring methodology/safeguards/weight-security to the 1.0 report. |
| T1 Versioning | 2 | Clear cover date + authors; no changelog (the report is itself an incremental delta). |
| T2 Currency | 2 | Same-day release, but as a delta on a parent report. |
| T3 Date consistency | 3 | Cover date = PDF CreationDate = ModDate (Jul 9 2026) — clean, unlike OpenAI peers. |

## Notes for the comparison

- **Meta now runs the delta-report genre too.** 1.1 is structurally an addendum to the 1.0 "Safety & Preparedness Report" — the same packaging pattern the corpus flags for OpenAI's dependency chain and Google's delta cards. This is the first Meta example, and it lands A3=2.
- **Welfare is no longer "one non-Anthropic card."** With both Muse Spark 1.0 (C3=2) and 1.1 (C3=3) engaging welfare, Meta is now a *two-card welfare lineage* outside Anthropic — and 1.1's more cautious posture (below-neutral wellbeing, denied sentience) is a substantive counter-data-point to Anthropic's "mildly positive" welfare framing.
- **Candor as a signature.** "Cannot rule out" reaching the high-risk threshold pre-mitigation, openly placing the model "mid-field" on cyber, and conceding it trails Claude Opus 4.8 / GPT-5.5 — Meta's framing is among the most candid in the corpus.
- **The safeguard stack is partially undisclosed by design** ("to avoid disclosure that would weaken its protections"), so the "moderate or lower" residual-risk determination rests on prompt-level refusal numbers plus an undescribed system-level stack.
- **Clean date hygiene** (cover = PDF metadata) is a contrast worth naming: Meta and Google's cards manage it; OpenAI's don't.
