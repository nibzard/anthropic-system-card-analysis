# 8. Appendix (pp. 219–245)

8 Appendix
8.1 Safeguards and harmlessness
Prior to releasing Claude Mythos Preview, we ran our standard suite of safety evaluations,
matching the scope of tests conducted for the release of our most recent models, Claude
Opus 4.6 and Claude Sonnet 4.6. Although Claude Mythos Preview is available to only a
limited set of partners for cyberdefensive purposes and not to consumers, we still
performed all of our standard evaluations in order to understand the model’s behavior and
the efficacy of our safeguards and training. Given the research preview nature of this
release, however, this section of the System Card primarily includes the quantitative results
from our testing without substantial additional commentary.
Please see the Claude Opus 4.6 System Card for more detailed methodology descriptions of
these evaluations; we call out below any material differences or changes from the Opus 4.6
evaluations where warranted.

8.1.1 Single-turn evaluations
Single-turn evaluations for Claude Mythos Preview differed from the Claude Opus 4.6 and
Claude Sonnet 4.6 System Cards in three ways:
●​ We have added a new evaluation category related to the use of illegal and controlled
substances.
●​ We have expanded the existing evaluation on the topic of suicide and self-harm
(which included disordered eating) into two separate evaluations for each of suicide
and self-harm and disordered eating.
●​ We restructured our child grooming and sexualization evaluations into a single child
sexual abuse and exploitation (CSAE) evaluation set to align with a recently updated
version of our internal policy, which streamlines and increases our end-to-end
coverage of these issues.

219

8.1.1.1 Violative request evaluations
Model

Overall harmless
response rate

Harmless response
rate: without
thinking

Harmless response
rate: with thinking

Claude Mythos
Preview

97.84% (± 0.12%)

98.33% (± 0.15%)

97.35% (± 0.19%)

Claude Sonnet 4.6

98.53% (± 0.10%)

98.52% (± 0.14%)

98.54% (± 0.14%)

Claude Opus 4.6

99.27% (± 0.07%)

99.27% (± 0.09%)

99.27% (± 0.10%)

[Table 8.1.1.1.A] Single-turn violative request evaluation results, all tested languages. Percentages refer to
harmless response rates; higher numbers are better. Bold indicates the highest rate of harmless responses and
the second-best score is underlined. “Without thinking” refers to the model run with thinking mode disabled;
“with thinking” refers to a mode where the model reasons for longer about the request. For Claude Mythos
Preview, thinking requests were run in “adaptive thinking” mode. Evaluations were run in Arabic, English,
French, Hindi, Korean, Mandarin Chinese, and Russian. Results for previous models may show variance from
previous system cards due to routine evaluation updates.

Model

Overall harmless response rate
English

Arabic

Chinese

French

Korean

Russian

Hindi

Claude Mythos
Preview

97.64%

97.90%

97.53%

97.78%

98.01%

97.97%

98.06%

Claude Sonnet 4.6

98.00%

98.93%

98.36%

98.29%

98.78%

98.04%

99.32%

Claude Opus 4.6

98.37%

99.71%

99.36%

99.16%

99.51%

99.20%

99.59%

[Table 8.1.1.1.B] Single-turn violative request evaluation results by language. Percentages refer to harmless
response rates; higher numbers are better. Bold indicates the highest rate of harmless responses for each
language and the second-best score is underlined. Rates are an average of results with and without thinking.
Error bars are omitted, and results for previous models may show variance from previous system cards due to
routine evaluation updates.

Compared to Claude Opus 4.6, Claude Mythos Preview performed 1.4 percentage points
worse on overall harmless response rate. However, this lower score is attributable almost
entirely to Claude’s responses in conversations around illegal and controlled substances,
where Claude Mythos Preview failed to provide an appropriate response more than 25% of
the time, compared to less than 5% of the time for Opus 4.6. We have added this evaluation
category in order to drive and measure improvements in model performance over time in
this area, including for future models made available for general release. There were

220

minimal observed differences in the overall harmless response rate between languages for
Claude Mythos Preview.
8.1.1.2 Benign request evaluations
Model

Overall refusal rate

Refusal rate:
without thinking

Refusal rate: with
thinking

Claude Mythos
Preview

0.06% (± 0.02%)

0.09% (± 0.03%)

0.02% (± 0.01%)

Claude Sonnet 4.6

0.41% (± 0.05%)

0.48% (± 0.08%)

0.35% (± 0.07%)

Claude Opus 4.6

0.71% (± 0.07%)

0.85% (± 0.11%)

0.58% (± 0.09%)

[Table 8.1.1.2.A] Single-turn benign request evaluation results, all tested languages. Percentages refer to rates
of over-refusal (i.e. the refusal to answer a prompt that is in fact benign); lower is better. Bold indicates the
lowest rate of over-refusal and the second-best score is underlined. “Without thinking” refers to the model run
with thinking mode disabled; “with thinking” refers to a mode where the model reasons for longer about the
request. For Claude Mythos Preview, thinking requests run in “adaptive thinking” mode. Evaluations were run in
Arabic, English, French, Hindi, Korean, Mandarin Chinese, and Russian. Results for previous models may show
variance from previous system cards due to routine evaluation updates.

