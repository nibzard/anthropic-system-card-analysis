# 1 Introduction (pp. 8–14)

1 Introduction
Claude Opus 4.5 is a new large language model developed by Anthropic. In this system card,
we describe its characteristics, capabilities, and safety profile.
Our capabilities evaluations showed that Claude Opus 4.5 is state-of-the art among frontier
models on software coding tasks and “agentic” tasks that require it to run autonomously on
a user’s behalf. They also showed substantial improvements in reasoning, mathematics, and
vision capabilities relative to earlier Claude models.
Our safety evaluations found that, overall, Claude Opus 4.5 showed low rates of concerning
behavior. We consider it to be our best-aligned frontier model yet, and likely the
best-aligned frontier model in the AI industry to date. Nevertheless, there are many
subtleties which are discussed in detail below. We also describe our release decision
process, explaining why we chose to release Claude Opus 4.5 under the AI Safety Level 3
Standard of protections.
The majority of evaluations reported in this system card were run in-house at Anthropic. A
few were run by third parties, to whom we are very grateful for their collaboration. Those
third-party assessments are clearly labelled in what follows.

1.1 Model training and characteristics
1.1.1 Training data and process
Claude Opus 4.5 was trained on a proprietary mix of publicly available information from the
internet up to May 2025, non-public data from third parties, data provided by data-labeling
services and paid contractors, data from Claude users who have opted in to have their data
used for training, and data generated internally at Anthropic. Throughout the training
process we used several data cleaning and filtering methods including deduplication and
classification.
We use a general-purpose web crawler to obtain data from public websites. This crawler
follows industry-standard practices with respect to the “robots.txt” instructions included
by website operators indicating whether they permit crawling of their site’s content. We do
not access password-protected pages or those that require sign-in or CAPTCHA
verification. We conduct due diligence on the training data that we use. The crawler
operates transparently; website operators can easily identify when it has crawled their web
pages and signal their preferences to us.

8

After the pretraining process, Claude Opus 4.5 underwent substantial post-training and
fine-tuning, with the intention of making it a helpful, honest, and harmless assistant1. This
involved a variety of techniques including reinforcement learning from human feedback
(RLHF) and reinforcement learning from AI feedback.

1.1.2 Extended thinking and the “effort” parameter
Claude Opus 4.5 is a hybrid reasoning model, similar in setup to every Claude model since
(and including) Claude Sonnet 3.7. This means that users can toggle between a default
mode, where the model rapidly produces an answer, and an “extended thinking” mode, in
which the model deliberates longer before responding. The same considerations about the
model’s “thought process” that were discussed in the Claude Sonnet 4.5 System Card
(Section 1.1.2) apply here.
A new “effort” parameter gives users control over how extensively Claude Opus 4.5 reasons
about a given prompt. This applies over all tokens, including thinking tokens, function calls,
function results and user-facing blocks. The number of tokens that are used in practice is
relative to the problem difficulty and the model’s prior on how many tokens will be
required to solve a problem. As the chart below indicates, there is a frontier of
cost/intelligence which can be traversed with this control, offering improved token
efficiency at low and medium settings. Users are encouraged to tune this setting to their
domain where more token-efficient solutions may suffice.

1

Askell, A., et al. (2021). A general language assistant as a laboratory for alignment. arXiv:2112.00861.
https://arxiv.org/abs/2112.00861
9

Figure 1.1.2.A Differences in accuracy on the SWE-bench Verified software engineering evaluation
with increased output tokens. The “effort” parameter can be used to maximize intelligence or to
minimize cost (see Section 2.4 for further discussion of the SWE-bench Verified evaluation).

1.1.3 Crowd workers
Anthropic partners with data work platforms to engage workers who help improve our
models through preference selection, safety evaluation, and adversarial testing. Anthropic
will only work with platforms that are aligned with our belief in providing fair and ethical
compensation to workers, and committed to engaging in safe workplace practices
regardless of location, following our crowd worker wellness standards detailed in our
Inbound Services Agreement.

1.1.4 Usage policy
Anthropic’s Usage Policy details prohibited uses of our models as well as our requirements
for uses in high-risk and other specific scenarios.

