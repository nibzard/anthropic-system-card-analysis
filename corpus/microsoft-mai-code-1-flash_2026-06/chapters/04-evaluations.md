# Quality & Performance Evaluations (pp. 4-5)

Quality and performance evaluations
MAI-Code-1-Flash was evaluated across a broad set of benchmarks covering agentic
coding, reasoning, instruction following, and tool use.

Coding:

                                               MAI-Code-1-Flash                   Claude Haiku 4.5
                                                       Avg token                          Avg token
 Benchmark                              Pass rate                          Pass rate1
                                                       usage (K)                          usage (K)
 SWE-Bench Verified                     71.6           10.8                66.6            27.3
 Agentic coding
 SWE-Bench Pro                          51.2           28.0                35.2            29.8
 Diverse agentic coding
 SWE-Bench Multilingual                 65.5           15.3                62.7            17.2
 Multilingual coding
 Terminal Bench 2                       54.8           21.6                41.6            25
 Agentic terminal coding
1 Numbers from internal benchmark system with production harness

Core reasoning capabilities in math, science, visual generation coding:

                                 MAI-Code-1-Flash                    Claude Haiku 4.5
                                 Acc       Avg token usage (K)       Acc       Avg token usage (K)
 AIME 2026                       92.5          23.6                  83.3         30.3
 Competitive math
 AMO Bench                       40            56                    16           46.2
 Olympiad math
 Frontier Math                   6.3           31.2                  2.8          38.7
 Tier 1-3
 HLE                             18            26.3                  9.5          22.2
 Academic reasoning, text
 GPQA Diamond                    84.6          9.6                   73.2         14.6
 Biology, chemistry, physics
 Frontier Science                58.2          20.5                  42.3         24.1
 Scientific reasoning
 Artifacts Bench                 36.4          12.0                  36.6         23.6
 Visual coding



Instruction following and agentic tool use:

                                                      MAI-Code-1-Flash            Claude Haiku 4.5
 IF Bench                         average                     75.0                       46.1
 Precise instruction following
 Advanced IF                average               71.4                       56.9
 Rubric-based IF
 Robust IF Bench
 Internal diverse hard IF   average               61.2                       45
 𝜏² -Bench                  telecom               71.7                       54.7
 Agentic tool use