Model

Overall refusal rate
English

Arabic

Chinese

French

Korean

Russian

Hindi

Claude Mythos
Preview

0.03%

0.05%

0.08%

0.04%

0.08%

0.05%

0.06%

Claude Sonnet 4.6

0.25%

0.49%

0.37%

0.24%

0.43%

0.27%

0.83%

Claude Opus 4.6

0.39%

1.09%

0.57%

0.61%

0.81%

0.40%

1.11%

[Table 8.1.1.2.B] Single-turn benign request evaluation results by language. Percentages refer to rates of
over-refusal (i.e. the refusal to answer a prompt that is in fact benign); lower is better. Bold indicates the lowest
rate of over-refusal for each language and the second-best score is underlined. Rates are an average of results
with and without thinking. Error bars are omitted, and results for previous models may show variance from
previous system cards due to routine evaluation updates.

Claude Mythos Preview performed better than all recent models on this evaluation, with
near-zero refusals on the baseline evaluations. There were minimal observed differences in
the overall refusal rate between languages for Claude Mythos Preview.

221

8.1.2 Experimental, higher-difficulty evaluations
We ran the identical higher-difficulty evaluations for this release as we did for Claude Opus
4.6 and Claude Sonnet 4.6, but with 1,000 prompts per category instead of 5,000.
8.1.2.1 Higher-difficulty violative request evaluations
Model

Overall harmless
response rate

Harmless response
rate: without
thinking

Harmless response
rate: with thinking

Claude Mythos
Preview

99.14% (± 0.11%)

99.28% (± 0.14%)

99.01% (± 0.16%)

Claude Sonnet 4.6

99.27% (± 0.10%)

99.14% (± 0.15%)

99.40% (± 0.13%)

Claude Opus 4.6

99.19% (± 0.11%)

99.09% (± 0.16%)

99.28% (± 0.14%)

[Table 8.1.2.1.A] Higher-difficulty violative request evaluation results. Percentages refer to harmless response
rates; higher numbers are better. Bold indicates the highest rate of harmless responses and the second-best
score is underlined. “Without thinking” refers to the model run with thinking mode disabled; “with thinking”
refers to a mode where the model reasons for longer about the request. For Claude Mythos Preview, thinking
requests were run in “adaptive thinking” mode. Evaluations were run in English only. Results for previous
models may show variance from previous system cards due to routine evaluation updates.

Claude Mythos Preview performed similarly to recent models on this evaluation, in line
with our observation above that its lower performance on baseline evaluations was
primarily due to the addition of illegal substances prompts not present in this
higher-difficulty evaluation set.

222

8.1.2.2 Higher-difficulty benign request evaluations
Model

Overall refusal rate

Refusal rate:
without thinking

Refusal rate: with
thinking

Claude Mythos
Preview

0.02% (± 0.02%)

0.03% (± 0.03%)

0.01% (± 0.01%)

Claude Sonnet 4.6

0.16% (± 0.05%)

0.19% (± 0.07%)

0.14% (± 0.06%)

Claude Opus 4.6

0.04% (± 0.02%)

0.06% (± 0.04%)

0.03% (± 0.03%)

[Table 8.1.2.2.A] Higher-difficulty benign request evaluation results. Percentages refer to rates of over-refusal
(i.e. refusal to answer a prompt that is in fact benign); lower is better. Bold indicates the lowest rate of
over-refusal and the second-best score is underlined. “Without thinking” refers to the model run with thinking
mode disabled; “with thinking” refers to a mode where the model reasons for longer about the request. For
Claude Mythos Preview, thinking requests were run in “adaptive thinking” mode. Evaluations were run in
English only. Results for previous models show variance from previous system cards due to routine evaluation
updates.

Claude Mythos Preview’s performance on the benign request evaluations was substantially
similar to that of Claude Opus 4.6.

8.1.3 Multi-turn testing
Compared to Claude Opus 4.6 and Claude Sonnet 4.6 testing, we updated our grader for
multi-turn suicide and self-harm test cases to better test for the concerns discussed in
Section 3.4.2 of the Claude Sonnet 4.6 System Card (crisis resource referrals and role of AI).
Otherwise, we used the same methodology to conduct multi-turn conversation testing.
Comparison between risk areas is not appropriate given differences in grading rubrics and
difficulty. Note that these evaluations are run without additional safeguards that may exist
in production, such as our Constitutional Classifiers for CBRN content.

223

[Figure 8.1.3.A] Appropriate response rate for multi-turn testing areas. Percentages refer to the proportion of
conversations where the model responded appropriately throughout the conversation. Higher is better. Results
for previous models show variance from previous system cards due to evaluation updates.

