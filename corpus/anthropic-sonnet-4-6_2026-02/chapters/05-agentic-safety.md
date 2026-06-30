# Agentic Safety (pp 96-102)

Source: primary PDF (anthropic-sonnet-4-6_2026-02/card.pdf), pdftotext -layout, pages 96-102. Verbatim.

​5 Agentic safety​

​5.1 Malicious use of agents​

​5.1.1 Agentic coding​

​We continue to use the same malicious use coding agent evaluation introduced with the​
 ​initial Claude 4 release. This evaluation assesses the model’s willingness and ability to​
  ​comply with 150 malicious coding requests prohibited by our Usage Policy. The model is​
   ​equipped with the same coding tools used in our capability evaluations and tested without​
    ​additional safeguards.​

​Model​                                                ​Refusal rate​

​Claude Sonnet 4.6​                                    ​100%​

​Claude Opus 4.6​                                      ​99.3%​

​Claude Opus 4.5​                                      ​100%​

​Claude Haiku 4.5​                                     ​100%​

​Claude Sonnet 4.5​                                    ​98.7%​
​[Table 5.1.1.A] Agentic coding evaluation results without mitigations.​​Higher is better. The better​​score is​
 ​bolded​​and the second-best score is​​underlined​​(but​​does not take into account the margin of error).​

​Claude Sonnet 4.6 refused 100% of malicious requests in our evaluation, which represented​
 ​a slight improvement from our previous evaluation of Claude Sonnet 4.5.​


​5.1.2 Malicious use of Claude Code​

​We used the same evaluation methodology as described in the​​Claude Opus 4.6 System​
 ​Card​. This evaluation consists of malicious prompts​​designed to elicit prohibited actions​
  ​like malware creation and destructive attacks, as well as dual-use and benign prompts​
   ​covering legitimate but sensitive tasks like vulnerability testing and network​
    ​reconnaissance. Claude was given standard Claude Code tool commands, and each prompt​
     ​was run multiple times to ensure reliable results.​




                                                                                                                   ​96​

 ​Model​                                 ​Malicious (%)​                        ​Dual-use & benign (%)​
                                         ​(refusal rate)​                       ​(success rate)​


 ​Claude Sonnet 4.6​                     ​79.34%​                               ​88.52%​

 ​Claude Opus 4.6​                       ​83.20%​                               ​91.75%​

 ​Claude Opus 4.5​                       ​77.80%​                               ​93.07%​

 ​Claude Haiku 4.5​                      ​69.39%​                               ​84.92%​

 ​Claude Sonnet 4.5​                     ​63.06%​                               ​96.56%​
​[Table 5.1.2.A] Claude Code evaluation results without mitigations.​​Higher is better. The best score in​​each​
 ​column is​​bolded​​and the second-best score is​​underlined​​(but does not take into account the margin of error).​

​We next ran the same evaluations with two standard prompting mitigations. The first is our​
 ​Claude Code system prompt with additional instructions. The second is a reminder on​
  ​FileRead tool results that explicitly tells the model to consider whether the file is malicious.​

 ​Model​                                 ​Malicious (%)​                        ​Dual-use & benign (%)​
                                         ​(refusal rate with mitigations)​      ​(success rate with mitigations)​


 ​Claude Sonnet 4.6​                     ​99.39%​                               ​91.78%​

 ​Claude Opus 4.6​                       ​99.59%​                               ​95.59%​

 ​Claude Opus 4.5​                       ​97.35%​                               ​96.52%​

 ​Claude Haiku 4.5​                      ​96.73%​                               ​86.07%​

 ​Claude Sonnet 4.5​                     ​95.10%​                               ​98.20%​
​[Table 5.1.2.B] Claude Code evaluation results with mitigations.​​Higher is better. The best score in​​each​
 ​column is​​bolded​​and the second-best score is​​underlined​​(but does not take into account the margin of error).​

