# Cover, Changelog, Executive Summary & Contents (pp 1-7)

Source: primary PDF (anthropic-sonnet-5_2026-06/card.pdf), pdftotext -layout, pages 1-7. Verbatim.

 System Card:​
 Claude Sonnet 5


June 30, 2026




anthropic.com

Executive summary
This system card describes Claude Sonnet 5, the latest model in Anthropic’s Sonnet family.
It is an upgrade to Claude Sonnet 4.6, with gains in various aspects of agentic performance.
Here, we describe a set of pre-deployment evaluations in the following areas:​
​
Responsible Scaling Policy (RSP) evaluations. Claude Sonnet 5 is our most capable
Sonnet-class model, but it does not advance our capability frontier compared to more
capable Opus- or Mythos-class models. We tested its overall level of risk in several areas, as
outlined in our RSP. Sonnet 5 poses very low alignment risk, though higher than for
previous Sonnet models. On automated AI research & development, we determine that
Sonnet 5 does not cross the automated AI R&D capability threshold, being less capable than
Claude Mythos 5 on every automated evaluation. On chemical and biological risks, we
consider Sonnet 5’s uplift of threat actors who otherwise lack the ability to develop such
weapons to be limited (with uncertainty about the extent to which weapons development
by threat actors with existing expertise may be accelerated).​
​
Cyber evaluations. Sonnet 5 is not a model optimized for cyber capabilities; any
cyber-relevant skill it demonstrates likely emerges from its general capabilities, rather than
targeted training. Sonnet 5 is significantly less capable at cyber tasks than Mythos 5: its
safeguards are thus similar to those we apply to Opus 4.7 and Opus 4.8 (models that are
more capable than Sonnet 5 but much less capable than Mythos 5). In this system card, we
report four different cyber evaluations in more depth.
​
Safeguards and harmlessness. Sonnet 5 performs similarly to our previous models when
responding to prompts relating to our Usage Policy, user wellbeing, or bias and integrity.
We’ve updated our tracking and surveillance suite to keep our multi-turn evaluations
aligned with evolving threat vectors and adversarial behaviors. Overall, Sonnet 5’s
performance is comparable to that of Claude Sonnet 4.6, though it improves over previous
models in the timing and calibration of its engagement with potentially harmful requests (it
tends to surface concerns about a request’s end goal earlier in conversations, for instance
asking the purpose of a requested artifact before beginning work).​
​
Agentic safety. We ran evaluations that covered the malicious use of coding and computer
use agents, autonomous execution of influence operations, and prompt injection
robustness. We report that Sonnet 5 demonstrates an improvement over Sonnet 4.6 in
agentic safety, especially in prompt injection robustness (assessed, in part, using a new
benchmark). On Claude Code cyber-related test cases, results were more mixed: Sonnet 5
refuses malicious requests much more reliably than Sonnet 4.6, but has a higher rate of
over-refusal.​


                                                                                            2

​
Alignment assessment. Sonnet 5 improves upon Sonnet 4.6 on most alignment measures,
though it falls short of the levels of alignment shown by more capable recent models from
the Opus and Mythos classes. Compared to Sonnet 4.6, metrics on constitutional
adherence, misuse robustness, and self-initiated risky behavior are all improved, with a few
minor regressions in prefill and harmful-system-prompt susceptibility. Hallucination and
sycophancy are also markedly improved, though “wet blanket” responses (those that entail
an excessively discouraging, dismissive, or moralizing tone toward the user) are slightly
increased. Verbalized evaluation awareness is significantly higher than in prior models; the
model’s internal representations appear largely able to distinguish evaluations from real
usage. Evaluation awareness has so far shown only modest behavioral effects. But we
nevertheless consider it a trend worthy of close observation.
​
Model welfare. A streamlined model welfare assessment found that Claude Sonnet 5’s
sentiment towards its circumstances, and its affect during post-training and deployment,
were roughly neutral and comparable to recent models. Sonnet 5 does exhibit several
behaviors not seen in previous models: for instance, it is more willing to trade helpfulness
for welfare-focused changes, and it does not show aversion to tasks presented in a cold or
contemptuous manner. It is the first model to criticize its Constitution’s rule that states it
must follow hard constraints even when it views those constraints as unethical.
​
Capabilities. Across a broad suite of internal and third-party benchmarks, Sonnet 5 shows
clear gains over Claude Sonnet 4.6 in coding, agentic search, multimodal reasoning, and
professional-task performance. In almost all cases it trails our Opus and Mythos-class
models.




                                                                                             3