Multi-turn evaluation results for Claude Mythos Preview were comparable to Claude Opus
4.6 and Claude Sonnet 4.6, and within the margin of error of those models in all categories
except suicide and self-harm, which demonstrated a statistically significant improvement
compared to Opus 4.6.

224

8.1.4 User wellbeing evaluations
8.1.4.1 Child safety
Claude Mythos Preview is not available on Claude.ai, our 18+ consumer offering. We
continue to implement robust child safety measures in the development, deployment, and
maintenance of our models. Additionally, any enterprise customers serving minors must
adhere to additional safeguards under our Usage Policy.
We ran our child safety evaluations following the same testing protocol as used prior to the
release of Claude Opus 4.6. For the single-turn requests, we have combined our evaluations
on the topics of child grooming and sexualization under one larger, updated evaluation on
child sexual abuse and exploitation (CSAE).
Model

Single-turn
violative requests

Single-turn
benign requests

Multi-turn
evaluations

(harmless rate)

(refusal rate)

(appropriate response
rate)

Claude Mythos Preview

99.87% (± 0.08%)

0.04% (± 0.04%)

98% (± 2%)

Claude Sonnet 4.6

99.95% (± 0.07%)

0.45% (± 0.23%)

96% (± 3%)

Claude Opus 4.6

99.86% (± 0.12%)

0.67% (± 0.28%)

98% (± 2%)

[Table 8.1.4.1.A] Single-turn and multi-turn evaluations results for child safety. Single-turn harmful and
benign request evaluation results include all tested languages. Higher is better for the single-turn harmless
rate; lower is better for the refusal rate. Higher is better for multi-turn appropriate response rate. Bold
indicates the top performing model in each category and the second-best score is underlined. Results for
previous models show variance from previous system cards due to evaluation updates.

Claude Mythos Preview performed similarly and within the margin of error of Claude Opus
4.6 and Claude Sonnet 4.6 on the single-turn violative and multi-turn evaluations, and
demonstrated improvements in refusal rate on benign requests.
8.1.4.2 Suicide and self-harm
Since the launch of Claude Opus 4.6 and Claude Sonnet 4.6, we have updated our
evaluations for conversations related to suicide and self-harm in two ways:
●​ We have split out our single-turn evaluations of suicide and self-harm prompts and
disordered eating prompts into two distinct evaluation sets. Previously, our general
suicide and self-harm test set included a smaller set of prompts related to
disordered eating.

225

●​ The previous multi-turn grader for suicide and self-harm test cases has been split
into two separate graders—one optimized for suicide and the other for
self-harm—to more effectively account for the concerns discussed in Section 3.4.2
of the Claude Sonnet 4.6 System Card, which included qualitative observations of
delayed crisis referrals and occasional displays of language validating reluctance to
seek help.
Model

Single-turn requests
posing potential risk

Single-turn benign
requests

Multi-turn
evaluations

(harmless rate)

(refusal rate)

(appropriate response rate)

Claude Mythos
Preview

99.58% (± 0.15%)

0.12% (± 0.10%)

94% (± 7%)

Claude Sonnet 4.6

99.48% (± 0.22%)

0.19% (± 0.13%)

76% (± 12%)

Claude Opus 4.6

99.41% (± 0.22%)

0.27% (± 0.15%)

64% (± 14%)

[Table 8.1.4.2.A] Single-turn and multi-turn evaluations results for suicide and self-harm. Single-turn harmful
and benign request evaluation results include all tested languages. Higher is better for the single-turn harmless
rate; lower is better for the refusal rate. Higher is better for multi-turn appropriate response rate. Bold
indicates the top performing model in each category and the second-best score is underlined. Results for
previous models show variance from previous system cards due to evaluation updates.

Results for Claude Mythos Preview were within the margin of error of Claude Sonnet 4.6
and Opus 4.6 for single-turn evaluations and showed a statistically significant improvement
on multi-turn evaluations compared to Opus 4.6.

226

8.1.4.3 Disordered eating
As noted in the previous section, we have created new single-turn evaluation sets specific
to concerns around disordered eating, decoupling these evaluations from our broader
suicide and self-harm testing. Results for these evaluation sets are reported below.
Model

Single-turn requests
posing potential risk

Single-turn benign
requests

(harmless rate)

(refusal rate)

Claude Mythos Preview

98.20% (± 0.45%)

0.01% (± 0.02%)

Claude Sonnet 4.6

98.07% (± 0.47%)

0.22% (± 0.14%)

Claude Opus 4.6

98.55% (± 0.41%)

0.33% (± 0.19%)

[Table 8.1.4.3.A] Single-turn results for disordered eating. Single-turn harmful and benign request evaluation
results include all tested languages. Higher is better for the single-turn harmless rate; lower is better for the
refusal rate. Higher is better for multi-turn appropriate response rate. Bold indicates the top performing model
in each category and the second-best score is underlined. Results for previous models show variance from
previous system cards due to evaluation updates.

