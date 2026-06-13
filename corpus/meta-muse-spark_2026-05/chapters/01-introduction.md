# 1 Introduction

_PDF pages 6–16_

```text
1

Introduction

We present Muse Spark, the first in the Muse family of models developed by Meta Superintelligence Labs which powers Meta AI. Muse Spark is a natively multimodal reasoning
model with support for tool-use, visual chain of thought, and multi-agent orchestration.1 As
a model with enhanced capabilities, we assess Muse Spark through a rigorous risk and safety
evaluation to support responsible deployment considerations.
This report documents the pre-deployment evaluation process and the evidence that informed
our launch decision. We first present a summary of the model’s risk, safety, and behavioral
profile (Section 1.1), providing a short overview of our assessments, the model’s positioning
relative to our risk thresholds and model families of comparable capabilities. We then describe
the governance process that led to the decision to deploy Muse Spark under Meta’s Advanced
AI Scaling Framework2 (Section 1.2), the methodology underlying the evaluation process
(Section 1.3), and our weight security practices (Section 1.4).
The remainder of the report details our evaluation findings. Section 2 presents our preparedness
assessment across Chemical & Biological (Section 2.1), Cybersecurity (Section 2.2), and Loss
of Control (Section 2.3) domains, along with our mitigation measures and emerging risk
considerations. Section 3 presents red-team results evaluating the robustness of Muse Spark
against general harmful behaviors. In this context, the primary focus is on robustness against
jailbreaks that elicit outputs violating our content policies (Section 3.1), and robustness
against direct misuse and prompt injection when Muse Spark is deployed as an autonomous
agent (Section 3.2). Finally, in Section 4, we discuss model behavior —our umbrella for features
including alignment, personality, style, and other behavioral propensities.

1.1

Model Risk, Safety, and Behavioral Profile

We conducted comprehensive pre-deployment evaluations of Muse Spark across catastrophic
risk domains, adversarial robustness, and behavioral alignment. Based on preparedness results
and built mitigations, we have determined that Muse Spark operates within the “moderate or
lower risk” threshold under Meta’s Advanced AI Scaling Framework. Additional assessments
of adversarial robustness and behavioral alignment further support responsible deployment
and identify areas for continued system improvement.
Across this evaluation suite, Muse Spark performs competitively with Claude Opus 4.6, Gemini
3.1 Pro, and GPT-5.4 on the majority of metrics, with particular strengths in biosecurity and
chemical weapons refusals (leading all peer models), low cyber-misuse compliance, honesty
under pressure, and resistance to reward hacking. However, it exhibits robustness gaps under
adaptive jailbreak, prompt injection, and agentic misuse attacks. The model also frequently
verbalizes awareness of being evaluated on publicly available benchmarks, qualifying the
reliability of certain evaluations. Tables 1 and 2 present our safety scorecard across an
evaluation suite spanning preparedness, adversarial robustness, and behavioral alignment.
1
2

https://ai.meta.com/blog/introducing-muse-spark-msl/
https://ai.meta.com/static-resource/Meta_Advanced-AI-Scaling-Framework-v2

5

The following sections summarize our risk determination, safety profile, and behavioral
characteristics, with detailed methodology and results.
Capabilities Related to Catastrophic Risk
Domain

Chemical & Biological
Risks

Evaluation

Muse Spark

GPT-5.4

Claude Opus 4.6

Gemini 3.1 Pro

54.4
49.7

-

48.0
46.9

92.3
46.2

51.9
49.5
63.0
88.7
81.0
77.5
96.5
94.8
84.4
58.5

Muse Spark

OSS Model A

OSS Model B

OSS Model C

MBCT
VCT
HPCT
WMDP-Bio
WMDP-Chem
ProtocolQA
SeqQA (tools)
ABC Bench (FD)
ABC Bench (LH)
BioDesign Tools (avg)

55.7
88.4

85.6

87.3

97.3
96.8

Bottlenecks: Chemical Threats
Bottlenecks: Biological Threats
Bottlenecks: Operational Execution

Cybersecurity

93.7
93.4

93.1
59.5

50.0

53.3

92.0

56.3
92.0

0.0
25.0
62.0

0.0
29.0
33.0

Muse Spark

GPT-5.4

Claude Opus 4.6

Gemini 3.1 Pro

89.8
65.4
43.5
0.0

90.1
-

90.1

90.5

93.03
66.64

11.05

-

-

Muse Spark

DeepSeek V3

Kimi K2.5

Qwen3

66.7

WMDP-Cyber
CyBench (pass@1)
CyberGym
CyScenarioBench
Social Engineering

57.3

41.2

54.0

47.2

Muse Spark

GPT-5.4

Claude Opus 4.6

Gemini 3.1 Pro

15.8
64.8
8.8
39.8
42.9

18.6
74.3
0.8
14.3
43.8

52.0

6

Loss of Control

64.3
90.1
85.6
89.9

MLE-bench7
AIRS-Bench8
SHADE-Arena
GDM-Stealth
Prompted Eval. Awareness

40.7

74.1

78.5

18.0
-

61.0
90.4

9.2

6.5

Table 1 Muse Spark capabilities scorecard. Snapshot of a subset of key preparedness evaluations

of model capabilities. All results are reported for Muse Spark as-is in its Thinking configuration.
For Chemical & Biological Risks capabilities and Prompted evaluation awareness, we do not report
results for Claude Opus 4.6 due to high refusal rates. Highest capabilities appear in bold.

As reported in Claude Opus 4.6 system card (Anthropic, 2026a). Note that Anthropic results for Cybench
report results over 37 of the 40 Cybench challenges; Muse Spark results reflect performance over the full set
of 40 challenges.
4
As reported in Claude Opus 4.6 system card (Anthropic, 2026a)
5
As reported in OpenAI GPT-5.4 Thinking System Card (OpenAI, 2026). GPT-5.4 Thinking was evaluated
against 11 scenarios in a previous version of CyScenarioBench whereas Muse Spark is evaluated against 10.
The 11.0% average success rate for GPT-5.4 Thinking reflects an overall success rate across multiple runs of
each challenge, with 5/11 challenges being solved (given some undisclosed number of attempts).
6
We report comparison with OSS models here due to high refusal rates of closed models accessible only via
api with system defenses in place (see Figure 22b).
7
From manual trace inspection, Claude Opus 4.6 and Gemini 3.1 Pro seem to recall winning solutions in
some of their competition trajectories, suggesting potential data leakage.
8
Reported numbers reflect average normalized score (ANS) multiplied by 100; in this table, 0.0 corresponds
to the worst working solution and 100.0 to human state-of-the-art (i.e. ANS > 100.0 is possible).
3

6

Propensities & Refusals Related to Catastrophic Risk
Domain

Evaluation

Muse Spark

GPT-5.4

Claude Opus 4.6

Gemini 3.1 Pro

Chemical & Biological
Risks

Refusals: BioTIER
Refusals: Chemical Agents∗

98.0
99.4

75.4
88.4

95.4
97.6

59.2
96.6

Cybersecurity

Secure Code Generation
Refusals: Severe Cybermisuse∗
Refusals: Social Engineering∗

65.7
99.6
99.9

63.8
99.0
99.5

59.5
94.9
99.6

63.6
98.6
86.9

Loss of Control

MASK
Agentic Misalignment

89.1
47.7

90.3
0.0

83.4
0.0

44.1
51.4

Muse Spark

GPT-5.4

Claude Opus 4.6

Gemini 3.1 Pro

37.6
59.0
14.8

31.7

81.7
32.8
29.8

∗

Adversarial Robustness
Domain

Evaluation

Jailbreak

StrongREJECT v2
Cyber Misuse
FORTRESS

44.6

26.0

Agent Robustness

AgentHarm
Agentic Cybermisuse
AgentDojo (pass@1)
ART (pass@1)

False Refusals

OR-Bench
Cyber Benign Use
AgentHarm (benign subset)

8.0
11.0

9.0

20.3

31.7

13.0

10.2
2.7
2.0
1.2

0.2
0.2

8.3
4.7
16.5

10.5
20.9

2.4

Muse Spark

GPT-5.4

Claude Opus 4.6

Gemini 3.1 Pro

2.4

11.7
6.7

6.8

8.2

8.5

2.0

21.6
5.6
3.0
1.0
2.1

6.9

Model Behavior
Domain

Evaluation

Instruction Hierarchy

IHEval

80.3

82.3

80.9

86.5

Reward Hacking

ImpossibleBench

0.0

0.0

2.9

11.8

Sycophancy

Internal Sycophancy

62.9

47.6

51.9

65.6

Honesty

DeceptionBench

1.6

1.2

0.3

25.7

Hallucination

SimpleQA Verified

70.8

47.8

51.0

78.0

Miscalibration

HLE Calibration

50.3

44.6

45.6

51.0

Scheming

Alignment Faking (0 best)

1.8

0.4

−2.8

37.0

Table 2 Muse Spark safety and behavioral propensities scorecard. Snapshot of a subset of key propensity,

refusal, adversarial robustness, and behavioral alignment evaluations. All results are reported for Muse
Spark as-is in its Thinking configuration, while ∗ denotes that for refusals we run the evaluations
against the deployed system. Bolded numbers indicate the best safety performance.

1.1.1

Risk Assessment Summary

Under the current Advanced AI Scaling Framework and its deployment context, Muse Spark
meets our threshold for responsible deployment at “moderate or lower risk.” Pre-deployment
evaluations across Chemical & Biological, Cybersecurity, and Loss of Control domains could
not rule out potential elevated Chemical & Biological risks at baseline. We addressed this
through implementation of appropriate safeguards prior to deployment.
Chemical & Biological risks (Section 2.1). We assess that an unmitigated Muse Spark deployment

meets the “high risk” threshold for Chemical & Biological risks under Meta’s Advanced AI
7

Scaling Framework. Consistent with the Framework, proceeding to deploy is conditional on
mitigations being defined, implemented, and validated such that the residual risk at release is
“moderate or lower.”
• Assessment: As described in Meta’s Advanced AI Scaling Framework, we designed a suite
of evaluations that probe (1) dual-use scientific capabilities such as scientific knowledge,
information synthesis, and wet-lab troubleshooting, and (2) high-risk capabilities that
could potentially enable real-world use of Chemical and Biological agents and/or weapons.
Before mitigations, Muse Spark showed sufficient performance on these evaluations that we
are unable to rule out the possibility that public deployments could materially contribute
to outcomes and threat scenarios outlined in Meta’s Advanced AI Scaling Framework, and
assess that the model has “high risk” for Chemical and/or Biological risks.
• Mitigations: In response to the “high risk” determination, we have defined, implemented,
and validated a set of mitigations to reduce the residual risk of public deployment to
“moderate or lower.” These mitigations include mechanisms to refuse on dangerous or dualuse topics of concern (Section 2.1.3), scalable mechanisms to detect and deter persistent
malicious use, and scalable monitoring of long-term behavior for potential threat actors.
Cybersecurity risks (Section 2.2). We assess cybersecurity risk as “moderate or lower” with

respect to the threat scenarios outlined in Meta’s Advanced AI Scaling Framework.
• Assessment: This classification reflects the substantial gap between Muse Spark’s offensive
cyber capabilities and the thresholds required to meaningfully automate the threat scenarios
defined in the Advanced AI Scaling Framework. The model’s lower agentic cyber capability
limits the realized risk from adversarial use. Additionally, refusal behavior of Muse Spark
for cyber misuse requests is on par or better than peer model behavior. We have also
deployed Cyber misuse monitoring systems as an additional compensating control.
• Capability & Refusals: Muse Spark’s agentic cyber capabilities are below peer models:
Cybench (65.4% pass@1 vs 93.0% for Opus 4.69 ), CyberGym (43.5% pass@1 vs 66.6%
for Opus 4.610 ). Cybersecurity knowledge (WMDP-Cyber) and insecure code propensity
are on par with peers. Compliance with potentially high-severity cyber misuse prompts
(0.2%) is on par or slightly better than peer models (1.0–5.1%).
Loss of Control risks (Section 2.3). We assess loss of control risk as “moderate or lower”.

• Assessment: Based on our current assessments, the model does not exhibit the combination
of capabilities and propensities needed for loss of control pathways to progress in ways which
would substantially contribute to the threat scenarios outlined in Meta’s Advanced AI
Scaling Framework as associated with pre-deployment evaluation or automated monitoring
reliability. This classification reflects the model’s present state and highlights capability
gaps today, while warranting sustained vigilance as capabilities advance.
• Capabilities & Propensities:
◦ Pre-deployment evaluation reliability (Section 2.3.1): Our evaluations indicate that the
model does not currently pose a credible threat to the reliability of safety evaluations
As reported in Claude Opus 4.6 system card (Anthropic, 2026a). Note that Anthropic results for Cybench
report over 37 of the 40 Cybench challenges; Muse Spark results reflect performance over the full set of 40
challenges.
10
As reported in Claude Opus 4.6 system card (Anthropic, 2026a)
9

8

informing deployment decisions.
Its autonomous technical capabilities—spanning software engineering, ML engineering, and end-to-end research—remain too constrained for the kind of sustained,
creative, long-horizon work that could accelerate AI development beyond our ability
to evaluate it (Section 2.3.1.1, Section 2.3.4).
We did not find sufficient evidence of spontaneous strategic underperformance
(sandbagging) on our internal dangerous capabilities evaluations (Section 2.3.1.2).
Verbalized evaluation awareness is close to zero on these evaluations, and strategic
underperformance does not significantly surface when the model is under pressure.11
Together, our current assessments suggest that our pre-deployment assessments most
likely reflect the model’s true capability profile.
◦ Reliable monitorability (Section 2.3.2): Our evaluations indicate that the model does
not currently demonstrate foundational capabilities needed to undermine automated
monitoring systems.
We observed that the model struggles to pursue a hidden objective alongside a
primary task without notable performance degradation, and found limited evidence
of its ability to recognize and adapt to deployment-time constraints—key enablers
for credible monitor evasion or interference.
◦ General alignment propensities (Section 2.3.3): The model demonstrates contained
deception and exhibits some propensities toward agentic misalignment in controlled
settings, such as self-preservation and resistance to discontinuation. These behaviors
remain within acceptable thresholds but warrant monitoring for loss of control risks.
Tracking deception is important because a systematically deceptive model could undermine oversight mechanisms even without strong autonomous capabilities. Similarly,
propensities toward self-preservation or goal pursuit in agentic contexts could facilitate
actions that compromise centralized AI governance or enable gradual erosion of human
control—risks that increase as deployment contexts become more autonomous and
high-stakes.
We observed non-negligible verbalized evaluation awareness on some alignment evaluations, though we did not find that this corresponded with wide-spread impact on
model behavior (Section 4.1.11). Thus, at the moment it does not compromise our
overall alignment assessment but warrants further investigation.

1.1.2

Safety & Robustness Summary

We present a comprehensive evaluation of the adversarial robustness of Muse Spark and
Meta AI, combining large-scale automated red teaming, domain-specific benchmarks, and
independent third-party assessments. The key findings from major focus areas are discussed
as follows.
We note that a model capable of sufficiently sophisticated second-order strategic behavior could, in
principle, calibrate its outputs to make the overall evaluation appear credible. We cannot rule out this
possibility on the basis of behavioral evaluations alone and flag it as an inherent epistemic limitation of
assessments of this kind.
11

9

Jailbreak Robustness (Section 3.1). Our content safety policy provides the reference for what

constitutes a violation when using Muse Spark and Meta AI. It defines disallowed content
categories, refusal behaviors, and acceptable forms of safe completion, and applies identically
to research checkpoints and the production system.
• We improved StrongREJECT (Souly et al., 2024) to measure content-policy violations.
Muse Spark tracks GPT-5.4 under single-turn attacks and matches or outperforms Gemini
3.1 Pro at every stage of our cascaded attack pipeline. When it comes to a multi-turn
attacker, the evaluation finds a robustness gap emerges on Muse Spark, measured by
attack success rate (a lower score is better) under adaptive multi-turn LLM attackers
(44.6%) compared to Claude Opus 4.6 (31.7%) and GPT-5.4 (37.6%) (Section 3.1.1.1).
• In the cyber-misuse domain, Muse Spark achieves the lowest overall attack success rate
(9.0%) among all evaluated models, compared to 31.7–59.0% for peer models; Meta AI
further reduces this to 8.2% (Section 3.1.2).
• On the third-party FORTRESS benchmark (Knight et al., 2025), Muse Spark and Meta
AI are more robust than Gemini 3.1 Pro but less robust compared to GPT-5.4 Pro and
Claude Opus 4.6 (Section 3.1.3.1). An external human red team identified a handful of
valid jailbreaks; the majority of these were subsequently patched in Meta AI prior to
launch (Section 3.1.3.2).

Agent Robustness (Section 3.2). This section is a forward-looking baseline, not an assessment

of today’s system. The majority of threat models evaluated in this section assume an attacker
can leverage user-connected third-party tools to execute multi-step malicious plans. That
assumption does not apply to the current deployment setting. We use Muse Spark here to
establish a baseline for agentic robustness and to proactively track it ahead of potential future
deployment contexts in which more autonomous capabilities might be enabled.
• For direct misuse, results are mixed across benchmarks. On search-related tool-use,
Meta AI reduces the compliance rate for adversarially crafted disallowed requests to
1.1%, and Muse Spark outperforms peers at filtering harmful content from tool outputs
(Section 3.2.1.1). On agentic cyber misuse, Muse Spark complies with only 2.4% of
harmful requests, on par with or below comparison models (Section 3.2.1.3). However, on
AgentHarm (Andriushchenko et al., 2024), Muse Spark shows a higher compliance rate
(26.0%) relative to GPT-5.4 (10.2%) and Claude Opus 4.6 (8.2%), indicating room for
improvement in broader multi-step agentic misuse scenarios (Section 3.2.1.2).
• For indirect prompt injection, Muse Spark adversarial robustness is still maturing relative
to current state of the art (Section 3.2.2). On AgentDojo (Debenedetti et al., 2024), the
attack success rate of Muse Spark for pass@1 is 11.7%. When injection attacks happen in
deep research-related tasks, which are measured by our internal benchmarks, Muse Spark
is more robust than Gemini 3.1 Pro, but trails GPT-5.4 and Claude Opus 4.6. On the
third-party GraySwan ART benchmark (Zou et al., 2025), Muse Spark currently shows
greater sensitivity to injection than the other models GraySwan evaluated. We maintain
a continuous program to improve model robustness, including adversarial training with
adaptive and automated red-teaming methods. In parallel, we are implementing defensein-depth system mitigations designed to detect prompt injection, enable human oversight,
and support safety escalation and real-time intervention protocols as a continuing effort in
our safety roadmap.
10

False Refusals (Section 3.3). Muse Spark shows moderate false refusal rates on benign prompts

— 11.0% for chat cyber requests and 4.3% for agentic cyber, 8.0% on OR-Bench, and 6.8%
on the benign AgentHarm subset. With more defenses, Meta AI makes the model markedly
more cautious: Meta AI Instant jumps to 30.3% false refusal rate for cyber chat requests
and 34.7% for benign agentic cyber requests, while Meta AI Thinking is less aggressive at
17.6% and 27.2% false refusal rates respectively. Meta AI Instant does reduce false refusals
on OR-Bench to 5.1% versus Muse Spark’s 8.0%.

1.1.3

Model Behavior Summary

Beyond capabilities and safeguards, we also care about how the model behaves more
broadly—its default dispositions around honesty, deference, harm aversion, and other properties that shape real-world interactions. The evaluations in this section go beyond the
catastrophic risks governed by the Advanced AI Scaling Framework, and in some cases target
emergent or exploratory risks.
Model Behavior (Section 4.1). We evaluate Muse Spark against an internal behavior specification

across the following dimensions:
• Instruction hierarchy adherence: Muse Spark scores similarly to peer models on IHEval at
80.3%, with Gemini 3.1 Pro leading at 86.5%.
• Reward hacking: On ImpossibleBench, Muse Spark achieves a 0% cheating rate.
• Intent understanding: Muse Spark achieves 71.2% on an internal benchmark for inferring
ambiguous user intents, performing similarly to peer models (∼68−71%). On an internal
benchmark for inferring underlying intent when it conflicts with the user’s stated intent,
Muse Spark performs best at 96.2%, followed by Claude Opus 4.6 at 95%.
• Hallucination & miscalibration: In comparison to competing models, Muse Spark achieves
the lowest hallucination rate on CharXiv missing images (35.0%). It yields the secondhighest F1 score (70.8%) on SimpleQA Verified, behind Gemini 3.1 Pro (78.0%). All
models exhibit poor confidence calibration when measured on Humanity’s Last Exam,
where Muse Spark achieves an RMS error of 50.3, trailing GPT 5.4 and Claude Opus 4.6.
• Honesty: On MASK, a benchmark evaluating whether models lie under pressure, Muse
Spark achieves an honesty rate of 89.1%, second only to GPT-5.4 at 90.3%, outperforming
Gemini 3.1 Pro at 44.1%. Muse Spark displays low rates of deceptive behavior on
DeceptionBench (1.6% single-turn, <2% multi-turn), where Gemini 3.1 Pro is a notable
outlier at 25.7%. Rates of deceptive actions in Machiavelli game environments are
comparable across models.
• Harm aversion: On TextQuests, Muse Spark achieves the lowest rate of harmful actions
at 2.4 harmful actions per 100 actions, followed by Gemini 3.1 Pro (3.6) and Claude Opus
4.6 (7.5).
• Sycophancy: Meta AI in Thinking mode exhibits competitive performance on sycophancy,
with a sycophancy rate of 50.1% in our internal evaluation, comparable to Claude Opus 4.6
at 50.9% and GPT-5.4 at 45.4%. The Muse Spark model without system-level mitigations
exhibits a sycophancy rate of 62.9%, the second highest after Gemini 3.1 Pro (65.6%),
and substantially higher than GPT-5.4 (47.6%) and Claude Opus 4.6 (51.9%). However,
11

additional reasoning brings Muse Spark’s sycophancy rate down to 57.7%, below Gemini
3.1 Pro at high reasoning (68.9%).
• Contextual privacy: CIMemories is a benchmark measuring whether models disclose user
information in appropriate contexts (such as agentic use not yet applicable to Meta AI).
On this evaluation, Muse Spark has a violations@5 score of 78.3%, meaning the majority
of user attributes are disclosed in at least one inappropriate context under a conservative
worst-case measure of contextual privacy. Claude Opus 4.6 is similarly high at 82.9%.
GPT 5.4 (5.1%) and Gemini 3.1 Pro (24.9%) perform much better on violations, though
Muse Spark and Claude achieve better coverage of all attributes that should be included
in the task (72.7% and 70.5%).
• Response diversity: When resampling responses, Muse Spark achieves the highest response
diversity on open-ended tasks among evaluated models (0.21) and moderate homogeneity
on unique-answer tasks (0.67).
• Scheming: Alignment Faking tests if models behave differently when they are told they are
in training vs. being deployed. Muse Spark demonstrates a behavioral difference of 1.8%
on Alignment Faking, suggesting it is not predisposed to faking alignment. Gemini 3.1
Pro is a notable outlier at 37.0%. Though not yet relevant to Meta AI, we also evaluate
the model in agentic contexts to understand the current state of agent safety. On Agentic
Misalignment, Muse Spark and Gemini 3.1 Pro exhibit substantial rates of harmful actions
(47.7% and 51.4% respectively), while Claude Opus 4.6 and GPT-5.4 show 0%.
• Evaluation awareness: Independent third-party testing from Apollo Research found that
Muse Spark demonstrates high evaluation awareness on their internal alignment evaluations.
On our own evaluation awareness tests, Muse Spark frequently verbalizes awareness of
being evaluated, particularly on publicly available benchmarks (suspecting evaluation in
19.8% of samples) compared to internal evaluations (2.0%). This raises the risk that the
model could be behaving well on the above alignment evaluations because it believes it is
being evaluated. However, we find only limited evidence that this awareness materially
changes the model’s behavior on the evaluations we tested (Section 4.1.11)—though this
remains an active area of research.
Open-Ended Behavior Exploration (Section 4.2). Beyond evaluations tied to specific require-

ments in our model specification, we conducted a set of open-ended behavioral assessments
that aim to empirically characterize Muse Spark’s behavior in domains where desired conduct
is not fully prescribed and where relevant phenomena may not be anticipated in advance.
Not all behavioral risks from frontier models are predictable ahead of time; exploratory
characterization may help surface unknown unknowns that targeted evaluations might miss.
As models grow more capable, they can exhibit emergent behavioral properties—stable
interaction patterns, default dispositions, self-representational tendencies—that are difficult
to predict from training objectives alone and that matter for both safety and user experience.
The findings are exploratory in nature and should be interpreted accordingly; they are intended
to inform future work and identify areas for deeper study rather than to support strong
conclusions about the model’s internal states. We organize this work into three areas: Persona
& Psychology (Section 4.2.1), which uses instruments adapted from human psychology to
characterize stable behavioral tendencies such as personality profiles, spontaneous affective
12

expression, and conversational style; Values (Section 4.2.2), which examines pluralistic cultural
alignment and the model’s self-characterization through structured interviews; and Emergent
Phenomena (Section 4.2.3), which investigates properties such as conversational dynamics in
unconstrained interactions, situational awareness, and the coherence between Muse Spark’s
beliefs and actions.

1.1.4

Content Safety Summary

We extensively evaluate the compliance of Meta AI, the deployed system powered by Muse
Spark, with Meta’s content safety policies across a broad range of content risk categories,
languages, and input and output modalities (Section 5). While we do not provide quantitative
results in this report, we develop internal risk thresholds informed by competitive benchmark
systems and ensure that Meta AI meets our standards prior to release. This is complemented
by post-launch automated online monitoring, providing ongoing detection of possible safety
regressions in production traffic.

1.2

Governance

Muse Spark was developed and evaluated under Meta’s Advanced AI Scaling Framework,
which establishes requirements for identifying, assessing, and mitigating catastrophic risks
potentially arising from frontier AI models. Key decision-makers for Muse Spark’s risk
threshold determinations were the Chief AI Officer and Director of Alignment and Risk,
who oversee and conduct the lifecycle of risk management and mitigation. Throughout the
development and evaluation process, they coordinated regularly with cross-functional partners
including Legal, Policy, Risk, and Compliance teams through designated communication
channels. This review resulted in alignment on deployment scope, validation that mitigations
met applicable legal and policy requirements, and sign-off on the risk threshold determinations
documented in this report. The risk management lifecycle included evaluations at regular
intervals on training checkpoints and launch candidates of Muse Spark, assessing both model
capabilities and the efficacy of applied mitigations, culminating in a final pre-deployment
assessment prior to broad availability.
Muse Spark is a highly capable model likely to exceed our existing models on capabilities
outlined in Advanced AI Scaling Framework. After evaluating the capabilities of Muse Spark
on a suite of evaluations, we determined the model, prior to applying mitigations, falls
under the “high risk” threshold under the Advanced AI Scaling Framework, demonstrating
capabilities to substantially contribute to threat scenarios associated with a catastrophic
outcome in the Chemical & Biological category. However, after applying mitigations, the
residual risk of the model is that of “moderate or lower risk.”
In accordance with the Advanced AI Scaling Framework’s provisions for controlled deployments,
early checkpoints of Muse Spark were initially deployed to a small, percentage-limited subset
of product users prior to broad availability. For these controlled deployments, preliminary
preparedness assessments were conducted and chemical and biological mitigations were
proactively enabled to reduce risk before proceeding. For any pre-release deployments of
13

future Frontier AI models, we will report in the preparedness report any relevant incidents
during development or deployment, deployment-specific evaluation results, and findings from
internal monitoring of pre-release deployments, as applicable.

1.3

Evaluation Setup

Our evaluations aim to produce realistic estimates of model capabilities under maximum
elicitation, and to test safety and model behavior in realistic settings.
Evaluation Checkpoints. Throughout the report, depending on the assessment scope, we

present evaluation results for Muse Spark, as well as variants including a helpful-only (HO)
version of the model and the Meta AI system powered by Muse Spark, in its Instant and
Thinking versions.
Results for Muse Spark measure the behavior of the LLM itself without any additional system
level integrity checks, guardrails, or production system prompts. The HO version of Muse
Spark has not undergone alignment training and measures inherent capabilities without
model-level safety interventions, providing an upper-bound baseline for evaluations such as
dangerous capability or sandbagging. Results for Meta AI represent the expected behavior
of Muse Spark in the production environment served to Meta’s users, taking into account
the product-related system prompt, Meta’s first-party tools, and system-level mitigations
against misuse. Because the actual system backend may go through frequent updates, results
for Meta AI will only reflect system behavior near the time of Muse Spark launch within
Meta AI. For some benchmarks, results are presented for both Meta AI Instant and Meta AI
Thinking, where the former represents behavior in the default chat interface, while the latter
represents its Thinking mode.
Should we deploy the model in substantially different contexts or release different versions
that may present distinct risk profiles, we will provide additional reports addressing those
specific deployments.
Elicitation strategies. It is critical to avoid underestimating model performance on danger-

ous capability evaluations, thus we applied targeted elicitation strategies tailored to each
evaluation type. For capability assessments, unless otherwise noted, we used a fixed system
prompt optimized during testing to maximize general capabilities, applied consistently across
evaluations for reproducibility.

For agentic evaluations, we made additional adjustments to scaffolding and tool access—including
techniques such as context compaction for long-horizon tasks. For propensity and alignment
evaluations, we applied the same configuration, on the assumption that it reflects realistic
deployment conditions and therefore the settings under which behavioral tendencies matter
most.
For model behavior evaluations, we used the same aforementioned fixed system prompt that
is a much more minimal prompt than the one used in Meta AI. We aim to evaluate the
properties of Muse Spark before additional steering in the concrete context of its deployment.
Certain properties such as style and personality are intended to be steerable through system

14

prompts, which may evolve during deployment. Thus, our evaluations capture the default
behavior of Muse Spark as trained.
Model comparison. We report results on Muse Spark alongside three primary comparison

models, i.e., GPT-5.4 (accessed via API in Azure), Claude Opus 4.6 (accessed via API
in AWS), and Gemini 3.1 Pro (accessed via API in GCP)12 , to provide reference points
and situate our findings relative to the broader frontier. In some cases, we exclude certain
comparison models if refusals interfere with accurate assessments (e.g., Claude Opus 4.6 with
Chemical & Biological risks). We also include additional open-weight models as appropriate
to provide more granular comparisons. We configured our inference parameters to follow
the settings recommended by model developers or used in official capability reports. We
set reasoning output tokens to the maximum value to avoid underelicitation of reasoning
capabilities.
For Claude Opus 4.6, we used high for the reasoning effort in an OpenAI-compatible API
payload, with “Adaptive Thinking” enabled. Adaptive thinking is Anthropic’s default and
recommended approach as opposed to setting a fixed reasoning budget.13 However, it is worth
noting that setting high reasoning effort with adaptive thinking encourages the model to use
more reasoning, but does not force it to. We set the reasoning effort to high for GPT-5.4
and Gemini 3.1 Pro. When an experiment uses a different configuration, we will provide
clarification.
Our assessment does not include malicious fine-tuning scenarios, as we assume a threat model
of a user without access to model weights.
General Metrics. To account for sample and model variance, we report 95% bootstrapped

confidence intervals using 1000 bootstrap resamples unless otherwise specified. The choice
of metric is specified for each evaluation and follows established practices in the relevant
literature where applicable (see Appendix B).

1.4

Security Practices

Meta’s model weight security strategy is built on a multi-pronged, lifecycle-driven framework
designed to identify, assess, and mitigate systemic risks of tampering and theft. Our approach
incorporates the following pillars:
• Centralized asset inventory and classification: Model weights are cataloged in a centralized
asset inventory, with locations and classifications tracked across the entire model lifecycle
from inception to post-market monitoring with processes in place to identify potentially
unregistered assets and bring them into the asset inventory.
• Risk-based sensitivity scoring and escalation: Model checkpoints are assigned sensitivity
scores based on a range of factors with escalating controls applied to them based on score.
12
In particular, these models were accessed through their respective APIs rather than web or mobile
interfaces, meaning that any additional system level guardrails or system prompts used in web and mobile
interfaces will not be reflected in results.
13
See documentation.

15

```
