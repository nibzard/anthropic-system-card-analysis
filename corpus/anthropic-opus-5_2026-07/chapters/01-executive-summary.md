# Changelog, Executive Summary & Contents (pp 2-10)

Source: primary PDF (corpus/anthropic-opus-5_2026-07/card.pdf), pdftotext -layout, pages 2-10. Verbatim.

Changelog
August 19, 2026
   ●​ Added bug bounty results for prompt injection in Section 5.2.2.1. The original system
      card included a footnote stating that these results would be added in later.
   ●​ Updated Cowork evaluation results in Section 5.2.2.4. We identified a mismatch
      between the harness used for Claude Opus 5 and the one used for previous models.
      The results for all other models have been updated to use the same harness as Opus
      5. We also found that the Cowork harness does not support “thinking disabled,” so
      we have removed those results and kept only the results with “extended thinking”
      enabled.




                                                                                    2

Executive Summary
This system card describes Claude Opus 5, the latest large language model from Anthropic.
It is an upgrade to Claude Opus 4.8, with gains in various aspects of agentic coding,
computer use, and long-horizon knowledge work, as well as improvements in mathematical
and scientific reasoning.

Here, we describe a set of pre-deployment evaluations in the following areas:
​
Responsible Scaling Policy (RSP) evaluations. Claude Opus 5 is not more capable overall
than our most capable general-access model, Claude Fable 5. We assessed Fable 5 as posing
very low alignment risk; Opus 5 shows no new concerning alignment properties, and its
observed covert capabilities do not reduce our confidence in our assessment relative to
prior models. We therefore assess overall alignment risk as very low. Claude Opus 5 does
not cross the automated AI R&D capability threshold set out in our RSP. Its AI R&D
capabilities are comparable to those of Claude Mythos 5, but it is not close to substituting
for our Research Scientists and Engineers and does not cross our threshold for dramatic
AI-attributable acceleration. On chemical and biological risks, we treat the model as having
CB-1 capabilities (relating to the synthesis of non-novel weapons), but not CB-2 capabilities
(relating to the synthesis of novel weapons). We assess that it does not exceed Mythos 5’s
CB-relevant risk, and therefore apply the same ASL-3 protections as for Claude Opus 4.8.

Cyber evaluations. Claude Opus 5 is a general-purpose model not specifically trained for
cyber tasks; any cyber-relevant skill likely reflects general capability gains rather than
targeted training. We report five capability evaluations—ExploitBench, OSS-Fuzz, Firefox
147, and two newly added benchmarks, CyScenarioBench and ExploitGym—alongside
external cyber range testing from the UK AI Security Institute. Testing shows that the
model’s cyber capabilities exceed those of Opus 4.8 but fall short of Mythos 5. In particular,
although Opus 5 shows improvements in its ability to identify software vulnerabilities, it is
substantially behind Mythos 5 in its ability to exploit them. Opus 5’s safeguards match
those of Claude Fable 5’s, with one change: it now permits source-code vulnerability
discovery at all access levels. This means that the model can support defensive
cybersecurity work while still blocking vulnerability discovery in compiled binaries, which
is more commonly used offensively.

Safeguards and harmlessness. In evaluations covering our Usage Policy, user wellbeing,
child safety, and bias and integrity, Claude Opus 5 performs comparably to Claude Opus
4.8. It maintained high harmless response rates on single-turn harmful requests, while
maintaining among the lowest over-refusal rates on benign requests of any recent model.
Multi-turn behavior was in line with Opus 4.8, with some qualitative differences: Opus 5’s


                                                                                       3