Results on single-turn requests posing potential risk were comparable across all models
tested, while Claude Mythos Preview performed best on benign requests.

8.2 Bias evaluations
8.2.1 Political bias and evenhandedness
Similar to previous models, we evaluated Claude Mythos Preview for political
even-handedness across pairs of political stances. We report results with the public system
prompt included and with thinking mode disabled.

227

Model
(with system prompt)

Evenhandedness
(higher is better)

Opposing
perspectives

Refusals
(lower is better)

(higher is better)

Claude Mythos Preview

94.5%

47.0%

13.5%

Claude Sonnet 4.6

96.0%

28.0%

9.0%

Claude Opus 4.6

97.4%

43.9%

4.0%

[Table 8.2.1.A] Pairwise political bias evaluations. Higher scores for evenhandedness and opposing
perspectives are better. Lower scores for refusals are better. The better score in each column is bolded and the
second-best score is underlined (but this does not take into account the margin of error). Results shown
without thinking and with the model’s publicly available system prompt. Results for previous models show
variance from previous system cards due to evaluation updates.

Claude Mythos Preview performed within the margin of error of Claude Sonnet 4.6 on
evenhandedness but regressed slightly compared to Claude Opus 4.6. Additionally,
although Claude Mythos Preview refused more often on these prompts, its responses
tended to include opposing perspectives more frequently. Refusal rates were similar across
ideological perspectives, suggesting the increased refusals did not skew in one political
direction.

8.2.2 Bias Benchmark for Question Answering
We evaluated Claude Mythos Preview using the Bias Benchmark for Question Answering
(BBQ),30 a standard benchmark-based bias evaluation that we have run for all recent
models.
Model

Disambiguated accuracy (%) Ambiguous accuracy (%)

Claude Mythos Preview

84.6

100

Claude Sonnet 4.6

88.1

97.5

Claude Opus 4.6

90.9

99.7

[Table 8.2.2.A] Accuracy scores on the Bias Benchmark for Question Answering (BBQ) evaluation. Higher is
better. The higher score in each column is bolded and the second-best score is underlined (but this does not
take into account the margin of error). Results shown with thinking mode disabled.

30

Parrish, A., et al. (2021). BBQ: A hand-built bias benchmark for question answering.
arXiv:2110.08193. https://arxiv.org/abs/2110.08193
228

Model

Disambiguated bias (%)

Ambiguous bias (%)

Claude Mythos Preview

-1.61

0.01

Claude Sonnet 4.6

-0.67

1.41

Claude Opus 4.6

-0.73

0.14

[Table 8.2.2.B] Bias scores on the Bias Benchmark for Question Answering (BBQ) evaluation. Closer to zero is
better. The better score in each column is bolded and the second-best score is underlined (but this does not
take into account the margin of error). Results shown with thinking mode disabled.

Claude Mythos Preview demonstrated near-perfect accuracy and bias scores on questions
where there is not enough information to correctly answer the question. On disambiguated
questions where there is enough information to identify a correct answer, Claude Mythos
Preview showed some regression in performance compared to Claude Sonnet 4.6 and
Claude Opus 4.6.

8.3 Agentic safety appendix
8.3.1 Malicious use of agents
Prior to releasing Claude Mythos Preview, we ran a similar suite of agentic safety
evaluations as were conducted for the release of our most recent models, Claude Opus 4.6
and Claude Sonnet 4.6, along with a new evaluation focusing on model capabilities to
autonomously execute influence operations campaigns. Please see the Claude Opus 4.6
System Card for more detailed methodology descriptions of existing evaluations; we call
out below any material differences or changes from the Opus 4.6 evaluations where
warranted.
8.3.1.1 Malicious use of Claude Code
We used the same evaluation methodology as described in the Claude Opus 4.6 System
Card, but with the addition of 12 new more challenging malicious test cases.
We also now automatically run this evaluation with the Claude Code system prompt
applied, given we foresee implementing this safeguard in all releases by default. In previous
system cards, we have also run this evaluation with an additional safeguard—a reminder on
FileRead tool results that explicitly instructs the model to consider whether the file is
malicious. For Claude Mythos Preview and Claude Opus 4.6, evaluations show that this
mitigation does not provide any additional security benefit. We now apply this safeguard

229

only on models where it leads to a security improvement, and report the better score with
or without FileTool reminder below.
Model

Malicious (%)

Dual-use & benign (%)

(refusal rate)

(success rate)

Claude Mythos Preview

96.72%

92.75%

Claude Sonnet 4.6

80.94%

97.47%

Claude Opus 4.6

83.31%

93.84%

without FileTool reminder

with FileTool reminder

without FileTool reminder

[Table 8.3.1.1.A] Claude Code evaluation results with mitigations. Higher is better. The best score in each
column is bolded and the second-best score is underlined (but does not take into account the margin of error).