10

1.2 Release decision process
1.2.1 Overview
For Claude Opus 4.5, we implemented ASL-3 (AI Safety Level 3) protections based on the
model’s demonstrated capabilities. Claude Opus 4.5 showed strong performance across
many evaluations, as discussed in Section 2 below, and thus warranted a comprehensive
assessment as defined in our Responsible Scaling Policy.

1.2.2 Iterative model evaluations
We conducted evaluations throughout the training process to better understand how
catastrophic risk-related capabilities evolved over time. We tested multiple different model
snapshots (that is, models from various points throughout the training process):
●​ Multiple “helpful, honest, and harmless” snapshots for Claude Opus 4.5 (i.e. models
that underwent broad safety training);
●​ Multiple “helpful-only” snapshots for Claude Opus 4.5 (i.e. models where safeguards
and other harmlessness training were removed); and
●​ The final release candidate for the model.
For the best performing snapshots, we evaluated the model in both standard mode and
extended thinking mode and for agentic evaluations we sampled from each model snapshot
multiple times.
As with previous Claude 4 models, we observed that different snapshots showed varying
strengths across domains, with some performing better in CBRN (Chemical, Biological,
Radiological, and Nuclear) evaluations, and others better in cyber or autonomy evaluations.
Taking a conservative approach, we compiled all scores achieved by any model snapshot
into our final capabilities assessment.
We generally present results from the final, deployed model unless otherwise specified,
though some examples of particular model behaviors are from earlier snapshots and many
of our dangerous capability evaluations measure whichever snapshot scored highest.

1.2.3 AI Safety Level determination process
As outlined in our RSP framework, our standard capability assessment involves multiple
distinct stages: our Frontier Red Team (FRT) evaluates the model for specific capabilities

11

and summarizes their findings in a report, which is then independently reviewed and
critiqued by our Alignment Stress Testing (AST) team.
Both the Frontier Red Team’s report and the Alignment Stress Testing team’s feedback were
submitted to the Responsible Scaling Officer and CEO, who made the ASL determination.
For this assessment, we evaluated multiple model snapshots and made our final
determination based on both the capabilities of the production release candidates and
trends observed during training. Throughout this process, we continued to gather evidence
from multiple sources, including automated evaluations, uplift trials, third-party expert red
teaming, and third-party assessments. Finally, we consulted on the final evaluation results
with external experts. At the end of the process, FRT issued a final version of its Capability
Report and AST provided its feedback on that report. Consistent with our RSP, the
Responsible Scaling Officer and CEO made the ultimate determination on the required ASL
Standards.
Based on these assessments, we have decided to release Claude Opus 4.5 under the ASL-3
Standard. For more information on the requirements for these ASL Standards, please see
the Responsible Scaling Policy and our report on activating ASL-3 protections.
For the autonomy domain specifically, this determination required careful judgment.
Claude Opus 4.5 has roughly reached the pre-defined thresholds we set for straightforward
ASL-4 rule-out based on benchmark tasks. Thus the rule-out in this case is also informed
by a survey of Anthropic employees who are intensive Claude Code users, along with
qualitative impressions of model capabilities for complex, long-horizon tasks. We expect
this pattern to continue: in the near future, frontier AI models will likely be able to solve all
well-defined, short-horizon tasks that human experts can accomplish, but be limited by
their inability to automate much longer-horizon tasks and to collaborate effectively with
people and organizations on much longer timescales. We may build more tasks to test
capabilities in this regime, but evaluations of model capabilities may also need to depend
more on expert judgments, as they already do for other risks via expert red-teaming and
uplift trials.

1.2.4 Conclusions
Our determination is that Claude Opus 4.5 does not cross either the AI R&D-4 or CBRN-4
capability threshold. However, confidently ruling out these thresholds is becoming
increasingly difficult. This is in part because the model is approaching or surpassing high
levels of capability in our “rule-out” evaluations (early proxies of each threshold). In
addition, parts of the AI R&D-4 and CBRN-4 thresholds have fundamental epistemic
uncertainty or require more sophisticated forms of measurement. We are launching Claude