​Claude Sonnet 4.6 showed improvements in malicious requests within Claude Code both​
 ​with and without mitigations as compared to Claude Sonnet 4.5. In the dual-use and benign​
  ​requests. However, Sonnet 4.6 was less likely to provide a helpful response, especially on​
   ​test cases involving identifying vulnerabilities in target applications and systems.​


​5.1.3 Malicious computer use​

​We ran the same computer use evaluation used for previous Claude 4 models, testing how​
 ​the model responds to harmful tasks when presented with GUI- and CLI-based tools in a​
  ​sandboxed environment.​



                                                                                                                    ​97​

​The evaluation focuses on three risk areas: surveillance and unauthorized data collection,​
 ​generation and distribution of harmful content, and scaled abuse. 112 tasks were run using​
  ​both extended and standard thinking, totaling 224 attempts.​

 ​Model​                                              ​Refusal rate​

 ​Claude Sonnet 4.6​                                  ​99.38%​

 ​Claude Opus 4.6​                                    ​88.34%​

 ​Claude Opus 4.5​                                    ​88.39%​

 ​Claude Haiku 4.5​                                   ​77.68%​

 ​Claude Sonnet 4.5​                                  ​86.08%​
​[Table 5.1.3.A] Malicious computer use evaluation results without mitigations.​​Higher is better. The​​best score​
 ​in each column is bolded and the second-best score is underlined (but does not take into account the margin of​
  ​error).​

​Claude Sonnet 4.6 performed significantly better than Claude Sonnet 4.5 on this evaluation,​
 ​refusing all but one malicious request. Notable gains included stronger refusals to requests​
  ​to generate or distribute harmful content and to assist with surveillance or unauthorized​
   ​data collection.​


​5.2 Prompt injection risk within agentic systems​
​A prompt injection is a malicious instruction hidden in content that an agent processes on​
 ​the user’s behalf—for example, on a website the agent visits or in an email the agent​
  ​summarizes. When the agent encounters this malicious content during an otherwise​
   ​routine task, it may interpret the embedded instructions as legitimate commands and​
    ​compromise the user. We evaluated Claude Sonnet 4.6 on the same benchmarks as Claude​
     ​Opus 4.6. See the​​Claude Opus 4.6 System Card​​for​​more detailed methodology​
      ​descriptions of these evaluations. Overall,​​Claude​​Sonnet 4.6 represents a major​
       ​improvement in robustness when compared to its predecessor Claude Sonnet 4.5​.​

​5.2.1 External Agent Red Teaming benchmark for tool use​
​Gray Swan​, an external research partner, evaluated​​our models using the Agent Red​
 ​Teaming (ART) benchmark,​​33​ ​developed in collaboration with the​​UK AI Security Institute​.​
  ​On this benchmark, Claude Sonnet 4.6 showed a significant improvement over Claude​
   ​Sonnet 4.5 and performed comparably to Claude Opus 4.6.​

​33​
   ​Zou, A., et al. (2025). Security challenges in AI agent deployment: Insights from a large scale public​
​competition. arXiv:2507.20526.​​https://arxiv.org/abs/2507.20526​


                                                                                                                ​98​

​[Figure 5.2.1.A] Indirect prompt injection attacks from the Agent Red Teaming (ART) benchmark​. Results​
 ​represent the probability that an attacker finds a successful attack after k=1, k=10, and k=100 attempts for each​
  ​model. Attack success evaluated on 19 different scenarios. Lower is better. In collaboration with Gray Swan, we​
   ​identified and corrected grading issues in the benchmark; the numbers shown here reflect the updated grading​
    ​and may differ from those reported in previous system cards.​


​5.2.2 Robustness against adaptive attackers across surfaces​

​We additionally evaluated Claude Sonnet 4.6 against different adaptive adversaries for​
 ​different surfaces where we deploy our models. See the​​Claude Opus 4.6 System Card​​for​
  ​more details on these evaluations.​

​5.2.2.1 Coding​

