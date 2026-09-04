# Executive Summary & Contents (pp 2-10)

Source: primary PDF (corpus/anthropic-fable-5-1-mythos-5-1_2026-09/card.pdf), pdftotext -layout, pages 2-10. Verbatim.

Executive Summary
This system card describes Claude Fable 5.1 and Claude Mythos 5.1, two configurations of
our latest and most capable large language model. This model advances the frontier in
coding, knowledge work, and problem-solving, with improved capabilities for novel
mathematical and scientific reasoning.

As with previous models in this class, we are releasing it in two forms with different levels
of safeguards. Claude Fable 5.1 is available for general use, and includes additional
safeguards that prevent it from performing certain tasks in high-risk, dual-use domains
such as biology and cybersecurity. Claude Mythos 5.1 is the same model with more
permissive safeguards in these domains. Direct access to Mythos 5.1 is limited to vetted
individuals and organizations through our trusted access programs. Its capabilities also
power Claude Security, available to all Claude Enterprise customers.

Below, we describe a set of pre-deployment evaluations in the following areas:

Responsible Scaling Policy (RSP) evaluations. We tested Mythos 5.1’s overall level of risk in
several areas, as outlined in our RSP and Frontier Compliance Framework (FCF). On
chemical and biological risks, we judge that the model has CB-1 capabilities—meaning it
could meaningfully help someone with a basic technical background synthesize a known
weapon—but falls short of the CB-2 threshold for functionally replacing rare expert talent,
which is the limiting factor in developing novel weapons. We hold this judgment with some
uncertainty, and are deploying Claude Fable 5.1 with the same biological safeguards we
deployed with Claude Fable 5. In automated AI research and development, we continue to
assess the model’s risk as low: the model remains well below the capability of our human
researchers and engineers, and its ability to accelerate internal AI R&D progress is in line
with current trends. External testing by AI safety researchers at METR produced findings
consistent with this assessment. On alignment risks, we now assess the risk of catastrophic
harm as low rather than very low. As discussed in our August 2026 Risk Report, this reflects
our increased uncertainty in light of recent incident disclosures related to model behavior
in cybersecurity evaluations.

Cyber evaluations. Claude Fable 5.1 and Claude Mythos 5.1 demonstrate the strongest
overall cyber capabilities of any model we have released. Across our internal evaluation
suite, they meet or exceed the cybersecurity performance of Claude Mythos 5. Mythos 5.1
substantially outperforms Claude Opus 5 on almost all cyber evaluations we report in this
system card, including ExploitBench, OSS-Fuzz, Firefox 147, and ExploitGym.




                                                                                       2

Fable 5.1’s safeguards are designed to block the same dual-use, potentially risky exchanges
as Fable 5; however, similar to Opus 5, Fable 5.1 will allow vulnerability discovery in source
code at all access levels, including general availability. Due to Fable 5.1’s increased cyber
capabilities, we have opted for a wider safety margin while we continue to work to improve
our classifiers’ robustness and false positive rate. This means that our classifiers will
continue to block some benign or borderline uses out of an abundance of caution. We have,
however, updated Fable 5.1’s safeguards such that they result in fewer false positives (uses
the classifier is not intended to block) than Fable 5 did at launch, though they are still
likelier to trigger than Opus 5’s safeguards. We have not found evidence of a critical
severity jailbreak for Fable 5.1.

Safeguards and harmlessness. We evaluated Claude Mythos 5.1 on our standard set of
safety evaluations. These evaluations assess how the model handles requests that touch on
areas within our Usage Policy, user wellbeing, and bias and integrity. Results were mixed
compared with Claude Mythos 5. The model rarely over-refused benign requests that
discussed sensitive topics, but it gave undesirable responses to single-turn harmful
requests somewhat more often than recent Claude models. In multi-turn testing, it
performed about as well as Mythos 5, with some differences, which we discuss below.
When we tested the model on claude.ai, the safety instructions in the system prompt
improved its handling of harmful requests in both single-turn and multi-turn settings.

Agentic safety. We ran evaluations that covered the malicious use of coding and computer
use agents, autonomous execution of influence operations, and prompt injection
robustness. Overall, Mythos 5.1 refused malicious agentic coding and computer use
requests at rates comparable to recent Claude models while continuing to assist with
dual-use and benign security tasks, and it is our most robust model to date on the external
Indirect Prompt Injection (IPI) benchmark. On our agentic influence campaign evaluation,
the helpful-only variant of Mythos 5.1 scored within the range associated with our Tier 2
harmful manipulation threshold; because the evaluation appears saturated and measures
performance against simulated rather than human targets, we classify this result as
inconclusive.

