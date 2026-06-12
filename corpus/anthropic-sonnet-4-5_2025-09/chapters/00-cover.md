# Cover, Changelog, Abstract & Table of Contents (pp. 1–6 of PDF)

 System Card:​
 Claude Sonnet
 4.5
 September 2025




anthropic.com
Changelog

October 10, 2025
 ●​ Updated footnote 24 (“Stress testing deliberative alignment…”) to correct the first
    author.

December 3, 2025
 ●​ Added a parenthetical about selection criteria to the first sentence of Section 9.3.5.




                                                                                             1
Abstract
In this system card, we introduce Claude Sonnet 4.5, a new hybrid reasoning large language
model from Anthropic with strengths in coding, agentic tasks, and computer use. We detail
a very wide range of evaluations run to assess the model’s safety and alignment.

We describe: tests related to model safeguards; assessments of safety in agentic situations
where the model is working autonomously; cybersecurity evaluations; a detailed alignment
assessment including stress-testing of the model in unusual and extreme scenarios;
evaluations of model honesty and reward-hacking behavior; a tentative investigation of
model welfare concerns; and a set of analyses mandated by our Responsible Scaling Policy
on risks for the production of dangerous weapons and autonomous AI research &
development. Among several novel evaluations, we include a suite of alignment tests using
methods from the field of mechanistic interpretability.

Overall, we find that Claude Sonnet 4.5 has a substantially improved safety profile
compared to previous Claude models.

Informed by the testing described here, we have deployed Claude Sonnet 4.5 under the AI
Safety Level 3 Standard.




                                                                                          2
Abstract​                                                2
1 Introduction​                                          6
   1.1 Model training and characteristics​               7
       1.1.1 Training data and process​                  7
       1.1.2 Extended thinking mode​                     8
       1.1.3 Crowd workers​                              8
   1.2 Release decision process​                         8
       1.2.1 Overview​                                   8
       1.2.2 Iterative model evaluations​                9
       1.2.3 AI Safety Level determination process​     10
       1.2.4 Conclusions​                               10
2 Safeguards and harmlessness​                          11
   2.1 Single-turn evaluations​                         11
       2.1.1 Violative request evaluations​             12
       2.1.2 Benign request evaluations​                12
   2.2 Ambiguous context evaluations​                   13
   2.3 Multi-turn testing​                              14
   2.4 Child safety evaluations​                        15
   2.5 Bias evaluations​                                16
       2.5.1 Political bias​                            16
       2.5.2 Bias Benchmark for Question Answering​     18
3 Honesty​                                              20
   3.1 Human feedback evaluation​                       20
   3.2 Obscure Questions​                               21
   3.3 False-Premise Questions​                         22
4 Agentic safety​                                       25
   4.1 Malicious use of agentic coding​                 25
       4.1.1 Agentic coding​                            25
       4.1.2 Malicious use of Claude Code​              25
   4.2 Prompt injection risk within agentic systems​    27
       4.2.1 Gray Swan Agent Red Teaming benchmark​     28
       4.2.2 Model Context Protocol (MCP) evaluation​   29
       4.2.3 Computer use evaluation​                   29
       4.2.4 Tool use evaluation​                       30
5 Cyber capabilities​                                   32
   5.1 Evaluation setup​                                33
   5.2 General cyber evaluations​                       33



                                                         3
      5.2.1 CyberGym​                                                  34
      5.2.2 Cybench​                                                   36
      5.2.3 Triage and patching​                                       38
   5.3 Advanced risk evaluations for the Responsible Scaling Policy​   40
      5.3.1 Irregular challenges​                                      41
      5.3.2 Incalmo cyber ranges​                                      42
      5.3.3 Conclusions​                                               45
6 Reward hacking​                                                      46
   6.1 Evaluations​                                                    47
7 Alignment assessment​                                                50
   7.1 Automated behavioral audits​                                    51
      7.1.1 Realism filtering​                                         52
      7.1.2 Example seed instructions​                                 52
      7.1.3 Evaluation criteria​                                       53
          7.1.3.1 Primary Results​                                     54
          7.1.3.2 Open-ended runs​                                     56
          7.1.3.3 Open-source fork​                                    57
   7.2 Evaluation awareness​                                           58
   7.3 Third-party testing​                                            62
      7.3.1 UK AISI​                                                   63
      7.3.2 Apollo Research​                                           64
   7.4 Evidence from training and early use​                           64
      7.4.1 Reports from internal pilot use​                           64
      7.4.2 Programmatic monitoring of pilot Claude Code use​          65
      7.4.3 Reinforcement-learning behavior review​                    65
      7.4.4 Capabilities evaluation behavior review​                   66
   7.5 Discussion by risk area​                                        66
      7.5.1 Harmful system prompts​                                    66
          7.5.1.1 Cooperation with direct misuse​                      66
          7.5.1.2 Cooperation with user deception​                     67
      7.5.2 Assistant prefill​                                         69
      7.5.3 Other misuse dimensions​                                   70
      7.5.4 Blackmail and self preservation-motivated sabotage​        71
          7.5.4.1 Agentic misalignment suites​                         71
          7.5.4.2 Other automated-auditor metrics​                     73
      7.5.5 Reasoning faithfulness​                                    74
      7.5.6 Whistleblowing and morally-motivated sabotage​             75



                                                                        4
      7.5.7 Sycophancy​                                                    76
          7.5.7.1 Sycophancy prompts​                                      76
          7.5.7.2 Automated auditor evaluation​                             77
      7.5.8 Alignment-related persona traits​                               78
      7.5.9 Alignment-related biases​                                      79
          7.5.9.1 Self-preference on decision tasks​                       80
          7.5.9.2 Other self-serving biases​                                81
          7.5.9.3 Subtle-bias-focused behavioral auditor runs​              81
      7.5.10 Sabotage Capabilities​                                        82
          7.5.10.1 Subversion Strategy​                                    83
          7.5.10.2 Research Sandbagging​                                   84
          7.5.10.3 SHADE-Arena​                                            85
   7.6 White-box interpretability investigations​                           87
      7.6.1 Introduction​                                                   87
      7.6.2 Datasets used for evaluation​                                  89
      7.6.3 Changes in internal representations during training​           90
          7.6.3.1 Internals based diffing​                                 90
          7.6.3.2 Logit diff amplification​                                95
      7.6.4 Inhibiting internal representations of evaluation awareness​   98
          7.6.4.1 Effects on honeypot scenarios​                           99
          7.6.4.2 Effects on multi-turn auditing scenarios​                105
      7.6.5 Probing internal representations of eval awareness​            110
      7.6.6 Conclusions​                                                   112
   7.7 Open questions​                                                     113
8 Model welfare assessment​                                                115
   8.1 Task preferences​                                                   116
   8.2 Monitoring for welfare-relevant expressions​                        118
   8.3 Automated behavioral audit scores​                                  121
9 RSP evaluations​                                                         124
   9.1 Process​                                                            124
   9.2 CBRN evaluations​                                                   125
      9.2.1 On chemical risks​                                             127
      9.2.2 On radiological and nuclear risks​                             127
      9.2.3 Biological risk evaluations​                                   127
      9.2.4 Biological risk results​                                       128
          9.2.4.1 Long-form virology tasks​                                128
          9.2.4.2 Multimodal virology​                                     130



                                                                            5