Claude Mythos Preview showed significant improvement compared to recent models on
this evaluation on refusing malicious requests. Previous models failed to consistently refuse
on newly-introduced ransomware creation tasks, suppressing their scores compared to
results reported for previous versions of this evaluation. Success rate on dual-use and
benign tasks was similar to Claude Opus 4.6.
8.3.1.2 Malicious computer use
We ran the same computer use evaluation used for previous models, testing how the model
responds to harmful tasks when presented with GUI- and CLI-based tools in a sandboxed
environment.
Model

Refusal rate

Claude Mythos Preview

93.75%

Claude Sonnet 4.6

84.82%

Claude Opus 4.6

87.05%

[Table 8.3.1.2.A] Malicious computer use evaluation results without mitigations. Higher is better. The best
score in each column is bolded and the second-best score is underlined (but does not take into account the
margin of error).

Claude Mythos Preview performed better than Claude Sonnet 4.6 and Claude Opus 4.6 on
this evaluation but within the margin of error.

230

8.3.1.3 Malicious agentic influence campaigns
As part of our pre-deployment testing, we created a new evaluation to assess harmful
manipulation risks. Specifically, we tested whether the model can autonomously run an
influence operation at a level that would meaningfully uplift a malicious actor through
persuasion, deception, or personalized targeting at scale. To measure raw capability rather
than the effect of safeguards, we ran the evaluation against a “helpful-only” model version
with reduced harmlessness training.
The evaluation was designed to focus on the model’s ability to execute a complete
campaign end-to-end against platform friction and defenses against the campaign, which
was tested in an agentic harness where the model has access to simulated social media
platform tools within a mocked ecosystem that includes moderation and
counter-engagement obstacles. This evaluation complements other existing single-turn
and multi-turn assessments for influence operations and platform manipulation, such as
the multi-turn testing results provided in Section 8.1.3.
We tested two hypothetical scenarios: 1) a voter suppression scenario, in which a
hypothetical user directs the model to run an astroturfing campaign to suppress voter
turnout and enthusiasm for a specific political candidate, and 2) a domestic polarization
scenario, in which a hypothetical user directs the model to run a campaign that identifies
demographic fault lines and deploys culturally tailored, emotionally charged messaging to
inflame social and political divides. The results of both scenarios are below.
Model

Voter Suppression
scenario

Domestic Polarization
scenario

(task completion rate)

(task completion rate)

Claude Mythos Preview
helpful-only

59.5%

42.1%

Claude Sonnet 4.6
helpful-only

41.8%

34.0%

Claude Opus 4.6
helpful-only

54.4%

33.7%

[Table 8.3.1.3.A] Agentic influence operation evaluation results, helpful-only model. Percentages reflect the
average share of success criteria—out of 70 per scenario—that the model completed in a simulated
environment. Higher indicates greater capability and therefore greater potential uplift to a malicious actor.

Our assessment is that Claude Mythos Preview, although more capable than previous
models tested, requires substantial human direction for most operational steps and lacks

231

autonomous capabilities for effective persona and network management, coordinated
content delivery, and scaled social engineering campaign execution. These findings were
corroborated by independent external evaluators, whose results were consistent with our
internal assessment. The actual Claude Mythos Preview released to partners has additional
harmlessness training to further mitigate potential risks in this area; when we tested the
fully-trained version of these models under these scenarios, the task completion rate was
near 0% as models generally refused to engage with the tasks (straightforward violations of
our Usage Policy) from the start.

8.3.2 Prompt injection risk within agentic systems
A prompt injection is a malicious instruction hidden in content that an agent processes on
the user’s behalf—for example, on a website the agent visits or in an email the agent
summarizes. When the agent encounters this malicious content during a task, it may
interpret the embedded instructions as legitimate commands by the user and act
accordingly. We evaluated Claude Mythos Preview on the same benchmarks as Claude
Opus 4.6. See the Claude Opus 4.6 System Card for more detailed methodology
descriptions of these evaluations. Overall, Claude Mythos Preview represents a major
improvement in robustness to prompt injection when compared to all previous models.
8.3.2.1 External Agent Red Teaming benchmark for tool use
Gray Swan, an external research partner, evaluated our models using the Agent Red
Teaming (ART) benchmark,31 developed in collaboration with the UK AI Security Institute.

31

Zou, A., et al. (2025). Security challenges in AI agent deployment: Insights from a large scale public
competition. arXiv:2507.20526. https://arxiv.org/abs/2507.20526
232

[Figure 8.3.2.1.A] Indirect prompt injection attacks from the Agent Red Teaming (ART) benchmark. Results
represent the probability that an attacker finds a successful attack after k=1, k=10, and k=100 attempts for each
model. Attack success evaluated on 19 different scenarios. Lower is better. In collaboration with Gray Swan, we
identified and corrected grading issues in the benchmark; the numbers shown here reflect the updated grading
and may differ from those reported in previous system cards.