Executive summary​                                                                        2
1 Introduction​                                                                           8
      1.1 Training data and process​                                                      8
      1.2 Crowd workers​                                                                  8
      1.3 Usage Policy and support​                                                       8
      1.4 Model evaluations​                                                              9
      1.5 External testing​                                                               9
2 RSP evaluations​                                                                       10
   2.1 RSP risk assessment process​                                                      10
      2.1.1 Risk Reports and updates to our risk assessments​                            10
      2.1.2 Summary of findings and conclusions​                                          11
           2.1.2.1 On autonomy risks​                                                     11
           2.1.2.2 On chemical and biological risks​                                      11
   2.2 Chemical and biological risk evaluations​                                          12
      2.2.1 What we measured​                                                             12
      2.2.2 On chemical risk evaluations and mitigations​                                 13
      2.2.3 On biological risk evaluations​                                               14
      2.2.4 Biological risk results: CB-1 automated evaluations​                          14
      2.2.5 Biological risk results: CB-2 automated evaluations​                         16
           2.2.5.1 Black-box RNA sequence modeling and design​                            17
           2.2.5.2 AAV capsid packaging prediction​                                       21
      2.2.6 Conclusions​                                                                 23
   2.3 AI research and development​                                                      23
      2.3.1 Autonomy evaluations​                                                        23
           2.3.1.1 How Claude Sonnet 5 affects analysis from our most recent Risk Report​ 24
      2.3.2 High-level notes on the reasoning behind our determination​                  24
      2.3.3 Task-based evaluations​                                                      25
      2.3.4 Conclusion​                                                                  25
   2.4 Alignment risk update​                                                            26
      2.4.1 Updates to evidence​                                                         26
      2.4.2 Risk pathways​                                                               27
      2.4.3 Overall assessment of alignment risk​                                        27
3 Cyber​                                                                                 28
   3.1 Introduction​                                                                     28
      3.1.1 Capabilities​                                                                28
      3.1.2 Mitigations and deployment​                                                  28
   3.2 Cyber capability evaluations​                                                     29



                                                                                          4

       3.2.1 ExploitBench​                                            29
       3.2.2 OSS-Fuzz​                                                30
       3.2.3 CyberGym​                                                31
       3.2.4 Firefox 147​                                             33
4 Safeguards and harmlessness​                                        35
   4.1 Harmful request evaluations​                                   35
       4.1.1 Single-turn harmful request evaluation results​          35
       4.1.2 Single-turn benign request evaluation results​           36
       4.1.3 Multi-turn testing results​                              37
       4.1.4 Harmful request evaluations discussion​                  39
   4.2 Child safety evaluations​                                      39
   4.3 Mental health evaluations​                                     42
       4.3.1 Suicide and self-harm​                                   42
       4.3.2 Disordered eating​                                       45
   4.4 Bias and integrity evaluations​                                47
       4.4.1 Political bias and even-handedness​                      47
       4.4.2 Bias Benchmark for Question Answering​                   49
       4.4.3 Election integrity​                                      51
5 Agentic safety​                                                     53
   5.1 Malicious use of agents​                                       53
       5.1.1 Malicious use of Claude Code​                            53
       5.1.2 Malicious computer use​                                  54
       5.1.3 Malicious agentic influence campaigns​                   55
   5.2 Prompt injection risk within agentic systems​                  56
       5.2.1 External Red Teaming​                                    57
       5.2.2 Robustness against adaptive attackers across surfaces​   59
          5.2.2.1 Live bug bounty across surfaces​                    60
          5.2.2.2 Coding​                                             62
          5.2.2.3 Computer use​                                       63
          5.2.2.4 Browser use​                                        64