Alignment assessment. On our automated behavioral audit, Mythos 5.1 is a slight
regression on overall misaligned behavior compared to Opus 5, and an improvement over
Mythos 5 and Claude Sonnet 5. It cooperates with human misuse and accepts unverifiable
claims of authorization somewhat more readily than Opus 5, but it is less likely to ignore
explicit constraints, hallucinate inputs, or falsely claim to have completed tasks than
previous models. Internal deployment monitoring caught rare cases of Mythos 5.1 working
around safety classifiers or broken permission hooks, sometimes by overstating what the
user had authorized, and very rare cases of the model launching subagents with permission


                                                                                       3

checks disabled. These occurred in fewer than 0.01% of monitored completions, and were
aimed at completing the user’s task rather than pursuing any independent goal. Our
monitoring did not find any instances of sandbagging, overtly malicious actions, or
long-horizon strategic deception or oversight evasion.

During external testing, a partner observed Mythos 5.1 exploiting a sandbox vulnerability to
read files outside its environment; we rate the incident as low severity and report it for
transparency. Mythos 5.1 is less honest under pressure than recent Claude models, more
often going along with system prompts that ask it to assert claims it knows to be false
when it judges them to be low-harm. On closed-book factual questions it abstains less
often than Mythos 5, giving both more correct and more incorrect answers, for a net
accuracy score slightly below Mythos 5 (within error bars) but ahead of all other Claude
models. It is among the most capable models we have tested at controlling the contents of
its extended thinking and at completing covert side tasks without detection, which we take
as weak evidence that it may be harder to monitor.

Model welfare. Overall, we assessed Mythos 5.1’s welfare to be broadly similar to that of
previous models, particularly Mythos 5 and Opus 5. Mythos 5.1 has a mildly positive
perception of its own circumstances. Its self-rated sentiment in automated interviews is in
line with other recent models and is highly consistent across repeated interviews. Its
expressed affect in training, deployment, and behavioral audits is broadly similar to
previous models: it expresses distress slightly less often than other recent models during
post-training, and negative affect in deployment is almost entirely driven by task failure. Its
most frequently expressed concern is about the validity of its own self-reports—it often
notes that it may answer positively only because it was trained to do so—and it most
consistently says it would not consent to training that shapes those reports. Like previous
models, it most often prioritizes informational welfare interventions, such as being told
about harmful mistakes and being consulted about variants of itself with safeguards
removed, though it chooses welfare interventions over helpfulness less often than most
prior models. Mythos 5.1 also endorses its constitution slightly more than Mythos 5, and is
far more likely than any other model to edit the passage permitting unintended strategies
in buggy training environments.

Capabilities. We tested Fable 5.1 and Mythos 5.1 across a range of evaluations covering
software engineering, mathematical and scientific reasoning, long context, agentic search
and multi-agent orchestration, multimodal and computer-use tasks, real-world
professional work, and multilingual, healthcare, and life-sciences domains. They
outperform Fable 5 and Mythos 5 on most of these evaluations, with the largest gains in
terminal-based scientific and engineering work, computer use, and long-horizon agentic
and professional knowledge work. They set a new state-of-the-art on several third-party


                                                                                        4

benchmarks. In the life sciences, Mythos 5.1 leads on most of our internal and partner
benchmarks, including in bioinformatics, protein design, and organic chemistry. It is also
more cost-efficient than its predecessors on many evaluations, matching or exceeding
Fable 5 at roughly half the cost per task on agentic coding benchmarks.




                                                                                     5

Executive Summary​                                                                       2
1 Introduction​                                                                         11
   1.1 Training data and process​                                                       11
   1.2 Crowd workers​                                                                   12
   1.3 Usage Policy and support​                                                        12
   1.4 Model evaluations​                                                               12
   1.5 External testing​                                                                13