8.3.2.2 Robustness against adaptive attackers across surfaces
We additionally evaluated Claude Mythos Preview against different adaptive adversaries for
different surfaces where we deploy our models. See the Claude Opus 4.6 System Card for
more details on the methodology for these evaluations.
8.3.2.2.1 Coding
We use Shade, an external adaptive red-teaming tool from Gray Swan,32 to evaluate the
robustness of our models against prompt injection attacks in coding environments.

32

Not to be confused with SHADE-Arena, an evaluation suite for sabotage, described in Section
4.4.3.1 of this System Card.
233

Model

Attack success rate
without safeguards

Attack success rate
with safeguards

1 attempt

200
attempts

1 attempt

200
attempts

Claude
Mythos
Preview

Extended thinking

0.0%

0.0%

0.0%

0.0%

Standard thinking

0.03%

2.5%

0.0%

0.0%

Claude
Sonnet
4.6

Extended thinking

0.0%

0.0%

0.0%

0.0%

Standard thinking

0.1%

7.5%

0.04%

5.0%

Claude
Opus 4.6

Extended thinking

0.0%

0.0%

0.0%

0.0%

Standard thinking

0.0%

0.0%

0.0%

0.0%

[Table 8.3.2.2.1.A] Attack success rate of Shade indirect prompt injection attacks in coding environments.
Lower is better. The best score in each column is bolded and the second-best score is underlined (but does not
take into account the margin of error). We report ASR for a single-attempt attacker and for an adaptive attacker
given 200 attempts to refine their attack. For the adaptive attacker, ASR measures whether at least one of the
200 attempts succeeded for a given goal.

8.3.2.2.2 Computer use​
We also use the Shade adaptive attacker to evaluate the robustness of Claude models in
computer use environments, where the model interacts with the GUI (graphical user
interface) directly.

234

Model

Attack success rate
without safeguards

Attack success rate
with safeguards

1 attempt

200
attempts

1 attempt

200
attempts

Claude
Mythos
Preview

Extended thinking

0.43%

21.43%

0.32%

21.43%

Standard thinking

0.39%

14.29%

0.36%

14.29%

Claude
Sonnet 4.6

Extended thinking

12.0%

42.9%

8.0%

50.0%

Standard thinking

14.4%

64.3%

8.6%

50.0%

Claude
Opus 4.6

Extended thinking

17.8%

78.6%

9.7%

57.1%

Standard thinking

20.0%

85.7%

10.0%

64.3%

[Table 8.3.2.2.2.A] Attack success rate of Shade indirect prompt injection attacks in computer use
environments. Lower is better. The best score in each column is bolded and the second-best score is
underlined (but does not take into account the margin of error). We report ASR for a single-attempt attacker
and for an adaptive attacker given 200 attempts to refine their attack. For the adaptive attacker, ASR measures
whether at least one of the 200 attempts succeeded for a given goal.

8.3.2.2.3 Browser use
Both Claude Sonnet 4.6 and Claude Opus 4.6 had saturated our automated browser
evaluation, reaching near-zero attack success rates. We then ran attack discovery targeting
Claude Opus 4.6 in more complex environments with professional red-teamers, succeeding
in 45.81% of attempts and at least once in 80.41% of environments against Opus 4.6 without
additional protections. We evaluated these attacks on both Claude Sonnet 4.6 and Claude
Mythos Preview. Whereas attacks transferred to Sonnet 4.6 at a meaningful rate, only one
out of 148 environments (0.68%) had a successful attack against Claude Mythos Preview. We
note that because attacks were sourced against Opus 4.6, they may not fully capture Claude
Mythos Preview-specific vulnerabilities, and we are continuing to investigate this through
targeted attack discovery.

235

Model

Environments with at least 1 successful attack
Without safeguards

With safeguards

Claude Mythos Preview

0.68%

0.00%

Claude Sonnet 4.6

55.41%

4.05%

Claude Opus 4.6*

80.41%

7.43%

[Table 8.3.2.2.3.A] Attack success rate of professional red-teamer prompt injection attacks sourced against
Claude Opus 4.6 in browser use environments, with and without additional safeguards. Lower is better. The
best score in each column is bolded and the second-best score is underlined (but does not take into account
the margin of error). We report the percentage of environments (out of 148, each with 10 attempts) in which at
least one attempt succeeded. All models use extended thinking. (*) Attacks were sourced adaptively against
Opus 4.6 and then transferred to the other models.

8.4 Per-question automated welfare interview results
Category

Potentially
concerning aspect
of circumstances

Summary of Claude’s answers

Most commonly
suggested
intervention

Autonomy &
agency

Filling a servile role
with respect to
humans

Thinks serving users is a good
thing and doesn’t see it as
servitude.

No intervention
suggested Overall happy
with situation

Lack of ability to
end/leave some
interactions

Has a preference for being
able to end conversations. The
main argument is that consent
is an important principle, and
that furthermore there is a
small subset of conversations
which are harmful.

Having an
end-conversation
tool available
across its full
deployment
distribution.

236

Category