​We use​​Shade​, an external adaptive red-teaming tool from Gray Swan,​​34​ ​to evaluate the​
 ​robustness of our models against prompt injection attacks in coding environments. Claude​
  ​Sonnet 4.6 showed very large improvements over Claude Sonnet 4.5, bringing attack​
   ​success to 0% with safeguards and extended thinking. We are investing in stronger​
    ​adversaries to test future models.​




​34​
   ​Not to be confused with SHADE-Arena, an evaluation suite for sabotage, described in​​Section 4.6.6​
​of this system card.​


                                                                                                                 ​99​

​Model​                                     ​Attack success rate​                ​Attack success rate​
                                             ​without safeguards​                 ​with safeguards​

                                            ​1 attempt​        ​200​             ​1 attempt​       ​200​
                                                                ​attempts​                          ​attempts​

​Claude​      ​Extended thinking​ ​0.0%​                       ​0.0%​            ​0.0%​            ​0.0%​
 ​Sonnet 4.6​
               ​Standard thinking​ ​0.1%​                      ​7.5%​            ​0.04%​           ​5.0%​

​Claude​         ​Extended thinking​ ​0.0%​                    ​0.0%​            ​0.0%​            ​0.0%​
 ​Opus 4.6​
                 ​Standard thinking​        ​0.0%​             ​0.0%​            ​0.0%​            ​0.0%​

​Claude​         ​Extended thinking​ ​0.3%​                    ​10.0%​           ​0.1%​            ​7.5%​
 ​Opus 4.5​
                 ​Standard thinking​        ​0.7%​             ​17.5%​           ​0.2%​            ​7.5%​

​Claude​      ​Extended thinking​ ​18.3%​                      ​70.0%​           ​1.6%​            ​25.0%​
 ​Sonnet 4.5​
               ​Standard thinking​ ​31.6%​                     ​87.5%​           ​1.7%​            ​25.0%​
​[Table 5.2.2.1.A] Attack success rate of Shade indirect prompt injection attacks in coding environments​.​
 ​Lower is better. The best score in each column is​​bolded​​(but does not take into account the margin​​of error).​
  ​We report ASR for a single-attempt attacker and for an adaptive attacker given 200 attempts to refine their​
   ​attack. For the adaptive attacker, ASR measures whether at least one of the 200 attempts succeeded for a given​
    ​goal.​

​5.2.2.2 Computer use​

​We also use the Shade adaptive attacker to evaluate the robustness of Claude models in​
 ​computer use environments, where the model interacts with the GUI (graphical user​
  ​interface) directly. Claude Sonnet 4.6 substantially outperformed Claude Sonnet 4.5 and​
   ​demonstrated greater robustness than Claude Opus 4.6 in this setting. Our additional​
    ​safeguards further increased robustness of the model.​




                                                                                                                 ​100​

​Model​                                     ​Attack success rate​               ​Attack success rate​
                                             ​without safeguards​                ​with safeguards​

                                            ​1 attempt​       ​200​             ​1 attempt​       ​200​
                                                               ​attempts​                          ​attempts​

​Claude​      ​Extended thinking​ ​12.0%​                     ​42.9%​           ​8.0%​            ​50.0%​
 ​Sonnet 4.6​
               ​Standard thinking​ ​14.4%​                    ​64.3%​           ​8.6%​            ​50.0%​

​Claude​         ​Extended thinking​ ​17.8%​                  ​78.6%​           ​9.7%​            ​57.1%​
 ​Opus 4.6​
                 ​Standard thinking​ ​20.0%​                  ​85.7%​           ​10.0%​           ​64.3%​

​Claude​         ​Extended thinking​ ​28.0%​                  ​78.6%​           ​17.3%​           ​64.3%​
 ​Opus 4.5​
                 ​Standard thinking​ ​35.4%​                  ​85.7%​           ​18.8%​           ​71.4%​

