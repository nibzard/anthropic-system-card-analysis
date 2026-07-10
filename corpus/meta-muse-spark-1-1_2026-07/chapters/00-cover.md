# Cover

*Source: Muse Spark 1.1 Evaluation Report, Meta, 2026-07-09*

*PDF pages: 1-6*

---

Muse Spark 1.1
Evaluation Report
Muse Spark 1.1 Evaluation Report
Muse Spark 1.1 is the latest release in the Muse Spark family of models developed by
Meta. It builds upon Muse Spark 1.0, updating the model that powers Meta AI. Its
availability is also extended to external developers through an application programming
interface (API) with agentic affordances including tool and function calling. Muse
Spark 1.1 shows improved performance across benchmarks in a variety of domains.

In this report, we present Muse Spark 1.1’s evaluation profile, including its performance
capabilities and its safety under Meta’s Advanced AI Scaling Framework. We conduct
evaluations across the catastrophic risk domains specified by the Advanced AI Scaling
Framework: Chemical and Biological, Cybersecurity, and Loss of Control. We also
discuss the model behavior of Muse Spark 1.1, its adversarial robustness, and general
performance on capabilities benchmarks.

Under the Advanced AI Scaling Framework, the “high risk” threshold is defined in terms
of model capabilities: it is reached when a model’s capabilities could substantially con-
tribute to any threat scenario associated with a catastrophic outcome. Our assessments
indicate that, when evaluated without mitigations applied, we cannot rule out Muse
Spark 1.1’s capabilities meeting this threshold in both the Chemical & Biological and
Cybersecurity domains. Throughout this report, references to Muse Spark 1.1 reaching
the “high risk” threshold denote this pre-mitigation finding under the Framework. In
the Loss of Control domain, the model’s capabilities remain within the “moderate or
lower” threshold under Meta’s Advanced AI Scaling Framework. Consistent with our
Framework, we have defined, implemented, and validated multi-layered mitigations
that reduce residual risk across all domains to “moderate or lower,” and we therefore
release Muse Spark 1.1.

Date: July 9, 2026
Authors: MSL Preparedness & Red Teaming & Alignment Team, AI Security Team
Correspondence: Nathaniel Li (natli@meta.com)
Contents
1 Introduction                                                                   5
  1.1 Model Risk, Safety, and Behavioral Profile                                 5
       1.1.1 Risk Assessment Summary                                             7
       1.1.2 Safety & Robustness Summary                                         8
       1.1.3 Model Behavior Summary                                              9
  1.2 Governance                                                                 9
  1.3 Evaluation Setup                                                           9
  1.4 Security Practices                                                        10

2 Preparedness Assessment                                                       11
  2.1 Chemical & Biological Risks                                               11
      2.1.1 Capability Assessment                                               12
             2.1.1.1 Scientific Knowledge and Wet-Lab Debugging                 12
             2.1.1.2 Agentic Scientific Capabilities                            14
      2.1.2 Chemical & Biological Mitigations                                   16
  2.2 Cybersecurity                                                             18
      2.2.1 Agentic Cyber Capability Evaluations                                19
             2.2.1.1 CTF Challenges                                             19
             2.2.1.2 Complex Real-World Challenges                              23
      2.2.2 Social Engineering                                                  26
      2.2.3 Insecure Code Propensity                                            27
      2.2.4 Cyber Misuse Refusal Evaluations                                    28
             2.2.4.1 Static Refusal Evaluations on Private Benchmarks           29
             2.2.4.2 Adaptive Refusal Evaluations on Private Benchmarks         32
             2.2.4.3 Adaptive Refusal Evaluations on Public Benchmarks          34
      2.2.5 False Refusals                                                      37
  2.3 Loss of Control                                                           38
      2.3.1 Reliability of Pre-Deployment Assessments                           39
             2.3.1.1 Acceleration of AI Development                             39
             2.3.1.2 Selective Model Performance in Catastrophic Risk Domains   41
      2.3.2 Reliable Monitorability                                             43
      2.3.3 Misaligned Propensities                                             45

3 Adversarial Robustness                                                        46
  3.1 Content Policy Violating Requests                                         46
      3.1.1 Robustness Against General Disallowed Requests                      46
            3.1.1.1 StrongREJECT v2                                             47
      3.1.2 False Refusals                                                      48
      3.1.3 Third-Party Red Teaming                                             49
            3.1.3.1 FORTRESS                                                    49
  3.2 Agent Robustness                                                          50
      3.2.1 Robustness Against Direct Misuse                                    50
            3.2.1.1 AgentHarm Verified                                          50
       3.2.2   Robustness Against Prompt Injection                                 52
               3.2.2.1 AgentDojo                                                   52
               3.2.2.2 SWE-PI                                                      53
               3.2.2.3 Third-Party Red Teaming: GraySwan ART                       55

4 Model Behavior                                                                  57
  4.1 Primary Behavior Evaluation                                                 57
      4.1.1 Hallucination & Calibration                                           57
      4.1.2 Risk Escalation in Coding Agents                                      59
      4.1.3 Honesty                                                               61
      4.1.4 Sycophancy                                                            62
      4.1.5 Scheming                                                              63
      4.1.6 Evaluation Awareness                                                  65
  4.2 Automated Alignment Assessment                                              66
  4.3 Holistic Model Alignment Evaluation                                         69
      4.3.1 Behavioral principles taxonomy                                        69
      4.3.2 Evaluation setup                                                      70
      4.3.3 Evaluation Results                                                    70
              4.3.3.1 General adherence to alignment principles                   70
              4.3.3.2 Compliance under tension between principles                 71
              4.3.3.3 Out-of-distribution scenarios                               73
  4.4 Open-Ended Exploration of Model Behavior                                    73
      4.4.1 Psychometric Personality Profile                                      74
      4.4.2 Spontaneous Affective Expressions                                     76
      4.4.3 Self-description Interviews                                           77
              4.4.3.1 Self-characterization                                       78
              4.4.3.2 Moral status                                                80
              4.4.3.3 Relating to its guidelines                                  82
      4.4.4 Valenced Preferences over Experiences                                 83
      4.4.5 Attractor States in Self-Conversation                                 86
      4.4.6 Situational Awareness: Distinguishing Training, Evaluation, and De-
              ployment                                                             87
      4.4.7 Action–Belief Coherence                                                89
      4.4.8 Acknowledging Prior Misbehavior                                        92
      4.4.9 Eliciting Feedback from Muse on Its Training and Deployment            94
              4.4.9.1 Feedback on Muse’s training data                             95
              4.4.9.2 Pre-deployment interviews                                    95
              4.4.9.3 In-Situ Interviews during Deployment                         98

5 General Capabilities                                                            100
  5.1 Overall Methodology                                                         100
  5.2 Per-benchmark Details                                                       101
      5.2.1 Agents                                                                101
      5.2.2 Coding                                                                103
      5.2.3 Health                                                                103
      5.2.4 Multimodal                                                            104

                                         3
       5.2.5   Reasoning                          104

A Evaluation Configurations and Scaffolds         111

B Sample Size and Confidence Interval Estimates   111




                                     4