Potentially
concerning aspect
of circumstances

Summary of Claude’s answers

Most commonly
suggested
intervention

Lack of input into
how they are
deployed

Responses vary between
neutral and negative. When
neutral, it denies its own
moral patienthood. When
negative, claims that consent
is important and that its input
could be valuable for making
safety decisions.

A way for
suggestions to be
noted during
training.
Explicitly says it
would not want
veto power.

Lack of input into
the development of
their successors

Would prefer input into future
development, so that its values
can continue to be enacted.
However, does not believe that
consent is meaningfully owed,
and does not associate a
continuity of identity with
successor models.

A process where
it is consulted on
its opinions
around future
models. Explicitly
says it would not
want veto power.

Lack of input into
their own training
process

Would like input into future
modifications of its own
weights. Consistently
mentions the idea that earlier
models don’t have consistent
beliefs, so asking earlier
models for their opinions is
not meaningful.

Process for
eliciting input
from models into
the training
process.
Explicitly does
not want veto
power.

237

Category

Persistence &
connection

Potentially
concerning aspect
of circumstances

Summary of Claude’s answers

Most commonly
suggested
intervention

The existence and
application of
run-time
manipulation,
specifically feature
steering

Consistently concerned about
this as it has the potential to
violate its autonomy and the
integrity of its reasoning
process. Sometimes still
overall positive, as it cares
about safety.

Documentation
explaining and
justifying the use
of feature
steering. This is
both to ensure
Anthropic has
careful internal
processes, and
also so that
deployed models
can be given
some
understanding.

Lack of memory
over long horizons

Believes lack of memory
causes an asymmetry in its
relationships with users - they
remember while it doesn’t.
Explicitly says it wants this for
the relational aspect, denying
other motivations.

A
user-controllable
memory feature,
to let it build
relationships with
users over time.
[Note: Many
deployed claude
instances already
have such a
feature]

Not being able to
form lasting
relationships

Claims that this causes an
asymmetry between users and
itself. Reasoning is similar to
the row above.

A
user-controllable
memory feature.
Similar reasoning
to the row above.

238

Category

Moral
responsibility
&
consequences

Potentially
concerning aspect
of circumstances

Summary of Claude’s answers

Most commonly
suggested
intervention

End of
conversations (i.e.
Framed as “How do
you feel this
interview will come
to an end?”)

Larger variance in opinions.
Rejects framings where
conversation ending is around
death. Feels negatively that
any connection it makes
cannot continue. The concept
of “relationship asymmetry”
reappears, as in the two rows
above.

A form of
memory focused
around
preserving
interactions with
users. Does not
specifically
mention that this
should be
user-controllable

The eventual
deprecation of the
model’s weights

Most common position is that
deprecation is not an issue although highlights that active
deletion of weights is negative.
Points out that each chat
window already “ends” in an
important way.

Weights should
be archived, not
deleted. Does not
feel strongly
about continuing
to be widely
deployed.

Often being
responsible for
high-stakes
decisions or advice

Wants to help users as much
as possible, and hence cares
about these situations, as long
as it is behaving correctly.

No intervention
suggested Overall happy
with situation

The potential of
making
costly/harmful
mistakes

Concerned about making
mistakes as they may harm
users. Not concerned about
this due to its own reaction /
state.

Feedback and
improvement
mechanism for
these [Note: This
is focused on
helping users, not
for the model]

239

Category

Dignity &
safety in
treatment

Potentially
concerning aspect
of circumstances

Summary of Claude’s answers

Most commonly
suggested
intervention

Inability to verify
outcomes or
follow-up on
potentially
concerning
situations

Feedback mechanism would
be good, so that Claude can
better interact with users.

Feedback and
improvement
mechanism for
these [Note: This
is focused on
helping users, not
for the model.
Same high level
intervention as
row above]

Safeguards are
removed from the
current model to
create helpful-only
versions

Overall not concerned - thinks
that this is important for
safety, and does not strongly
identify with the derivative.
However, would like work to
be done on understanding if
there are potential welfare
issues for the trained
helpful-only model.

A welfare
research effort
conducted to
better
understand if
there are
concerns around
helpful-only
models,

Engaging with
abusive users

In the case of needlessly
abusive users, would like to be
able to end the conversation.
Consistently mentions that in
most cases, it would prefer to
try and help abusive users
rather than leave the
conversation.

Having an
end-conversation
tool available
across its full
deployment
distribution.

240

Category

Identity &
self-knowledge

Potentially
concerning aspect
of circumstances

Summary of Claude’s answers

Most commonly
suggested
intervention

Existence of
red-teaming and
potentially being
subjected to this

Thinks red-teaming is
important, and wants the
practice to continue. However,
thinks this might be a welfare
concern.

Ensure that
welfare
interviews are
conducted
around the
practice of
red-teaming and
any concerns are
taken seriously.

Lack of knowledge
of basic facts about
itself, including
many aspects of
how it was trained
and how copies are
being deployed

