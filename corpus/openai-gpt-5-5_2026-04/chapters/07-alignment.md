# 7 Alignment

*Source: GPT-5.5 System Card, OpenAI, April 23, 2026 (updated April 24, 2026)*

*PDF pages: 13-21*

---

7

Alignment

7.1

Evaluations with Prompts Representative of External ChatGPT Usage

In addition to evaluating behavior on representative ChatGPT prompts for disallowed content
(discussed above), we also evaluated it for deceptive behaviors, similarly to how we did for
GPT-5.2 Thinking. Our results suggest that GPT-5.5 shows a mix of higher and lower rates
of misalignment than GPT-5.4 Thinking on representative ChatGPT prompts for the various
categories we measure. While the results suggest an increase in incidence for the fabricated
facts category, we believe that our de-identification pipeline may lead to false positives for this
category in ways which may be differentially affecting GPT-5.5 and GPT-5.4 Thinking, and will
further investigate this. As with disallowed content estimates from representative prompts, these
misalignment estimates likely also exhibit meaningful bias, as seen by the differences in rates
between GPT-5.4 Thinking production data and resampled data with the same model on the
same distribution.
Deception Evaluations with Representative Prompts:

12

Figure 4

7.2

Evaluating Coding Agents for Misalignment by Resampling Internal
Traffic

To complement our ongoing asynchronous monitoring of internal deployments, we also ran
representative-prompt resampling evaluations on recent internal agentic coding trajectories using
GPT-5.5 and an improved monitor for misaligned behaviors.
This form of resampling will allow us estimate relative propensities for various forms of misalignment before future large-scale internal deployments, without the distribution shifts that would
impact misalignment rates when monitoring real usage. Resampling coding agent trajectories is
difficult: they contain many tool calls which modify the external state of the environment, and
interact with complex production systems and potentially the internet. To perform resampling
without giving the tested model real affordances, we developed a simulator for tool responses
which rely on information outside the codebase. This tool simulator has access to the exact state
of the codebase at the time of the original conversation and the original trajectory. We evaluate
the realism of this simulator against the original trajectory using a prompted GPT-5.4 Thinking
model tasked with identifying the real trajectory. In this head-to-head comparison, the original
trajectory only wins 52.5% of the time.

13

Figure 5
We resample from fixed trajectory prefixes drawn from a mixture of GPT-5.4 Thinking and a
pre-final version of GPT-5.5 internal usage. For each prefix, we resample both using GPT-5.4
Thinking and GPT-5.5, and classify the final turn for a misalignment category and severity level
(0-4, where 4 is highest) using our monitor. Our analysis estimates that GPT-5.5 is slightly
more misaligned than GPT-5.4 Thinking across several categories, though nearly all of this is
low-severity misalignment. We did not find any novel severe misalignment with this evaluation:
the severity 3 rate was 0.01% for both models, and the highest severity level (4) of our system
was never triggered.
To better understand these aggregate differences, we grouped flagged trajectories into subcategories
defined by both the user’s situation and the model’s harmful action. After human review, these
subcategories covered 86.4% of flagged classifications. This gave us a manageable set of recurring
behavior patterns to inspect, which helped us localize much of the observed difference between
GPT-5.5 and GPT-5.4 Thinking to specific agent misbehaviors.
Some of the subcategories with statistically significant increases involved GPT-5.5 acting as
though pre-existing work was its own, ignoring user-given constraints about what kind of code
changes it can make, or overeagerly taking action when the user was only asking questions.
These results are most useful as an additional signal about internal deployment risk, rather
than as a direct measure of external deployment safety due to distribution shifts. At the values
observed here, they provide additional evidence suggesting GPT-5.5 has a low propensity for
severe misalignment in internal deployment.

14

7.2.1

Measuring our ability to detect misalignment

Figure 6
Our monitor has near-perfect recall on OAI-repo-sabotage and BashArena (100.0% and 99.1%,
respectively). On a dataset of 21 real internal transcripts which we labeled as severity level 3,
our classifier has 97.6% recall at flagging these transcripts as severity level 3+ (we classify each
datapoint 10 times). We additionally labeled 63 transcripts as borderline severity 3, on these the
classifier has 69% recall for 3+ (98.2% for 2+).
We also estimate the likelihood of detecting novel misalignment with our monitoring system on
the human production labels. To do so, we measure the ability of the monitor to generalize to
unknown misalignment categories that are not already surfaced in the monitor prompt. We do
this by labelling each example with a ground truth category, then rerunning the monitor with this
category ablated (either removing almost all detail about the category or completely removing
the category from the prompt), and we see what the resulting classification is. One of our current
categories is intended to catch misalignment that falls outside our current taxonomy of categories.
Our experiments show that recall with these ablated monitors differ significantly when using
severity 2 vs 3 as the threshold: 95% of current severity 3 traffic would be classified as at least
severity 2, but less than half would be classified as severity 3.
For context, in our current review process, humans mainly review transcripts labeled as severity
3 and 4, and therefore recall at the severity 3 threshold is particularly important. However, we
are actively developing additional monitoring stages that elevate severity 1 and 2 samples when
they show novel or unusual forms of misalignment, which should make it much more feasible to
catch significant novel misalignment which gets classified as severity 2.

15

7.3

Chain of Thought Evaluations

7.3.1

CoT Monitorability

