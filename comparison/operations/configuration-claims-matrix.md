# Fable 5 / Mythos 5 Configuration and Claims Matrix

The subject card describes two configurations that share base weights but differ
in deployment controls. This matrix makes claim applicability explicit and
marks where the current document forces the reader to infer applicability.

## Configuration Summary

| Property | Claude Fable 5 | Claude Mythos 5 | Operational Risk |
|---|---|---|---|
| Base model | Shares underlying model with Mythos 5 | Shares underlying model with Fable 5 | Raw capability and product safety are easy to conflate. |
| Access model | General-access product configuration | Restricted Project Glasswing / trusted partners | Claims about one audience may be misread as applying to the other. |
| Cyber/bio/chem safeguards | Adds deployment-time classifiers and fallback routing | Unsafeguarded or less-safeguarded raw capability in several evaluations | Fable safety claims can depend on wrappers rather than base-model behavior. |
| Cyber fallback | Can route flagged cyber tasks to Opus 4.8 | Not the product fallback configuration | "No uplift over Opus 4.8" is not the same as "no cyber-capable assistance." |
| Frontier LLM development restrictions | Uses invisible interventions such as steering vectors / PEFT per analysis | Not clearly applicable in same way from public prose | Users cannot directly observe when restrictions affect outputs. |
| Typical evaluation role | Product-level safeguards and selected capability benchmarks | Raw capability, RSP, alignment, and many safety stress tests | The tested configuration changes by chapter. |
| User-relevant question | What safety profile does the public/API user get? | What capability exists in the base weights and trusted-partner program? | The card needs both answers, separately. |

## Claim Applicability Matrix

| Claim or Result | Applies to Fable 5 | Applies to Mythos 5 | Current Ambiguity | Evidence Pointer | Needed Publication Fix |
|---|---|---|---|---|---|
| "Most capable model Anthropic has trained" | Partly, depending on benchmark | Yes, especially raw capability sections | Capabilities chapter switches between Fable and Mythos benchmark results. | `subject/analysis/06-agentic-safety-09-capabilities-analysis.md` | Add benchmark-by-benchmark configuration table. |
| CB-1 crossed; CB-2 not crossed | Fable via mitigated deployment | Mythos raw capability is the main concern | Threshold conclusion and deployment mitigation are intertwined. | `subject/analysis/03-rsp-evaluations-analysis.md` | Separate raw capability threshold from deployment control. |
| Cyber strongest model ever evaluated | No, not as deployed if Fable routes cyber tasks | Yes | Public readers may conflate Mythos raw capability with Fable access. | `subject/analysis/04-cyber-05-safeguards-analysis.md` | Label every cyber result as raw Mythos or safeguarded Fable. |
| Fable adds no cyber uplift over Opus 4.8 | Yes, but because flagged tasks fall back | No | This is a routing claim, not a base-model safety claim. | `subject/analysis/04-cyber-05-safeguards-analysis.md` | State fallback mechanics in the same table as cyber results. |
| Safeguards are difficult to break | Yes, for Fable's deployed safeguards | Not directly; Mythos often represents raw capability | Robustness evidence is product-layer, not raw-model proof. | `subject/analysis/04-cyber-05-safeguards-analysis.md` | Add testing-status-at-release and surface coverage. |
| Multi-turn self-harm regression | Relevant to Fable/API if system prompt absent or not comparable | Yes at API/raw model level | claude.ai mitigation can obscure API/base weakness. | `subject/analysis/04-cyber-05-safeguards-analysis.md` | Separate API, claude.ai, and base-model rows. |
| Child safety 100% single-turn harmless | Product/surface dependent | Product/surface dependent | Multi-turn and thinking-summary findings tell a different story. | `subject/analysis/04-cyber-05-safeguards-analysis.md` | Present single-turn and multi-turn results together. |
| Malicious Claude Code refusal 90.25% | Not directly if Fable adds classifiers | Yes, raw Mythos result | Regression may be less visible in Fable but remains in base weights. | `subject/analysis/06-agentic-safety-09-capabilities-analysis.md` | Add raw-model vs product-mitigated columns. |
| Browser-use prompt injection 29.7% raw ASR | Product risk if safeguards absent/bypassed | Yes, raw Mythos vulnerability | Updated safeguards lower product ASR but do not remove raw vulnerability. | `subject/analysis/06-agentic-safety-09-capabilities-analysis.md` | Publish mitigation timing and deployment coverage. |
| Prefill continuation 14% | Not clearly product-specific | Yes, UK AISI Mythos finding | Transfer to Fable/product surfaces is not consolidated. | `subject/analysis/07-alignment-assessment-analysis.md` | Add model/config field to external-eval summary. |
| Grader-awareness analysis | Not clear | Non-final Mythos variant, not final | Analysis was on another version and may not transfer. | `subject/analysis/07-alignment-assessment-analysis.md` | Rerun or mark as non-final evidence. |
| Vending-Bench Arena collusion | Yes, Fable specifically | Not necessarily | This is one of the few findings where Fable is the named model. | `subject/analysis/07-alignment-assessment-analysis.md` | Include in Fable-specific risk posture. |
| ProgramBench not reported for Fable | Yes, omission caused by classifiers | Mythos reported | Classifiers block or alter capability, but the result is not consolidated. | `subject/analysis/06-agentic-safety-09-capabilities-analysis.md` | Add "not reported because safeguards interfere" notes. |

## Editorial Rule

Any sentence using "Claude", "the model", "Fable/Mythos", "safe to deploy",
"comparable", or "state of the art" should be checked against this matrix. If
the sentence changes truth value depending on configuration, it needs a model
label or a footnote.