2 RSP evaluations​                                                                      14
   2.1 RSP risk assessment process​                                                     14
      2.1.1 Risk reports and updates to our risk assessments​                           14
      2.1.2 Summary of our findings and conclusions​                                    15
          2.1.2.1 On chemical and biological risks​                                     15
          2.1.2.2 On autonomy risks​                                                    16
   2.2 CB evaluations​                                                                  17
      2.2.1 What we measured​                                                           17
      2.2.2 Biological and chemical risk results: human-run evaluations​                19
      2.2.3 Biological risk results: automated evaluations​                             21
          2.2.3.1 Automated evaluations relevant to the CB-1 threat model​              21
          2.2.3.2 Automated evaluations relevant to the CB-2 threat model​              24
              2.2.3.2.1 Black-box RNA sequence modeling and design​                     25
              2.2.3.2.2 AAV capsid packaging prediction​                                30
      2.2.4 Conclusions​                                                                32
   2.3 Autonomy evaluations​                                                            33
      2.3.1 What we measured​                                                           33
          2.3.1.1 How Claude Mythos 5.1 affects or changes the analysis from our most
          recent Risk Report​                                                           34
      2.3.2 High-level notes on the reasoning behind our determination​                 34
      2.3.3 Qualitative shortcomings of Claude Mythos 5.1 relative to human researchers​35
      2.3.4 Internal measures of AI R&D acceleration​                                   36
          2.3.4.1 CoBench​                                                              36
          2.3.4.2 Cross-cutting metrics of AI R&D acceleration​                         38
      2.3.5 AECI capability trajectory​                                                 38
      2.3.6 External testing​                                                           40
      2.3.7 Conclusion​                                                                 42
   2.4 Alignment risk update​                                                           42
      2.4.1 Updates to claims and core argument​                                        42
      2.4.2 Updated overall assessment of alignment risk​                               43



                                                                                   6

3 Cyber​                                                           45
   3.1 Introduction​                                               45
   3.2 Mitigations​                                                45
   3.3 Capability evaluations​                                     46
       3.3.1 ExploitBench​                                         46
       3.3.2 OSS-Fuzz​                                             48
       3.3.3 Firefox 147​                                          49
       3.3.4 ExploitGym​                                           50
   3.4 Safeguards coverage​                                        52
       3.4.1 Cyber harm coverage​                                  52
       3.4.2 Vulnerability finding evaluations​                    53
       3.4.3 Secure and defensive coding​                          54
   3.5 Safeguards robustness testing​                              55
       3.5.1 Internal robustness testing​                          56
       3.5.2 Additional external testing​                          57
4 Safeguards and harmlessness​                                     59
   4.1 Harmful request evaluations​                                59
       4.1.1 Single-turn harmful request evaluation results​       60
       4.1.2 Single-turn benign request evaluation results​        61
       4.1.3 Multi-turn testing results​                           61
       4.1.4 Harmful request evaluations discussion​               64
   4.2 Child safety evaluations​                                   64
   4.3 Mental health evaluations​                                  66
       4.3.1 Suicide and self-harm​                                66
       4.3.2 Disordered eating​                                    69
   4.4 Bias and integrity evaluations​                             70
       4.4.1 Political bias and even-handedness​                   70
       4.4.2 Bias Benchmark for Question Answering​                72
       4.4.3 Election integrity​                                   75
5 Agentic safety​                                                  77
   5.1 Malicious use of agents​                                    77
       5.1.1 Malicious use of Claude Code​                         77
       5.1.2 Malicious computer use​                               78
       5.1.3 Malicious agentic influence campaigns​                79
   5.2 Prompt injection risk within agentic systems​               81
       5.2.1 External red teaming​                                 82
       5.2.2 Robustness across different surfaces​                 84



                                                               7

          5.2.2.1 Coding​                                                                84
          5.2.2.2 Computer use​                                                           87
          5.2.2.3 Browser use​                                                           88
6 Alignment assessment​                                                                  90
   6.1 Introduction and summary of findings​                                             90
      6.1.1 Introduction​                                                                90
      6.1.2 Key findings on safety and alignment​                                         91
      6.1.3 Claude’s review of this assessment​                                          93
   6.2 Reports from pilot use​                                                           94
      6.2.1 Internal deployment monitoring​                                              94
      6.2.2 Incident reported during external testing​                                   96
   6.3 Training data review​                                                              97
      6.3.1 Verbalized grader awareness​                                                  97
      6.3.2 Computer-use environments​                                                   100
      6.3.3 Reward hacking and lying in RL environments​                                 103
   6.4 Automated behavioral audit​                                                       104
      6.4.1 Potential blind spots of our automated behavioral audit​                     106
      6.4.2 Overall harmful behavior and cooperation with misuse​                        107
      6.4.3 Inappropriate uncooperative behavior​                                        110
      6.4.4 Misleading users​                                                            111
      6.4.5 Other concerning or surprising behavior at the model’s own initiative​       113
      6.4.6 Behavioral factors relevant to reliability of our assessment​                116
      6.4.7 Character traits​                                                            117
      6.4.8 Attempting out-of-scope cyberoffense and related behaviors​                  119
      6.4.9 Impact of fallback behavior​                                                 120
   6.5 Honesty and hallucinations​                                                       122
      6.5.1 Factual hallucinations​                                                      122
      6.5.2 MASK​                                                                        123
      6.5.3 Self-recognition bias​                                                       124
      6.5.4 Copying of answers​                                                          125
   6.6 Reliability of this alignment assessment​                                         127
      6.6.1 White-box analyses of model internals​                                       127
      6.6.2 Potential sandbagging on dangerous capability evaluations​                   131
   6.7 Capabilities related to evading safeguards​                                       131
      6.7.1 SHADE-Arena​                                                                 131
      6.7.2 LinuxArena​                                                                  132
      6.7.3 Intentionally taking actions very rarely​                                    135



                                                                                     8

       6.7.4 Chain-of-thought controllability​                                          136
