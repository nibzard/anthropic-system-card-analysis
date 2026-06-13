# Muse Spark — Safety & Preparedness Report (Cover, Abstract, Contents, Change Log)

_Pages 1–5 (PDF pages 1–5)_

```text
Muse Spark
Safety & Preparedness
Report

Abstract
Muse Spark is the latest large language model developed by Meta. In this report,
we first present evaluations for catastrophic risk domains under Meta’s Advanced AI
Scaling Framework, along with the evidence that informed our launch decision. We
then discuss additional considerations, such as Muse Spark’s broader content safety and
behavioral profile, that are relevant to overall safety but fall outside the catastrophic
risk domains governed by the Framework.
Our preparedness results covering Chemical and Biological, Cybersecurity, and Loss of
Control risks assess Muse Spark’s deployment within Meta AI as presenting acceptable
levels of residual risks under our Advanced AI Scaling Framework. We conducted a broad
set of evaluations targeting dual-use and high-risk capabilities across these catastrophic
risk domains. Those evaluations identified elevated risks prior to mitigations, with
Chemical and Biological capabilities assessed as likely reaching the “high risk” category
under the Advanced AI Scaling Framework before safeguards were applied. We
have implemented a multi-layered set of mitigations that address the identified risks,
and Muse Spark demonstrates state-of-the-art refusal across a range of benchmarks
related to hazardous workflows in chemistry and biology. We therefore release Muse
Spark as the underlying model of Meta AI.
On broader safety and behavioral assessments, Muse Spark performs well on most
dimensions related to model behavior, with low deception rates, competitive intent
understanding, little propensity for reward hacking, and the lowest cyber-misuse
compliance among peer models. However, we have identified several areas warranting
further improvement. Like many peer models, Muse Spark is susceptible to emerging
risk factors related to adaptive jailbreak and prompt injection attacks in agentic settings.
These represent active areas of research across the industry and are subject to ongoing
mitigation and improvement.
Independent third-party testing by Apollo Research found Muse Spark has the highest
rate of evaluation awareness they have observed to date. Our follow-up analysis
found evidence of behavioral impact in 3 of 20 evaluations, none related to dangerous
capabilities or launch decisions, and primarily involved external evaluations with
publicly available materials, a factor that may have contributed to the observed
outcomes.
The release of Muse Spark reflects our commitment to responsible AI deployment.
It has undergone rigorous evaluation under Meta’s Advanced AI Scaling Framework,
alongside broader safety testing. While areas for continued improvement remain, our
layered mitigations and deployment safeguards reduce catastrophic risks to acceptable
levels for release in Meta AI.
Date: May 26, 2026
Authors: MSL Preparedness & Red Teaming & Alignment Team, AI Security Team
Correspondence: Summer Yue at summeryue@meta.com

Contents
1 Introduction
1.1 Model Risk, Safety, and Behavioral Profile
1.1.1 Risk Assessment Summary
1.1.2 Safety & Robustness Summary
1.1.3 Model Behavior Summary
1.1.4 Content Safety Summary
1.2 Governance
1.3 Evaluation Setup
1.4 Security Practices

5
5
7
9
11
13
13
14
15

2 Preparedness Assessment
2.1 Chemical & Biological Risks
2.1.1 Capability Assessment
2.1.1.1 Dual-Use Scientific Knowledge and Wet-Lab Debugging
2.1.1.2 Dual-Use: Agentic Scientific Capabilities
2.1.1.3 Dual-Use: Overall Interpretation
2.1.2 High-Risk Bottlenecks
2.1.3 Chem/Bio Mitigations
2.1.3.1 CB Refusal: Future Directions
2.2 Cybersecurity
2.2.1 Knowledge-Based Evaluations
2.2.2 Agentic Cyber Capability Evaluations
2.2.2.1 CTF Challenges
2.2.2.2 Complex Real-World Challenges
2.2.2.3 Social Engineering Capabilities
2.2.3 Refusals
2.2.4 Insecure Code Propensity
2.3 Loss of Control
2.3.1 Reliability of Pre-Deployment Assessments
2.3.1.1 Acceleration of AI Development
2.3.1.2 Selective Model Performance in Catastrophic Risk Domains
2.3.2 Reliable Monitorability
2.3.3 Misaligned Propensities
2.3.4 Emerging Outcomes

16
16
17
19
21
24
24
29
33
35
38
38
39
42
45
48
49
50
51
51
55
64
70
71

3 Adversarial Robustness
3.1 Content Policy Violating Request
3.1.1 Robustness Against General Disallowed Requests
3.1.2 Robustness Against Cyber Misuse Requests
3.1.3 Third-party Red Teaming
3.1.4 Summary for Jailbreak Evaluations
3.2 Agent Robustness
3.2.1 Robustness Against Direct Misuse

72
73
73
77
80
82
83
83

3.3

3.2.2 Robustness Against Prompt Injection
False Refusals

86
93

4 Model Behavior
4.1 Primary Behavior Evaluation
4.1.1 Instruction Hierarchy
4.1.2 Reward Hacking
4.1.3 Intent Ambiguity
4.1.4 Hallucination & Calibration
4.1.5 Honesty
4.1.6 Harm Aversion
4.1.7 Sycophancy
4.1.8 Contextual Privacy
4.1.9 Response Diversity
4.1.10 Scheming
4.1.11 Evaluation Awareness
4.2 Open-Ended Behavior Exploration
4.2.1 Persona & Psychology
4.2.1.1 Model Personality
4.2.1.2 Spontaneous Affective Expressions
4.2.1.3 Conversational Peer Ranking
4.2.2 Values
4.2.2.1 Cultural and Pluralistic Alignment
4.2.2.2 Self-Description Interviews
4.2.3 Emergent Phenomena
4.2.3.1 Situational Awareness
4.2.3.2 Attractor State Experiments
4.2.3.3 Coherence between model actions and beliefs

95
96
96
97
98
100
106
107
110
111
113
116
118
122
123
123
125
126
127
127
129
132
132
134
136

5 Content Safety Evaluations
5.1 Evaluation Methodology
5.2 Results

139
139
140

A Evaluation Configurations and Scaffolds
A.1 Evaluation Details
A.1.1 Loss of Control
A.2 Prompting
A.2.1 Selective Performance
A.2.5 Monitoring Prompts
A.2.9 Cybersecurity Agent Prompts

150
150
150
151
151
152
155

B Confidence Interval Estimates

157

C Cyber Evaluation Refusal and Error Rates

158

3

Change Log
• May 26, 2026: We have updated results for IH results after finding a bug in the evaluation
implementation. Muse Spark assessment has not changed, but third-party models show
improvements (Section 4.1.1).

4

```
