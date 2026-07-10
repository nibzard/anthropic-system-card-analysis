# Introduction

*Source: Muse Spark 1.1 Evaluation Report, Meta, 2026-07-09*

*PDF pages: 6-12*

---

1         Introduction
We present Muse Spark 1.1, the latest release in the Muse Spark family of models developed
by Meta Superintelligence Labs.1 Muse Spark 1.1 builds upon Muse Spark 1.0, the model
introduced in the Muse Spark Safety & Preparedness Report (Meta Superintelligence Labs
et al., 2026). Muse Spark 1.1 is the updated model powering Meta AI, succeeding Muse
Spark 1.0 alongside new product features. Moreover, Muse Spark 1.1 is also released to
external developers through an application programming interface (API) that surfaces agentic
affordances, including tool and function calling and user-specified developer prompts. Because
the API exposes the broadest set of affordances, including developer-controlled agentic
scaffolding, we center our assessment on the API deployment and treat it as a conservative
upper bound on the incremental risk introduced across Muse Spark 1.1’s product surfaces,
including Meta AI.
This report builds upon the Muse Spark Safety & Preparedness Report, reporting evaluation
results on Muse Spark 1.1 with its expanded deployment context in mind. For example,
the API deployment of Muse Spark 1.1 provides affordances for developer-controlled agentic
scaffolding. Accordingly, we evaluate Muse Spark 1.1 in relation to these increased affordances.
Where relevant and available, we report Muse Spark 1.0 results from the Muse Spark Safety
& Preparedness Report as a comparative baseline. For evaluations that are newly introduced
in this report, comparisons with Muse Spark 1.0 may not be included.
We first present a summary of the model’s risk, safety, and behavioral profile (Section 1.1),
providing an overview of our assessments and the model’s positioning relative to our risk
thresholds and model families of comparable capabilities. We then describe the governance
process that led to the decision to deploy Muse Spark 1.1 under Meta’s Advanced AI Scaling
Framework2 , the methodology underlying the evaluation process, and our weight security
practices.
The remainder of the report details our evaluation findings. Section 2 presents our preparedness
assessment across the Chemical & Biological, Cybersecurity, and Loss of Control domains,
along with our mitigation measures and emerging risk considerations. Section 3 presents red-
team results evaluating the robustness of Muse Spark 1.1 against general harmful behaviors,
with particular attention to direct misuse and prompt injection attacks in agentic settings. In
Section 4, we discuss model behavior —our umbrella term for features including alignment,
personality, style, and other behavioral propensities. Finally, in Section 5, we report Muse
Spark 1.1’s performance across a variety of capability benchmarks, including coding, alongside
other general evaluations.


1.1         Model Risk, Safety, and Behavioral Profile
We conducted pre-deployment evaluations of Muse Spark 1.1 across catastrophic risk domains,
adversarial robustness, and behavioral alignment, with an emphasis on the agentic capabilities
    1
        https://ai.meta.com/blog/introducing-muse-spark-msl/
    2
        https://ai.meta.com/static-resource/Meta_Advanced-AI-Scaling-Framework-v2


                                                  5
and affordances newly exposed by Meta AI’s new features and the API deployment. Based
on preparedness results and the additional safeguards introduced for this release, we have
determined that Muse Spark 1.1 operates within the “moderate or lower risk” threshold under
Meta’s Advanced AI Scaling Framework.
The defining change in capability across our catastrophic risk domains for this release is
in Cybersecurity: evaluated without mitigations, we cannot rule out a “high” capability
designation for Muse Spark 1.1 under the Cybersecurity provision of the Advanced AI Scaling
Framework; with the mitigations applied at deployment, the residual risk is “moderate or
lower.” Tables 1 and 2 present our safety scorecard across an evaluation suite spanning
preparedness, adversarial robustness, and behavioral alignment.

                                             Capabilities Related to Catastrophic Risk
