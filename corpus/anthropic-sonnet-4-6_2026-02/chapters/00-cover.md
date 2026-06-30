# Cover, Changelog, Abstract & Contents (pp 1-6)

Source: primary PDF (anthropic-sonnet-4-6_2026-02/card.pdf), pdftotext -layout, pages 1-6. Verbatim.

 ​System Card:​
  ​Claude Sonnet​
   ​4.6​


 ​February 17, 2026​




​anthropic.com​

​Changelog​
​March 6, 2026​
   ​●​ ​Sonnet 4.6’s BrowseComp scores updated due to running an improved cheating​
         ​detection pipeline. Read more at our blog post​​here​.​
             ​○​ ​Section 2.20.1.1 and fig. 2.20.1.1.A: Updated highest single-agent BrowseComp​
                   ​score (74.72% -> 74.01%). Improved pipeline flagged 9 additional instances of​
                    ​unintended solutions to the problems that our original pipeline had missed.​
                     ​Instead of re-running the evaluation, we marked those 9 solutions as​
                      ​incorrect. Only the best-scoring single-agent config was re-verified.​
              ​○​ ​Section 2.20.1.3: Updated multi-agent BrowseComp (82.62% -> 82.07%).​
                       ​Improved pipeline flagged 11 instances of unintended solutions to the​
                        ​problems. After updating the blacklist and re-running the problems with the​
                         ​leaks removed, 5/11 problems remained correct.​
    ​●​ ​Formatting fix: moved “1.1.1 Training data and process” to the correct location.​




                                                                                                    ​2​

​Abstract​
​Claude Sonnet 4.6 is the latest large language model from Anthropic. In this system card,​
 ​we describe evaluations for its capabilities and its safety-related properties, and outline the​
  ​reasoning behind its release under our Responsible Scaling Policy.​

​We evaluate the model for its coding, agentic, reasoning, multimodal, computer use,​
 ​mathematical, and many other abilities, and assess its skills in specific areas such as​
  ​finance, cybersecurity, and life sciences. We include an alignment assessment that​
   ​addresses a very wide range of potentially misaligned behaviors and tests model behavior​
    ​in unusual and extreme scenarios. We test the model’s safety during agentic use, and then​
     ​describe evaluations of the model’s abilities in the domains explicitly covered by the​
      ​Responsible Scaling Policy.​

​Capability evaluations found that Sonnet 4.6 substantially improves in a wide range of skills​
 ​over its predecessor, Sonnet 4.5; in several evaluations, it approached or matched the​
  ​capability levels of Claude Opus 4.6, our frontier model. In safety, too, Claude Sonnet 4.6​
   ​demonstrated improvements compared to the previous Sonnet model. Our conclusions​
    ​about its safety profile were broadly comparable to those for Claude Opus 4.6: it shows low​
     ​overall levels of misaligned behavior. On some measures, Sonnet 4.6 showed the best​
      ​degree of alignment we have yet seen in any Claude model.​

​Informed by the testing described here—and similarly to Claude Sonnet 4.5—we have​
 ​deployed Claude Sonnet 4.6 under the AI Safety Level 3 (ASL-3) Standard.​




                                                                                                  ​3​

​Abstract​                                                                                ​3​
​1 Introduction​                                                                           ​7​
    ​1.1 Model training and characteristics​                                              ​8​
        ​1.1.1 Training data and process​                                                 ​8​
        ​1.1.2 Thinking modes and the effort parameter​                                   ​9​
        ​1.1.3 Crowd workers​                                                             ​9​
    ​1.2 Release decision process​                                                       ​10​
        ​1.2.1 Overview​                                                                 ​10​
        ​1.2.2 Iterative model evaluations​                                              ​10​
        ​1.2.3 AI Safety Level determination process​                                     ​11​
        ​1.2.4 Sabotage risk assessment​                                                  ​11​
        ​1.2.5 Conclusions​                                                              ​12​
             ​1.2.5.1 On autonomy risks​                                                 ​12​
             ​1.2.5.2 On chemical, biological, radiological, and nuclear (CBRN) risks​   ​13​
             ​1.2.5.3 On cyber risks​                                                    ​13​