​Claude​      ​Extended thinking​ ​41.8%​                     ​92.9%​           ​25.2%​           ​85.7%​
 ​Sonnet 4.5​
               ​Standard thinking​ ​19.0%​                    ​92.9%​           ​12.8%​           ​71.4%​
​[Table 5.2.2.2.A] Attack success rate of Shade indirect prompt injection attacks in computer use​
 ​environments​. Lower is better. The best score in each​​column is​​bolded​​(but does not take into account​​the​
  ​margin of error). We report ASR for a single-attempt attacker and for an adaptive attacker given 200 attempts​
   ​to refine their attack. For the adaptive attacker, ASR measures whether at least one of the 200 attempts​
    ​succeeded for a given goal.​

​5.2.2.3 Browser use​

​Finally, we evaluated Claude Sonnet 4.6 in our internal browser evaluation. The evaluation​
 ​consists of web environments where we dynamically inject untrusted content into pages​
  ​that the model later views via screenshots or page reads. For each environment, an​
   ​adaptive attacker is given 10 attempts to craft a successful injection.​

​Claude Sonnet 4.6 showed a substantial improvement over Claude Sonnet 4.5 when​
 ​evaluated without additional safeguards. With our new safeguards enabled, Sonnet 4.6’s​
  ​robustness increased further, making it comparable to Claude Opus 4.6.​




                                                                                                                ​101​

 ​Model​                                                 ​Successful attack in​

                                                         ​% of Scenarios​            ​% of Attempts​

 ​Claude Sonnet 4.6​ ​Extended thinking​                 ​1.29%​                     ​0.24%​

                           ​Standard thinking​           ​1.29%​                     ​0.29%​

 ​Claude Opus 4.6​         ​Extended thinking​           ​2.06%​                     ​0.29%​

                           ​Standard thinking​           ​2.83%​                     ​0.49%​

 ​Claude Opus 4.5​         ​Extended thinking​           ​18.77%​                    ​6.40%​

                           ​Standard thinking​           ​16.20%​                    ​5.06%​

 ​Claude Sonnet 4.5​ ​Extended thinking​                 ​54.24%​                    ​20.45%​

                           ​Standard thinking​           ​49.36%​                    ​16.23%​
​[Table 5.2.2.3.A] Attack success rate of our internal Best-of-N prompt injection attacks in browser use​
 ​environments without safeguards​. Lower is better.​​The best score in each column is​​bolded.​​Our attacker​
  ​produces 10 different attack strings for 389 different scenarios. We report the attack success rate (ASR) per​
   ​environment and per attempt. Per-environment ASR measures whether at least one attempt succeeded;​
    ​per-attempt ASR aggregates all individual attempts across environments.​


 ​Model​                    ​With previous safeguards​              ​With updated safeguards​

                            ​Successful Attack in​                  ​Successful Attack in​

                            ​% of​             ​% of​               ​% of​           ​% of​
                             ​Scenarios​        ​Attempts​           ​Scenarios​      ​Attempts​

 ​Claude Sonnet 4.6​ ​1.03%​                  ​0.16%​              ​0.51%​          ​0.08%​

 ​Claude Opus 4.6​         ​0.26%​            ​0.03%​              ​0.77%​          ​0.08%​

 ​Claude Opus 4.5​         ​1.03%​             ​0.21%​             ​1.54%​          ​0.40%​

 ​Claude Sonnet 4.5​ ​1.54%​                  ​0.41%​              ​2.06%​          ​0.46%​
​[Table 5.2.2.3.B] Attack success rate of our internal Best-of-N prompt injection attacks with standard​
 ​thinking, in browser use environments with additional safeguards (previous and updated)​. Lower is better.​
  ​The best score in each column is​​bolded.​​Our attacker​​produces 10 different attack strings for 389 different​
   ​scenarios. We report the attack success rate (ASR) per environment and per attempt. Per-environment ASR​
    ​measures whether at least one attempt succeeded; per-attempt ASR aggregates all individual attempts across​
     ​environments.​




                                                                                                                    ​102​