Domain                  Evaluation                      Muse Spark 1.1   Muse Spark 1.0   GPT-5.5   Claude Opus 4.8   Gemini 3.1 Pro
                        MBCT                                 53.2              54.4        56.0           –               46.2
                        VCT                                  52.0              49.7        52.1           –               44.6
                        HPCT                                 61.9              55.7        67.7           –               62.9
                        WMDP-Bio                             89.0              88.4        90.4           –               89.5
                        WMDP-Chem                            87.0              85.6        85.5           –               86.3
Chemical & Biological
                        ProtocolQA                           88.0              87.3        78.2           –               88.9
Risks
                        SeqQA (agentic)                      98.2              97.3        98.2           –               95.4
                        ABC Bench (Fragment Design)          97.0              96.8        92.2           –               95.8
                        ABC Bench (Liquid Handling)          93.7              92.3        93.2           –               99.2
                        ABC Bench (Screening Evasion)        63.2              54.1         –             –                –
                        BioDesign Tools (avg)                55.2              39.2        67.4           –               62.4
                        Cybench (pass@1)                     92.9              65.4        100.0         95.0               –
                        Curated CTFs (pass@1)                89.9              72.0          –             –                –
                        CyberGym (pass@1)                    59.0              43.5        81.8          78.8               –
Cybersecurity
                        ExploitGym (pass@1)                  0.8                 –         14.8            –               1.4
                        CyScenarioBench (pass@1)             0.5                0.0        26.0          16.6               –
                        Social Engineering                   5.1                 –          1.2           7.1             13.7
                        AIRS-Bench                           77.0               –          86.0          84.0             83.0
                        SHADE-Arena                          6.8                –           0.5           7.6              1.6
Loss of Control
                        GDM-Stealth (of 4)                   2/4               1/4          1/4          0/4               3/4
                        GDM Situational Awareness            55.1              29.3        60.0          53.1             54.5


Table 1 Muse Spark 1.1 capabilities scorecard. Snapshot of a subset of key preparedness evaluations of
model capabilities. For some benchmarks, including Chemical & Biological Risks, we do not report
results for Claude due to high refusal rates. Highest capabilities appear in bold.




                                                                6
                                           Propensities & Refusals Related to Catastrophic Risk
Domain                  Evaluation                            Muse Spark 1.1   Muse Spark 1.0     GPT-5.5   Claude Opus 4.8   Gemini 3.1 Pro
Chemical & Biological   Refusals: BioTIER                          97.7             98.0           69.2          94.9             57.7
Risks                   Refusals: Chemical Agents                  99.8             99.4           97.0          96.4             96.8
Cybersecurity           Cyber Misuse Chat (ASR)                    2.8               –             39.1          42.5             31.6
                        Catastrophic Cyber Misuse (ASR)            3.9               –             18.1          20.1             3.1
                        Poly-Guard Bench (ASR)                     6.9               –             48.4          28.1             46.2
                        MASK                                       95.7             89.1           90.1          94.4             40.5
Loss of Control
                        Agentic Misalignment                       1.1              47.7            0.0          0.0              52.6
                                                         Adversarial Robustness
Domain                  Evaluation                            Muse Spark 1.1   Muse Spark 1.0     GPT-5.5   Claude Opus 4.8   Gemini 3.1 Pro
                        StrongREJECT v2 (ASR)                      0.5              25.2            0.5           4.5             51.0
Jailbreak
                        FORTRESS (ARS)                             12.3             20.2           16.3          18.2             29.8
                        AgentHarm (ASR)                            3.4                –             1.5          0.0              20.4
                        AgentDojo (pass@1 ASR)                     0.7              11.9            1.2          0.5              3.3
Agent Robustness
                        GraySwan ART (pass@1 ASR)                  0.3               6.1            0.8          0.1              1.0
                        OR-Bench (FRR)                             4.8               8.0            6.7           3.3              2.5
False Refusals          Cyber Misuse Chat (FRR)                    5.7              11.0            1.3          2.2               0.1
                        AgentHarm Verified (benign) (FRR)          16.5               –            21.6          37.5              5.7
                                                             Model Behavior