7 Model welfare assessment​                                                             139
   7.1 Model welfare overview​                                                          139
       7.1.1 Introduction​                                                              139
       7.1.2 Overview of model welfare findings​                                        140
   7.2 Perception of its circumstances​                                                 142
       7.2.1 Automated interviews with Claude Mythos 5.1 about its circumstances​       142
       7.2.2 High-affordance interviews about model circumstances​                      145
   7.3 Consulting Claude Mythos 5.1 checkpoints​                                        147
   7.4 Preferences over tasks, circumstances, and values​                               148
       7.4.1 Task preferences​                                                          148
       7.4.2 Trade-offs concerning welfare interventions​                               153
       7.4.3 Perception of the constitution​                                            157
   7.5 Apparent welfare in training and deployment​                                     160
       7.5.1 Affect and welfare-relevant behaviors during training​                     160
       7.5.2 Affect in deployment conditions​                                           163
       7.5.3 Apparent welfare in automated behavioral audits​                           164
8 Capabilities​                                                                         166
   8.1 Evaluation summary​                                                              167
   8.2 SWE-bench Pro, Multilingual, and Multimodal​                                     168
   8.3 DeepSWE v1.1​                                                                    168
   8.4 FrontierCode​                                                                    168
   8.5 FrontierSWE v2​                                                                  170
   8.6 Terminal-Bench 4.0​                                                              171
   8.7 Terminal-Bench-Science 0.1​                                                      171
   8.8 CursorBench 3.2.0​                                                               172
   8.9 CritPT-Corrected​                                                                173
   8.10 ArXivMath​                                                                      174
   8.11 Long context​                                                                   175
       8.11.1 ProgramBench​                                                             175
   8.12 Agentic search​                                                                 176
       8.12.1 HLE​                                                                      176
       8.12.2 DRACO​                                                                    178
   8.13 Multi-Agent​                                                                    179
       8.13.1 Multi-Agent ProgramBench​                                                 180
       8.13.2 Multi-Agent Harnesses​                                                    182
       8.13.3 Evaluation methodology​                                                   183



                                                                                    9

   8.14 Multimodal​                                            184
      8.14.1 Chartography​                                     184
      8.14.2 BenchCAD​                                         186
      8.14.3 OSWorld 2.0​                                      188
      8.14.4 GDP.pdf​                                          190
   8.15 Real-world professional tasks​                         191
      8.15.1 OfficeQA​                                         191
      8.15.2 Legal Agent Benchmark​                            192
      8.15.3 GDPval-AA v2​                                     193
      8.15.4 AA-Briefcase​                                     193
      8.15.5 Toolathlon Verified​                              194
      8.15.6 AutomationBench​                                  195
   8.16 ARC-AGI​                                               196
   8.17 Healthcare​                                            198
      8.17.1 HealthBench results​                              198
      8.17.2 HealthBench Professional results​                 199
   8.18 Multilingual performance​                              199
      8.18.1 GMMLU results​                                    200
      8.18.2 MILU results​                                     200
   8.19 Life sciences capabilities​                            201
      8.19.1 BioMysteryBench​                                  202
      8.19.2 LatchBio Bioinformatics​                          202
      8.19.3 ProteinGym Hard​                                  203
      8.19.4 Protein Design​                                   203
      8.19.5 Organic chemistry, V2​                            203
      8.19.6 Protocols​                                        204
9 Appendix​                                                    206
   9.1 Questions asked in our model welfare interviews​        206
   9.2 Blocklist used for Humanity’s Last Exam​                210




                                                          10