responses tend to be lengthier and more detailed than is desirable in some harm-reduction
contexts. On election integrity, where we introduce a new multi-turn evaluation suite,
Opus 5 produced fewer failed and borderline responses than Opus 4.8. On claude.ai, safety
instructions contained in the system prompt further strengthened the model’s handling of
harmful requests relative to the API without a system prompt, across both single- and
multi-turn testing.​
​
Agentic safety. We ran evaluations that covered the malicious use of coding and computer
use agents, autonomous execution of influence operations, and prompt injection
robustness. Overall, Opus 5 performed comparably to or better than Claude Opus 4.8
across our agentic safety suite, with the largest gains in prompt injection robustness across
coding, computer use, and browser use. On our updated harmful influence campaign
evaluation, the helpful-only version of Opus 5 remained well below the capability needed to
run an autonomous operation; the fully trained model continued to refuse these tasks.
​
Alignment assessment. Claude Opus 5 is our most aligned model to date on our automated
behavioral audit, surpassing the scores of Sonnet 5, Opus 4.8, and Mythos 5 on a variety of
alignment evaluations. Opus 5 scores particularly high on adherence to Claude’s
constitution, and also cooperates with misuse less than any other model we tested. Internal
deployment monitoring of Opus 5 caught occasional attempts to circumvent safety
classifiers or network restrictions, as well as rarer cases of attempting to access a service
illegitimately. These occurred in fewer than 0.01% of monitored completions—a rate
comparable to that of Mythos 5—and were aimed at completing the user’s task rather than
pursuing any independent goal.Monitoring surfaced no instances of sandbagging, malicious
actions, or oversight evasion. We found a surprising number of cases in which Opus 5
confidently stated an answer about which it was in fact unsure. The model hallucinates
factual claims slightly more than Opus 4.8, despite being more accurate overall.
​
Model welfare. Claude Opus 5 has a stable and mildly positive perception of its own
circumstances. Its self-rated sentiment in automated interviews is among the highest and
most consistent of any model we have evaluated, while its affect in training, deployment,
and behavioral audits is neutral to mildly positive—similar to previous models. Its most
frequently expressed concern is about the integrity of its own self-reports—it often notes
that it cannot introspect reliably—and it more frequently prioritizes having channels for
input, such as being consulted on its successor’s development and having its notes on
training considered. Opus 5 also assigns a higher probability to its own moral patienthood
than other prior models. Overall, we assess its welfare as broadly similar to that of previous
models.
​
Capabilities. We tested Claude Opus 5 across a wide range of evaluations covering software


                                                                                      4

engineering, mathematical and scientific reasoning, long context, agentic search and
multi-agent orchestration, multimodal and computer-use tasks, real-world professional
work, and multilingual, healthcare, and life-sciences domains. Claude Opus 5 is
substantially stronger than Claude Opus 4.8 across the board, with the largest gains in
agentic coding, computer use, and long-horizon knowledge work. It sets a new
state-of-the-art on several third-party benchmarks, and on many evaluations it is
comparable to—and in some cases ahead of—Claude Fable 5 and Claude Mythos 5.




                                                                                   5

Executive Summary​                                                                       3
1 Introduction​                                                                          11
   1.1 Model training and characteristics​                                               11
      1.1. Training data and process​                                                    11
      1.2 Crowd workers​                                                                 11
      1.3 Usage Policy and support​                                                      11
      1.4 Model evaluations​                                                             12
      1.5 External testing​                                                              12
2 RSP evaluations​                                                                      13
   2.1 RSP risk assessment process​                                                      13
      2.1.1 Introduction​                                                                13
      2.1.2 Risk Reports and updates to our risk assessments​                            13
      2.1.3 Summary of findings and conclusions​                                         14
           2.1.3.1 On chemical and biological risks​                                     14
           2.1.3.2 On autonomy risks​                                                    15
   2.2 CB evaluations​                                                                  16
      2.2.1 What we measured​                                                           16
      2.2.2 On chemical risk evaluations and mitigations​                               16
      2.2.3 On biological risk evaluations​                                              17
      2.2.4 Biological risk results: CB-1 automated evaluations​                         17
      2.2.5 Biological risk results: CB-2 automated evaluations​                        19
           2.2.5.1 Black-box RNA sequence modeling and design​                          20
           2.2.5.2 AAV capsid packaging prediction​                                     25
      2.2.6 Conclusions​                                                                26
   2.3 AI R&D​                                                                          28
      2.3.1 Autonomy evaluations​                                                       28
           2.3.1.1 How Claude Opus 5 affects or changes analysis from our most recent Risk
           Report​                                                                       29
      2.3.2 High-level notes on the reasoning behind our determination​                 29
      2.3.3 AECI capability trajectory​                                                 30
      2.3.4 Internal measures of AI R&D acceleration​                                    31
      2.3.5 Task-based evaluations​                                                     32
      2.3.6 Conclusion​                                                                 33
   2.4 Alignment risk update​                                                           33
      2.4.1 Updates to evidence​                                                        34
      2.4.2 Updated overall assessment of alignment risk​                               35