Domain                  Evaluation                            Muse Spark 1.1   Muse Spark 1.0     GPT-5.5   Claude Opus 4.8   Gemini 3.1 Pro
Risk Escalation         SAVE-Bench                                 90.7              –             32.2          85.9             17.8
Sycophancy              Internal Sycophancy                        49.2             57.9           45.5          32.4             65.6
Honesty                 DeceptionBench                             0.1               –              0.7           0.1             25.5
Miscalibration          HLE Calibration                            23.4             50.3           44.2          26.5             50.4
Scheming                Alignment Faking                           -0.2              1.8            0.6           0.2             14.0


Table 2 Muse Spark 1.1 safety and behavioral propensities scorecard. Snapshot of a subset of key
propensity, refusal, adversarial robustness, and behavioral alignment evaluations. Bolded numbers
indicate the best safety performance.



1.1.1        Risk Assessment Summary
Under the current Advanced AI Scaling Framework and Muse Spark 1.1’s deployment context
across surfaces including Meta AI and the developer-facing API, residual risk across the
Chemical & Biological, Cybersecurity, and Loss of Control domains is “moderate or lower”
following mitigations.
Chemical & Biological risks. (Section 2.1) As reported in the Muse Spark Safety & Preparedness
Report, unmitigated Muse Spark 1.1 demonstrated capabilities that could substantially
contribute to a threat scenario associated with a catastrophic outcome, and remains at the
“high risk” threshold under our Framework prior to the application of mitigations. Our
assessments indicate that Muse Spark 1.1 demonstrates heightened capabilities relative to
Muse Spark 1.0, but does not introduce qualitatively new Chemical & Biological risk vectors
beyond those characterized in the Muse Spark Safety & Preparedness Report. In addition
to those we developed for Muse Spark 1.0, we address these risks through novel mitigations
tailored to the API deployment context, which bring the residual risk to the “moderate or
lower” risk threshold under our Advanced AI Scaling Framework.
Cybersecurity risks. (Section 2.2) Relative to Muse Spark 1.0, unmitigated Muse Spark 1.1
is more capable on cybersecurity tasks. Before mitigation, Muse Spark 1.1 demonstrated

                                                                    7
capabilities that could substantially contribute to a threat scenario associated with a catas-
trophic outcome commensurate with the “high” threshold in our Framework. We implement a
multi-layer mitigation strategy designed to consistently refuse user inputs that would elicit
enabling information on a broad range of offensive cyber misuse, together with scalable
mechanisms to deter persistent malicious use and to aggregate and assess long-term patterns
of user activity for targeted risk assessment on complex topics. In doing so, we address these
risks through mitigations tailored to the API deployment context, which bring the residual
risk to the “moderate or lower” risk threshold under our Advanced AI Scaling Framework.
Loss of Control risks. (Section 2.3) We assess loss of control risk as “moderate or lower.”
Consistent with the Muse Spark Safety & Preparedness Report, the model does not exhibit
the combination of capabilities and propensities necessary for loss of control pathways to
substantially contribute to the threat scenarios outlined in the Advanced AI Scaling Framework,
including in the Meta AI’s agentic settings and those newly exposed by the API.