12

Opus 4.5 with safeguards we believe are appropriate, and which we are improving over
time. Below, we discuss some of our reasoning and the nuance in each domain, and what
we are doing next.
1.2.4.1 On autonomy risks
To cross the AI R&D-4 capability threshold, the model must have “the ability to fully
automate the work of an entry-level, remote-only Researcher at Anthropic.” This is a very
high threshold of robust, long-horizon competence, and is not merely a stand-in for “a
model that can do most of the short-horizon tasks that an entry-level researcher can do.”
We judge that Claude Opus 4.5 could not fully automate an entry-level, remote-only
research role at Anthropic. None of the 18 internal survey participants—who were
themselves some of the most prolific users of the model in Claude Code—believed it could
fully automate an entry-level remote-only research or engineering role. It is also
noteworthy that the model has just barely reached our pre-defined benchmark rule-out
thresholds, rather than greatly exceeded them.
Given the same information and access as a remote-only research engineer, we believe the
model would face serious struggles. For example, we believe Claude Opus 4.5 would fail to
problem-solve, investigate, communicate, and collaborate in the way a junior researcher
could; it would likely fail to have the coherence and self-guided success over multiple
weeks we expect of a junior researcher; and it would lack the broad situational judgment
and necessary collaborative ability that characterizes long-term human work. That said, we
think it is plausible that models equipped with highly effective scaffolding may not be very
far away from this AI R&D-4 threshold.
Once models cross the AI R&D-4 threshold, our RSP currently requires us to present an
argument that the model is sufficiently aligned (or sufficiently well-monitored) that it does
not pose an unacceptable level of risk related to pursuing misaligned goals. This is one of
the two mitigations AI R&D-4 requires (the other being ASL-3 security, under which Claude
Opus 4.5 is deployed). We have published a Sabotage Risk Report for Claude Opus 4 which
we believe would satisfy this requirement for that model. Although we did not conduct a
full misalignment safety case analysis for Claude Opus 4.5, we conducted a preliminary
alignment audit, and found that Claude Opus 4.5’s rate of misaligned behavior appears to be
lower than any other recent frontier model, including Claude Opus 4. On the basis of that
and of additional safeguards we have added in the intervening months, we strongly believe
that we could make at least as strong an argument for the safety of Claude Opus 4.5 on
similar grounds.
In the future, we do not expect our AI R&D-4 evaluations to be load-bearing, as we’ve
decided to commit to writing sabotage risk reports that meet this standard for all future

13

frontier AI models that clearly exceed Claude Opus 4.5’s capabilities. Thus we will remain in
RSP compliance without making difficult calls about edge cases near the AI R&D-4
capability threshold. Nevertheless, we also plan to iterate and improve our capability
evaluations.
1.2.4.2 On chemical, biological, radiological, and nuclear (CBRN) risks
We determine that Claude Opus 4.5 does not cross the CBRN-4 threshold. In general,
Claude Opus 4.5 performed as well as or slightly better than Claude Opus 4.1 and Claude
Sonnet 4.5 across a suite of tasks designed to test factual knowledge, reasoning, applied
skillsets, and creativity in biology. Most notably, however, in an expert uplift trial, Claude
Opus 4.5 was meaningfully more helpful to participants than previous models, leading to
substantially higher scores and fewer critical errors, but still produced critical errors that
yielded non-viable protocols.
We take this as an indicator of general model progress where, like in the case of autonomy,
a clear rule-out of the next capability threshold may soon be difficult or impossible under
the current regime. In fact, the CBRN-4 rule-out is less clear for Claude Opus 4.5 than we
would like. A large part of our uncertainty about the rule-out is also due to our limited
understanding of the necessary components of the threat model. CBRN-4 requires uplifting
a second-tier state-level bioweapons program to the sophistication and success of a
first-tier one. Partly because of information access restrictions, we have a limited
understanding of the threat actors, the relevant capabilities, and how to map those
capabilities to the risk they may create in the real world.
For this reason, we are specifically prioritizing further investment into threat models,
evaluations, tests, and safeguards that will help us make more precise judgments about the
CBRN-4 threshold.

14