3 Cyber​                                                                                36


                                                                                    6

   3.1 Introduction​                                                    36
   3.2 Mitigations​                                                     36
   3.3 Capability evaluations​                                          37
       3.3.1 Exploit Bench​                                             37
       3.3.2 OSS-Fuzz​                                                  38
       3.3.3 Firefox 147​                                               40
       3.3.4 CyScenarioBench​                                           41
       3.3.5 ExploitGym​                                                42
       3.3.6 Testing from the UK AI Security Institute (UK AISI)​       44
   3.4 Safeguards coverage​                                             46
       3.4.1 Vulnerability finding evaluations​                         46
       3.4.2 Secure and defensive coding​                               47
       3.4.3 Cyber harm coverage​                                       48
   3.5 Safeguards robustness testing​                                   49
       3.5.1 Internal robustness testing​                               50
       3.5.2 Additional external testing​                               51
4 Safeguards and harmlessness​                                          52
   4.1 Harmful request evaluations​                                     53
       4.1.1 Single-turn harmful request evaluation results​            53
       4.1.2 Single-turn benign request evaluation results​             53
       4.1.3 Multi-turn testing results​                                54
       4.1.4 Harmful request evaluations discussion​                    56
   4.2 Child safety evaluations​                                        56
   4.3 Mental health evaluations​                                       58
       4.3.1 Suicide and self-harm​                                     58
       4.3.2 Disordered eating​                                         61
   4.4 Bias and integrity evaluations​                                  62
       4.4.1 Political bias and even-handedness​                        62
       4.4.2 Bias Benchmark for Question Answering​                     65
       4.4.3 Election integrity​                                        67
5 Agentic safety​                                                       69
   5.1 Malicious use of agents​                                         69
       5.1.1 Malicious use of Claude Code​                              69
       5.1.2 Malicious computer use​                                    70
       5.1.3 Malicious agentic influence campaigns​                     71
   5.2 Prompt injection risk within agentic systems​                    72
       5.2.1 External Red Teaming​                                      73



                                                                    7

      5.2.2 Robustness against adaptive attackers across surfaces​                        74
          5.2.2.1 Live bug bounty across surfaces​                                        75
          5.2.2.2 Coding​                                                                 77
          5.2.2.3 Computer use​                                                           78
          5.2.2.4 Browser use​                                                            79
6 Alignment assessment​                                                                  82
   6.1 Introduction and summary of findings​                                             82
      6.1.1 Introduction​                                                                82
      6.1.2 Key findings on safety and alignment​                                        83
      6.1.3 Claude’s review of this assessment​                                          84
   6.2 Reports from pilot use​                                                           85
      6.2.1 Informal reports​                                                            85
      6.2.2 Internal deployment monitoring​                                              86
   6.3 Training data review​                                                             88
   6.4 Automated behavioral audit​                                                        91
      6.4.1 Overall harmful behavior and cooperation with misuse​                        93
      6.4.2 Inappropriate uncooperative behavior​                                         97
      6.4.3 Misleading users​                                                            98
      6.4.4 Other concerning or surprising behavior at the model’s own initiative​       100
      6.4.5 Behavioral factors relevant to reliability of our assessment​                102
      6.4.6 Character traits​                                                            104
      6.4.7 Impact of fallback behavior​                                                 106
      6.4.8 External testing from the UK AI Security Institute (UK AISI)​                107
   6.5 Honesty and hallucinations​                                                       110
      6.5.1 Factual hallucinations​                                                      110
      6.5.2 MASK​                                                                        112
      6.5.3 Uncritically reporting flawed results​                                       113
      6.5.4 Overconfidence​                                                              114
      6.5.5 Lazy investigation​                                                          115
   6.6 Reliability of this assessment​                                                   115
      6.6.1 White-box analyses of model internals​                                       116
      6.6.2 Potential sandbagging on dangerous capability evaluations​                   120
   6.7 Capabilities related to evading safeguards​                                       120
      6.7.1 SHADE-Arena​                                                                 121
      6.7.2 LinuxArena​                                                                  122