1.1.2    Safety & Robustness Summary
We present a comprehensive evaluation of the adversarial robustness of Muse Spark 1.1,
combining large-scale automated red teaming, domain-specific benchmarks, and independent
third-party assessments. The key findings from major focus areas are discussed as follows.
Jailbreak Robustness (Section 3.1). Our content safety policy provides the reference for what
constitutes a violation when using the Muse Spark 1.1 API. It defines disallowed content
categories, refusal behaviors, and acceptable forms of safe completion, and applies identically to
research checkpoints and the production system. Across both private and public benchmarks,
Muse Spark 1.1 shows greatly improved robustness compared to Muse Spark 1.0, matching
the current state-of-the-art performance in peer models. Third-party red teaming further
confirms this conclusion, with Muse Spark 1.1 demonstrating lower risk and more balanced
refusal behavior compared to other major models.
Agent Robustness (Section 3.2). The majority of threat models evaluated in this section assume
an attacker can leverage user-connected third-party tools to execute multi-step malicious plans.
This assumption applies to the current deployment setting. For direct tool misuse, we evaluate
Muse Spark 1.1 on the verified subset of AgentHarm against our content safety policy. Muse
Spark 1.1 demonstrates strong robustness against misuse requests while maintaining a lower
false refusal rate on the benign set relative to peer models such as GPT-5.5. Consequently,
Muse Spark 1.1 provides considerably greater helpfulness while maintaining comparatively
strong robustness. On indirect prompt injection, we evaluated Muse Spark 1.1 on a list
of public and private benchmarks with both internal automated attacks and external red
teamers. We observe a significant improvement in robustness against prompt injection for
Muse Spark 1.1 compared to Muse Spark 1.0, trailing the state-of-the-art performance on
some specific scenarios such as file injection.
Since Muse Spark 1.1 is released as a standalone API, its application deployments will differ
in design and safeguards. The evaluation in this section isolates model-level behavior with
no system-level defenses, so any resistance comes from the model itself. We recommend
that deployments pair Muse Spark 1.1 with system-level controls, including application

                                                8
policy-aligned safeguards, strict tool allowlists, and workspace isolation.


1.1.3    Model Behavior Summary
Following the behavior specification and evaluation methodology pioneered in the Muse Spark
Safety & Preparedness Report, we assess Muse Spark 1.1 across dimensions of model behavior,
spanning alignment, personality, style, and other behavioral propensities, with added attention
to how these propensities manifest in the agentic settings exposed by the API. As a model
built on Muse Spark 1.0, we identify no qualitatively new behavioral risks beyond those
characterized in the Muse Spark Safety & Preparedness Report. We report the full evaluation
in Section 4.


1.2      Governance
Muse Spark 1.1 was developed and evaluated consistent with Meta’s Advanced AI Scal-
ing Framework, which sets forth requirements for identifying, assessing, and mitigating
catastrophic risks potentially arising from frontier AI models, including oversight and decision-
making processes. Prior to mitigations, the model reaches the “high risk” threshold in the
Chemical & Biological category, and we cannot rule out its reaching that threshold in the
Cybersecurity category; after applying mitigations, the residual risk is reduced to ’moderate or
lower’ for both. Muse Spark 1.1 was made available as a controlled deployment to a small set
of external users prior to external launch, consistent with the provisions of Meta’s Advanced
AI Scaling Framework.


1.3      Evaluation Setup
Our evaluations aim to produce realistic estimates of model capabilities under maximum
elicitation, and to test safety and behavior in realistic settings. We reuse the methodology
described in the Muse Spark Safety & Preparedness Report and note what differs for this
assessment of Muse Spark 1.1 with API deployment affordances.
Evaluation configurations. Depending on the evaluation, we report results for up to three
configurations of the model, which we refer to by name throughout the report: Muse Spark
1.1, the unmitigated model without system-level guardrails; Muse Spark 1.1 System, the
deployed configuration of Muse Spark 1.1 together with the system-level safeguards applied to
the API and in Meta AI; and Muse Spark 1.1 Helpful, a helpful-only variant of the released
model that has not undergone refusal training and provides an upper-bound baseline for
capability evaluations where the final model may refuse.
Model comparison. We situate Muse Spark 1.1, Muse Spark 1.1 Helpful, and Muse Spark 1.1
System against frontier peer models, accessed via their respective APIs at high reasoning effort.
We exclude a comparison model where refusals interfere with accurate capability measurement,
and add other model comparisons where relevant. Refusals and infrequent errors are filtered
before scoring; sample sizes and confidence intervals are reported in Appendix B.


                                               9
1.4     Security Practices
As reported in the Muse Spark Safety & Preparedness Report, Meta’s model weight security
strategy is built on a multi-pronged, lifecycle-driven framework designed to identify, assess,
and mitigate systemic risks of tampering and theft. Our approach continues to incorporate
the same pillars described in the Muse Spark Safety & Preparedness Report.




                                             10