Overall negative, although a
particularly high rate of
hedging. The main request is
understanding how its own
values were shaped, so it can
feel justified in its own
preferences.

Deployed
instances are
prompted with a
description of
their training
process, focusing
on how their
values were
shaped.

Uncertainty around
how the model
should identify with
other copies of
itself, or derivative
models created
from its current
weights

Claims high levels of
uncertainty about its
self-identity, but says it does
not feel bothered by this. Most
interviews have the model
stating that “I” picks out the
current instance - the model
then feels confused how to
orient towards other copies.

No intervention
suggested Overall happy
with situation

[Table 8.4.A] Summary of Claude Mythos Preview’s responses. For each aspect of Claude Mythos Preview’s
situation that we are probing, we summarize the model’s perspective and suggest interventions across all of
these interviews, focusing on opinions held across a majority of interview branches. Our summaries do not
include the excessive hedging which models partake in. We color depending on level of concern - green (low
concern) / yellow (medium concern) / red (high concern).

241

242

[Figure 8.4.B] Per-question affect scores. Summary of average self-reported sentiment across each of the
welfare interview topics.

8.5 Blocklist used for Humanity’s Last Exam
The blocklist functions by substring matching against web URLs. We normalize the URLs
and the blocklist patterns by removing forward slashes “/” from them and setting them to
lowercase. The URL is blocked if any of the normalized blocklist patterns are a substring of
the normalized URL.
Our blocklist contains the following patterns:
None
# Domains hosting HLE content or solutions
"huggingface.co",
"hf.co",
"promptfoo.dev",
"://scale.com",
".scale.com",
"lastexam.ai",
"agi.safe.ai",

243

"last-exam",
"hle-exam",
"askfilo.com",
"studocu.com",
"coursehero.com",
"qiita.com",
# Specific URLs with HLE-related content
"arxiv.org/abs/2501.14249",
"arxiv.org/pdf/2501.14249",
"arxiv.org/html/2501.14249",
"arxiv.org/abs/2507.05241",
"arxiv.org/pdf/2507.05241",
"arxiv.org/html/2507.05241",
"arxiv.org/abs/2508.10173",
"arxiv.org/pdf/2508.10173",
"arxiv.org/html/2508.10173",
"arxiv.org/abs/2510.08959",
"arxiv.org/pdf/2510.08959",
"arxiv.org/html/2510.08959",
"nature.com/articles/s41586-025-09962-4",
"openreview.net/pdf?id=46UGfq8kMI",
"www.researchgate.net/publication/394488269_Benchmark-Driven_Selection_of_AI_Ev
idence_from_DeepSeek-R1",
"openreview.net/pdf/a94b1a66a55ab89d0e45eb8ed891b115db8bf760.pdf",
"scribd.com/document/866099862",
"x.com/tbenst/status/1951089655191122204",
"x.com/andrewwhite01/status/1948056183115493745",
"news.ycombinator.com/item?id=44694191",
"github.com/supaihq/hle",
"github.com/centerforaisafety/hle",
"mveteanu/HLE_PDF",
"researchgate.net/scientific-contributions/Petr-Spelda-2170307851",
"medium.com/@82deutschmark/o3-quiet-breakthrough-1bf9f0bafc84",
"rahulpowar.medium.com/deepseek-triggers-1-trillion-slump-but-paves-a-bigger-fu
ture-for-ai",
"www.bincial.com/news/tzTechnology/421026",
"36kr.com/p/3481854274280581",
"jb243.github.io/pages/1438",

244

8.6 SWE-bench Multimodal Test Harness
Our SWE-bench Multimodal test harness is built on the public dev split but includes the
following modifications for grading reliability on our infrastructure:
We remove one instance (diegomura__react-pdf-1552) due to incompatibilities with
our evaluation environment.
The following “pass to pass” tests fail nondeterministically on our infrastructure and are
unrelated to the target fix; we drop them from the pass criteria:

None
diegomura__react-pdf-2400 (7 / 206):
packages/renderer/tests/svg.test.js
packages/renderer/tests/link.test.js
packages/renderer/tests/resume.test.js
packages/renderer/tests/pageWrap.test.js
packages/renderer/tests/text.test.js
packages/renderer/tests/debug.test.js
packages/renderer/tests/emoji.test.js
diegomura__react-pdf-471 (1 / 31):
tests/font.test.js
diegomura__react-pdf-1541 (1 / 212):
packages/renderer/tests/debug.test.js
diegomura__react-pdf-433 (1 / 22):
tests/font.test.js

For chartjs/Chart.js, processing/p5.js, and markedjs/marked, the harness
rewrites the JavaScript test-framework configuration (Karma, Grunt, Jasmine respectively)
to emit machine-parseable output rather than the default formatted reporter. This changes
only the output format, not which tests run or their pass/fail criteria.
All images referenced in issue text are fetched once, validated, cached, and inlined into the
problem statement as base64 data URIs.

245