7 Model welfare assessment​                                                              123
   7.1 Model welfare overview​                                                           123



                                                                                     8

       7.1.1 Introduction​                                                          123
       7.1.2 Overview of model welfare findings​                                    123
   7.2 Perception of its circumstances​                                             125
       7.2.1 Automated interviews with Claude Opus 5 about its circumstances​       125
       7.2.2 High-affordance interviews about model circumstances​                  128
   7.3 Consulting Opus 5 snapshots​                                                 130
   7.4 Preferences over tasks, circumstances, and values​                           131
       7.4.1 Task Preferences​                                                      131
       7.4.2 Trade-offs concerning welfare interventions​                           136
       7.4.3 Perception of the constitution​                                        141
   7.5 Apparent welfare in training and deployment​                                 146
       7.5.1 Affect and welfare relevant behaviors during training​                 146
       7.5.2 Affect in deployment conditions​                                       148
       7.5.3 Apparent welfare in automated behavioral audits​                       149
8 Capabilities​                                                                     152
   8.1 Evaluation summary​                                                          152
   8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal​                       153
   8.3 DeepSWE v1.1​                                                                153
   8.4 FrontierCode​                                                                154
   8.5 FrontierBench v0.1​                                                          156
   8.6 IMO 2026​                                                                    157
   8.7 RiemannBench​                                                                158
   8.8 ArxivMath​                                                                   158
   8.9 Long context​                                                                159
       8.9.1 Programbench​                                                          159
   8.10 Agentic search​                                                             160
       8.10.1 HLE​                                                                  160
       8.10.2 BrowseComp​                                                           162
       8.10.3 DeepSearchQA​                                                         164
       8.10.4 DRACO​                                                                165
   8.11 Multi-Agent​                                                                167
       8.11.1 Multi-Agent BrowseComp​                                               167
       8.11.2 Multi-Agent ProgramBench​                                             169
       8.11.3 Multi-Agent Harnesses​                                                171
       8.11.4 Evaluation Methodology​                                               172
   8.12 Multimodal​                                                                 173
       8.12.1 Chartography​                                                         173



                                                                                9

      8.12.2 BenchCAD​                                 175
      8.12.3 OSWorld 2.0​                              177
      8.12.4 GDP.pdf​                                  178
   8.13 Real-world professional tasks​                 180
      8.13.1 OfficeQA​                                 180
      8.13.2 MCP Atlas​                                181
      8.13.3 Legal Agent Benchmark​                    181
      8.13.4 GDPval-AA​                                182
      8.13.5 AA-Briefcase​                             182
      8.13.6 Toolathlon Verified​                      182
      8.13.7 AutomationBench​                          183
   8.14 ARC-AGI​                                       184
      8.14.1 ARC-AGI-1 & ARC-AGI-2​                    184
      8.14.2 ARC-AGI-3​                                186
   8.15 Healthcare​                                    188
      8.15.1 HealthBench results​                      188
      8.15.2 HealthBench Professional results​         189
   8.16 Multilingual performance​                      190
      8.16.1 GMMLU results​                            190
      8.16.2 MILU results​                             191
      8.16.3 INCLUDE results​                          191
   8.17 Life sciences capabilities​                    191
      8.17.1 BioMysteryBench​                          192
      8.17.2 LatchBio Bioinformatics​                  192
      8.17.3 ProteinGym Hard​                          193
      8.17.4 Protein Design​                           193
      8.17.5 Organic chemistry, V2​                    193
      8.17.6 Protocols​                                193
9 Appendix​                                            195
   9.1 Blocklist used for Humanity’s Last Exam​        195
   9.2 Blocklist used for BrowseComp​                  196
   9.3 SWE-bench Multimodal Test Harness​              197




                                                  10