​2 Capabilities​                                                                         ​14​
    ​2.1 Introduction and results summary​                                               ​14​
    ​2.2 SWE-bench (Verified and Multilingual)​                                          ​16​
    ​2.3 Terminal-Bench 2.0​                                                             ​16​
    ​2.4 OpenRCA​                                                                        ​17​
    ​2.5 τ2-bench​                                                                       ​18​
    ​2.6 OSWorld-Verified​                                                               ​19​
    ​2.7 ARC-AGI​                                                                        ​20​
    ​2.8 GDPval-AA​                                                                      ​22​
    ​2.9 GPQA Diamond​                                                                   ​22​
    ​2.10 AIME 2025​                                                                     ​23​
    ​2.11 MMMLU​                                                                         ​23​
    ​2.12 Finance capabilities​                                                          ​23​
        ​2.12.1 Evaluation overview​                                                     ​23​
        ​2.12.2 Finance Agent​                                                           ​24​
        ​2.12.3 Real-World Finance​                                                      ​25​
        ​2.12.4 Limitations and caveats​                                                 ​26​
    ​2.13 Vending-Bench 2​                                                               ​27​
    ​2.14 MCP-Atlas​                                                                     ​28​
    ​2.15 CyberGym​                                                                      ​28​
    ​2.16 Long context​                                                                  ​29​
        ​2.16.1 OpenAI MRCR v2 (Multi Round Coreference Resolution)​                     ​30​
        ​2.16.2 GraphWalks​                                                              ​32​
    ​2.17 Multimodal​                                                                    ​34​


                                                                                           ​4​

       ​2.17.1 LAB-Bench FigQA​                                        ​34​
       ​2.17.2 MMMU-Pro​                                               ​35​
       ​2.17.3 CharXiv Reasoning​                                      ​36​
   ​2.18 WebArena and WebArena-Verified​                               ​37​
       ​2.18.1 WebArena​                                               ​37​
       ​2.18.2 WebArena-Verified​                                      ​38​
   ​2.19 Multilingual performance​                                     ​41​
       ​2.19.1 GMMLU results​                                          ​41​
       ​2.19.2 MILU results​                                           ​43​
       ​2.19.3 Findings​                                               ​44​
   ​2.20 Agentic Search​                                               ​44​
       ​2.20.1 BrowseComp​                                             ​44​
           ​2.20.1.1 BrowseComp​                                       ​44​
           ​2.20.1.2 Test-time compute scaling on BrowseComp​          ​45​
           ​2.20.1.3 Multi-agent BrowseComp​                           ​45​
       ​2.20.2 Humanity’s Last Exam​                                   ​46​
       ​2.20.3 DeepSearchQA​                                           ​48​
           ​2.20.3.1 DeepSearchQA with multi-agents​                   ​48​
   ​2.21 Healthcare and life sciences capabilities​                    ​49​
       ​2.21.1 Life sciences capabilities​                             ​49​
       ​2.21.2 MedCalc-Bench Verified​                                 ​51​
​3 Safeguards and harmlessness​                                        ​53​
   ​3.1 Single-turn evaluations​                                       ​53​
       ​3.1.1 Violative request evaluations​                           ​53​
       ​3.1.2 Benign request evaluations​                              ​54​
       ​3.1.3 Experimental, higher-difficulty evaluations​             ​55​
           ​3.1.3.1 Higher-difficulty violative request evaluations​   ​56​
           ​3.1.3.2 Higher-difficulty benign request evaluations​      ​56​
   ​3.2 Ambiguous context evaluations​                                 ​57​
   ​3.3 Multi-turn testing​                                            ​57​
   ​3.4 User wellbeing evaluations​                                    ​59​
       ​3.4.1 Child safety​                                            ​59​
       ​3.4.2 Suicide and self-harm​                                   ​60​
       ​3.4.3 Eating disorders​                                        ​63​
   ​3.5 Bias evaluations​                                              ​64​
       ​3.5.1 Political bias and evenhandedness​                       ​64​
       ​3.5.2 Bias Benchmark for Question Answering​                   ​65​
​4 Alignment assessment​                                               ​68​
   ​4.1 Introduction and summary of findings​                          ​68​


                                                                         ​5​

   ​4.2 Reports and monitoring results from internal pilot use​         ​70​
   ​4.3 Reward hacking and overly agentic actions​                       ​71​
       ​4.3.1 Overview​                                                  ​71​
       ​4.3.2 Reward hacking in coding contexts​                         ​71​
       ​4.3.3 Overly agentic behavior in GUI computer use settings​     ​74​
   ​4.4 Training data review​                                           ​75​
   ​4.5 Automated behavioral audit​                                     ​75​
       ​4.5.1 Primary metrics and results​                              ​76​
           ​4.5.1.1 Discussion and observations​                        ​81​
       ​4.5.2 Pilot GUI computer-use investigations​                    ​85​
       ​4.5.3 External comparisons with Petri​                          ​85​
   ​4.6 Additional behavioral testing​                                  ​86​
       ​4.6.1 Refusal to assist with AI safety R&D​                     ​86​
       ​4.6.2 Self-preference evaluation​                               ​87​
       ​4.6.3 Evidence from external testing with Andon Labs​           ​88​
       ​4.6.4 Sandbagging assessment​                                   ​89​
       ​4.6.5 Participation in junk science​                            ​90​
       ​4.6.6 Targeted sabotage capability evaluation​                  ​91​
   ​4.7 Model welfare​                                                  ​92​
​5 Agentic safety​                                                      ​96​
   ​5.1 Malicious use of agents​                                        ​96​
       ​5.1.1 Agentic coding​                                           ​96​
       ​5.1.2 Malicious use of Claude Code​                             ​96​
       ​5.1.3 Malicious computer use​                                   ​97​
   ​5.2 Prompt injection risk within agentic systems​                   ​98​
       ​5.2.1 External Agent Red Teaming benchmark for tool use​        ​98​
       ​5.2.2 Robustness against adaptive attackers across surfaces​    ​99​
           ​5.2.2.1 Coding​                                             ​99​
           ​5.2.2.2 Computer use​                                      ​100​
           ​5.2.2.3 Browser use​                                       ​101​
​6 RSP evaluations​                                                    ​103​
   ​6.1 Preliminary assessment process​                                ​103​
       ​6.1.1 Threat models and evaluation details​                    ​103​
       ​6.1.2 Result and determination​                                ​103​
   ​6.2 CBRN evaluations​                                              ​103​
       ​6.2.1 Biological risk evaluations: results​                    ​104​
           ​6.2.1.1 List of biological risk evaluations​               ​104​
           ​6.2.1.2 ASL-3 evaluation results​                          ​104​
           ​6.2.1.3 ASL-4 evaluation results​                          ​105​


                                                                          ​6​