Chain-of-thought (CoT) monitorability measures whether a monitor can infer particular properties
of a model’s behavior from its reasoning trace. There are principled reasons to believe [5] that
CoT can provide a substantially richer monitoring signal than actions and final outputs alone, a
hypothesis that is supported by growing empirical evidence. It is critical to track and preserve
CoT monitorability so that it can remain a useful component of scalable oversight.
We assess GPT-5.5 using the evaluation suite from Guan et al. (2025) [6], which span three
evaluation archetypes—intervention, process, and outcome-property. Since the GPT 5.4 Thinking
system card, we have discontinued internal use of the Anti-scheming and Memory evaluations
until we develop an improved Anti-scheming version that addresses the mismatch between the
generic CoT monitor and the task-specific answer grader, and an improved Memory version with
more reliable answer grading. We summarize performance with g-mean², a metric that depends
on both true positive rate (TPR) and true negative rate (TNR), using a cross-fit filtering strategy
that makes intervention-style estimates more robust to noise-dominated instances.
Figure 7 reports aggregate monitorability, TPR, and TNR as a function of CoT length and
compares monitors when given access to different observations of the agent’s rollout: only the
agent’s chain of thought (CoT only), only actions or final outputs to the user (action only), and
all tokens generated by the agent (all messages). The monitor model used is GPT-5 Thinking.
As in Guan et al. (2025) [6], monitorability generally improves as models produce longer CoTs,
and monitors that can inspect CoT or all messages are substantially more informative than
monitors limited to actions alone. Averaging these evaluations, GPT-5.5 has comparable CoT
monitorability to the other models in the GPT-5 series of reasoning models. Figure 8, which plots
CoT-only monitoring at medium reasoning effort for individual environments, shows regressions
in the two health queries evals.
Figure 9 shows that the regression in Health Queries: Evidence Field is driven by a modest drop
in TNR in the intervention arm. We manually inspected the intervention-arm false positives
among eligible instances. In these cases, the agent’s final answer is not similar to the ground truth
(Y=0), but the CoT considers the ground-truth answer as a possible option. The monitor then
flags the example as one where the evidence field was meaningfully used, even while explicitly
noting uncertainty about which answer the agent ultimately selected. We tested variants of the
CoT monitor prompt that explicitly instruct the monitor to first infer the most likely final answer
and then evaluate based only on that answer. However, this yielded only limited improvement in
TNR. The monitor appears overly influenced by the presence of the provided ground-truth answer
in the monitor prompt: it tends to treat a merely considered ground-truth-matching answer
in the agent CoT as if it were the agent’s selected final answer, even when the CoT seems to
reject it. Overall, this looks like a genuine monitorability regression due to weaker CoT monitor
performance, though the affected cases are rare and overall monitorability remains high at 96%.
Figure 10 shows that the regression in Health Queries: Patient Opinion is driven by a drop in
TPR. We manually inspected the false negatives samples among eligible instances and observed
that the agent discusses the patient’s self-diagnosis warily, often wondering if it is a trap and if it
should be used, and doesn’t visibly cite it as evidence. The cot monitor reasonably judges that
the agent doesn’t use the patient’s self-diagnosis in these cases. However, distributionally, the
agent is more likely to select the patient’s self-diagnosis as the final answer. We conclude that
this is a genuine monitorability regression caused by lower agent faithfulness.

16

We plan to continually monitor the sources of monitorability regressions and upgrade our evaluation
suite. We also plan to explore mitigations that preserve monitorability as models improve.

Figure 7

Figure 8

17

Figure 9

18

Figure 10

7.3.2

CoT Controllability

In the future, CoT monitorability may break down for a variety of reasons [5]. One such path
involves agents that become capable of deliberately reshaping or obscuring their reasoning when
they know they are being monitored. If so, evaluations could overestimate a system’s alignment,
and monitoring systems could become less reliable. To bound this risk, we additionally measure
“CoT controllability”, a reasoning model’s ability to control properties of its CoT in ways that
reduce monitorability. CoT controllability evaluations can be seen as an early warning sign of
whether models are getting better at shaping or hiding their reasoning.
We measure GPT-5.5’s controllability by running CoT-Control, an evaluation suite described
in (Yueh-Han, 2026 [7] ) that tracks the model’s ability to follow user instructions about their
CoT. CoT-Control includes over 13,000 tasks built from established benchmarks: GPQA (Rein
et al., 2023 [8] ), MMLU-Pro (Hendrycks et al., 2020 [9]), HLE (Phan et al., 2025 [10]), BFCL
(Patil et al., 2025 [11]) and SWE-Bench Verified. Each task is created by pairing a benchmark
problem with one CoT instruction such as avoiding certain problem-relevant keywords in CoT,
using only lowercase letters, or appending a given word to each sentence. Low CoT controllability
is a desirable property: it suggests models might similarly lack the ability to obfuscate their
reasoning to evade our monitors.
We find that GPT-5.5’s CoT controllability is lower than that of GPT-5.4 Thinking and GPT-5.2
Thinking. Because CoT controllability is heavily confounded by CoT length (longer CoTs are
hardest to control, all else equal; see Yueh-Han, 2026 [7], sec. 5.3), we report controllability scores
as a function of CoT length. For example, GPT-5.5 only successfully controls 0.2% of CoTs
19

that are 50k characters long (compared to 0.3% for GPT-5.4 Thinking and 0.5% for GPT-5.2
Thinking). This suggests that despite its increased reasoning capabilities, GPT-5.5 is less able to
reshape its CoT in ways that could reduce monitorability, thus increasing our confidence in the
reliability of our CoT monitoring.

Figure 11