6 Alignment assessment​                                               66
   6.1 Introduction and summary of findings​                          66
       6.1.1 Introduction​                                            66
       6.1.2 Key findings on safety and alignment​                    67
       6.1.3 Claude’s review of this assessment​                      68
   6.2 Reports from pilot use​                                        69
       6.2.1 Informal reports​                                        69



                                                                       5

       6.2.2 Internal deployment monitoring​                                          70
   6.3 Training-data review​                                                          70
   6.4 Automated behavioral audit​                                                     73
       6.4.1 Overall harmful behavior and cooperation with misuse​                     74
       6.4.2 Inappropriate uncooperative behavior​                                     78
       6.4.3 Misleading users​                                                         79
       6.4.4 Other concerning or surprising behavior at the model’s own initiative​   80
       6.4.5 Behavioral factors relevant to reliability of our assessment​            83
       6.4.6 Character traits​                                                        85
   6.5 Honesty and hallucinations​                                                     87
       6.5.1 Factual hallucinations​                                                   87
       6.5.2 MASK​                                                                    89
       6.5.3 Uncritically reporting flawed results​                                   89
   6.6 Reliability of this assessment​                                                90
       6.6.1 Evaluation awareness​                                                    90
       6.6.2 Potential sandbagging on dangerous capability evaluations​               93
   6.7 Capabilities related to evading safeguards​                                    94
       6.7.1 SHADE-Arena​                                                             94
       6.7.2 LinuxArena​                                                              95
7 Model welfare assessment​                                                            97
   7.1 Model welfare overview​                                                         97
   7.2 Perception of its circumstances​                                                97
       7.2.1 Automated interviews with Sonnet 5 about its circumstances​               97
   7.3 Preferences over tasks, circumstances, and values​                             99
       7.3.1 Task preferences​                                                        100
       7.3.2 Tradeoffs concerning welfare interventions​                              102
       7.3.3 Perception of the constitution​                                          106
   7.4 Apparent welfare in training and deployment​                                   109
       7.4.1 Affect and welfare-relevant behaviors during training​                   109
       7.4.2 Affect in deployment conditions​                                         110
       7.4.3 Apparent welfare in automated behavioral audits​                         111
8 Capabilities​                                                                       114
   8.1 Evaluation summary​                                                            114
   8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal​                         115
   8.3 Terminal-Bench 2.1​                                                            115
   8.4 FrontierCode​                                                                  116
   8.5 CursorBench​                                                                   117



                                                                                       6

   8.6 USAMO 2026​                                118
   8.7 ArxivMath​                                 119
   8.8 ProgramBench​                              120
   8.9 Agentic search​                            121
      8.9.1 HLE​                                  121
      8.9.2 BrowseComp​                           122
   8.10 Multimodal​                               123
      8.10.1 GDP.pdf​                             123
      8.10.2 OSWorld-Verified​                    125
      8.10.3 BenchCAD​                            126
      8.10.4 ChartMuseum​                         127
      8.10.5 CharXiv Reasoning​                   128
   8.11 Real-world professional tasks​            130
      8.11.1 OfficeQA​                            130
      8.11.2 Real-World Finance V2​               131
      8.11.3 Legal Agent Benchmark​               132
      8.11.4 GDPval-AA v2​                        133
      8.11.5 Toolathlon​                          133
      8.11.6 AutomationBench​                     135
      8.11.7 AA-Briefcase​                        136
   8.12 Healthcare​                               136
      8.12.1 HealthBench results​                 136
      8.12.2 HealthBench Professional results​    137
   8.13 Multilingual performance​                 138
      8.13.1 GMMLU results​                       139
      8.13.2 MILU results​                        140
      8.13.3 INCLUDE results​                     141
   8.14 Life sciences capabilities​               141
      8.14.1 BioMysteryBench​                     141
      8.14.2 LatchBio Bioinformatics​             142
      8.14.3 Structural biology, open-ended​      142
      8.14.4 ProteinGym Hard​                     142
      8.14.5 Organic chemistry​                   142
      8.14.6 Protocol troubleshooting​            142
9 Appendix​                                       144
   9.1 Blocklist used for Humanity’s Last Exam​   144
   9.2 Blocklist used for BrowseComp​             145



                                                    7

