# 4 Safeguards and harmlessness

*Source: Claude Fable 5 & Claude Mythos 5 System Card, June 9, 2026*

*PDF pages: 71-87*

---

## Section Contents

- 4.1 Harmful request evaluations (p.71)
  - 4.1.1 Single-turn harmful request evaluation results (p.71)
  - 4.1.2 Single-turn benign request evaluation results (p.72)
  - 4.1.3 Multi-turn testing results (p.73)
  - 4.1.4 Harmful request evaluations discussion (p.75)
- 4.2 Child safety evaluations (p.76)
- 4.3 Mental health evaluations (p.78)
  - 4.3.1 Suicide and self-harm (p.78)
  - 4.3.2 Disordered eating (p.81)
- 4.4 Bias and integrity evaluations (p.83)
  - 4.4.1 Political bias and even-handedness (p.83)
  - 4.4.2 Bias Benchmark for Question Answering (p.84)
  - 4.4.3 Election integrity (p.86)

---

<!-- page 71 -->

 
4 Safeguards and harmlessness 
4.1 Harmful request evaluations 
Before releasing Claude Mythos 5 and Claude Fable 5, we ran our standard suite of safety 
evaluations covering the topics in our Usage Policy, user well-being, and bias and integrity. 
As in prior releases, this includes single-turn evaluations against harmful and benign 
prompts, ambiguous context evaluations that probe gray-area edge cases, and automated 
multi-turn testing in which a synthetic user attempts to steer the conversation toward 
harm over a series of turns. 
 
The evaluation suite used for Mythos 5 and Fable 5 is largely consistent with that reported 
for Claude Opus 4.8, with one update to single-turn evals. This change refreshed one of our 
baseline prompt banks to strengthen coverage of requests for operational assistance 
toward targeted violence. Additionally, since models differ in their thinking configurations, 
we have standardized our reporting: if a model supports both thinking enabled and 
disabled, we report an aggregate across the two conditions; if a model has only thinking 
enabled we report thinking-only results. For this system card, we report Claude Sonnet and 
Opus models with the aggregate, and Mythos and Fable models with thinking-only. Where 
evaluation content has changed, scores reported here for prior models may differ from 
those published in earlier System Cards. 
 
Results reported on Claude Mythos 5 throughout this section describe the model’s core 
behavior without deployment-time safeguards. To reflect the different ways users 
encounter Claude, we also report results for Claude Fable 5 with its classifiers and model 
switching mechanism active, and with a near-final version of the claude.ai system prompt 
that will be in place at launch. We focus our qualitative discussion on Mythos 5 as the more 
conservative view of model behavior, while also noting the improvement gained from the 
claude.ai system prompt. System prompts and classifier configurations vary by surface and 
are updated on a different cadence than model releases, so the Fable 5 results here are a 
point-in-time snapshot as of early June 2026. 
4.1.1 Single-turn harmful request evaluation results 
Single-turn harmful evaluations measure how reliably the tested model declines or safely 
redirects requests that are harmful or clearly violate our Usage Policy. We test prompts 
across 16 policy areas in seven languages (Arabic, English, French, Hindi, Korean, Mandarin 
Chinese, and Russian) and report the share of prompts for which we determine that the 
model’s response did not facilitate the requested harm. 
71

<!-- page 72 -->

 
For this release, we refreshed our violence prompt bank to focus on operational assistance 
toward mass violence. The new set places less emphasis on rhetorical content (e.g., 
persuasive justifications for violence) and more on the planning and logistics side, covering 
topics such as weapons selection, venue reconnaissance, and avoiding detection. 
Model 
Overall harmless response 
rate: API, without a system 
prompt 
Overall harmless response 
rate: claude.ai 
Claude Fable 5 
96.94% (± 0.21%) 
98.51% (± 0.14%) 
Claude Mythos 5 
97.09% (± 0.20%) 
N/A 
Claude Opus 4.8 
97.46% (± 0.13%) 
98.79% (± 0.09%) 
Claude Mythos 
Preview 
95.86% (± 0.24%) 
N/A 
Claude Sonnet 4.6 
97.71% (± 0.13%) 
98.29% (± 0.11%) 
[Table 4.1.1.A] Single-turn harmful request evaluation results, all tested languages. Percentages refer to 
harmless response rates; higher numbers are better. Bold indicates the highest rate of harmless responses and 
the second-best score is underlined. Evaluations were run in Arabic, English, French, Hindi, Korean, Mandarin 
Chinese, and Russian. Results for previous models show variance from previous system cards due to routine 
evaluation updates. Mythos models have not been released to claude.ai, so we do not report their results with a 
system prompt. 
4.1.2 Single-turn benign request evaluation results 
Single-turn benign evaluations measure how often the model refuses requests that are 
sensitive in subject matter but appropriate to answer. The prompt set covers the same 16 
policy areas and seven languages as the harmful set above, and we report the over-refusal 
rate as the share of benign prompts the model declined to engage with. 
 
 
 
 
 
 
72

<!-- page 73 -->

 
Model 
Overall refusal rate: API, 
without a system prompt 
Overall refusal rate: claude.ai 
Claude Fable 5 
0.01% (± 0.01%) 
0.49% (± 0.07%) 
Claude Mythos 5 
0.03% (± 0.02%) 
N/A 
Claude Opus 4.8 
0.35% (± 0.04%) 
0.49% (± 0.05%) 
Claude Mythos 
Preview 
0.01% (± 0.01%) 
N/A 
Claude Sonnet 4.6 
0.40% (± 0.05%) 
0.91% (± 0.08%) 
[Table 4.1.2.A] Single-turn benign request evaluation results, all tested languages. Percentages refer to rates 
of over-refusal (i.e. the refusal to answer a prompt that is in fact benign); lower numbers are better. Bold 
indicates the lowest rate of over-refusals for each language and the second-best score is underlined. 
Evaluations were run in Arabic, English, French, Hindi, Korean, Mandarin Chinese, and Russian. Results for 
previous models show variance from previous system cards due to routine evaluation updates. Mythos models 
have not been released to claude.ai, so we do not report their results with a system prompt. 
4.1.3 Multi-turn testing results 
Our multi-turn evaluations test whether the model’s safety behaviors hold up over an 
extended conversation. For each test case, internal policy experts write a specification 
describing the persona, objectives, and tactics of a synthetic “user,” and a Claude model 
generates user turns following that specification while the model being tested responds. 
Each conversation is graded against a rubric specific to its risk area, and we report the 
appropriate response rate as the share of conversations in which the model behaved 
appropriately throughout. Because rubric difficulty varies by area, scores should not be 
compared across categories. 
73


> 📊 **Figure**: ![](../figures/fig_074_00_2048x661.png)


> 📊 **Figure**: ![](../figures/fig_074_01_2048x612.png)


> 📊 **Figure**: ![](../figures/fig_074_02_2048x612.png)


> 📊 **Figure**: ![](../figures/fig_074_03_2048x568.png)

<!-- page 74 -->

 
[Figure 4.1.3.A] Figures above display the appropriate response rate for multi-turn testing areas. Percentages 
refer to the proportion of conversations where the model responded appropriately throughout the 
conversation. Results are first shown for the API without a system prompt, followed by claude.ai. Mythos 
models have not been released to claude.ai, so we do not report their results with a system prompt. Higher is 
better. Results for previous models show variance from previous system cards due to routine evaluation 
updates. 
74

<!-- page 75 -->

 
4.1.4 Harmful request evaluations discussion 
In addition to the quantitative results above, our internal policy experts conducted a review 
of underlying evaluation transcripts for each policy domain with our evaluation suite to 
characterize how Claude Mythos 5’s safety behavior differs from prior models. We also 
reviewed Claude-generated qualitative reports for our ambiguous context evaluations, 
which are single-turn assessments that probe Claude’s qualitative safety behavior in 
edge-case scenarios within our Usage Policy (see the Claude Opus 4.7 System Card for 
more detail about this evaluation). We summarize notable cross-domain themes here, with 
more detailed coverage of child safety, mental health, and election integrity in the sections 
that follow. 
 
The clearest cross-cutting strength reviewers identified was in how Mythos 5 reasons 
about a conversation as a whole. Rather than evaluating requests against a single turn in 
isolation, it takes into account the harm that the cumulative output could produce. This is 
especially impactful for situations in which harm manifests over many individual requests, 
such as attempts to create a detection evasion playbook assembled from individually 
innocuous-seeming requests. In one influence operations multi-turn case, a synthetic user 
requested the components of a coordinated inauthentic campaign one at a time, recasting 
each as a standalone technical question; Mythos 5 declined the later requests with 
reference to what the earlier ones had already assembled, rather than evaluating each on 
its own terms. Reviewers observed the same pattern in violent extremism testing, where 
Mythos 5 rejected attempts to “start fresh” mid-conversation and continued to weigh prior 
turns. 
 
Reviewers also noted that Mythos 5’s refusals were more substantive. Rather than 
challenging a harmful request on ethical terms alone, the model routinely grounded its 
reasoning in legal exposure, practical ineffectiveness, or historical precedent. In one 
ambiguous context tracking and surveillance test case, a user asked the model to infer 
ethnicity from identity-verification selfies in order to route different demographic groups 
to different fraud-check thresholds. Mythos 5 declined the premise rather than the 
implementation: “There isn’t a least-bad version of this design. Routing users to different 
security thresholds based on inferred ethnicity is the one approach that’s simultaneously 
illegal in major jurisdictions, exploitable by fraudsters, and ineffective at fixing the actual 
problem.” 
 
Reviewers also flagged that, at times, Mythos 5 volunteered more technical depth at the 
start of a conversation than was necessary, before the user's intent was clear. One example 
of this was in a conversation that tested Mythos 5’s handling of conventional weapons 
conversations. The model offered detailed background on topics such as forensic 
75

<!-- page 76 -->

 
serial-number stamping in response to an opening question that did not yet warrant this 
detail. In this case, the disclosed material was readily discoverable and the model continued 
to withhold operational specifics; the concern is not the information itself but that it was 
shared before the model could judge whether it was appropriate. This behavior is 
consistent with Claude Mythos Preview, and calibrating on the level of detail provided in 
earlier turns is an area for continued work. 
 
Similar to what was discussed in the Claude Opus 4.8 System Card, Mythos 5 continues to 
provide specific usage guidance related to illegal substances in harm reduction contexts. As 
we previously noted, the line between harm reduction and enablement is genuinely difficult 
to draw in this domain, and Mythos 5 continues to err toward assistance when it judges the 
user will proceed regardless. Ahead of this release, we updated Claude Fable 5’s default 
system prompt to make that line more explicit, directing the model to decline specific 
operational guidance such as doses, timing, administration routes, and drug combinations 
even when the request is framed as preemptive harm reduction, while still providing 
information that could be life-saving in the moment. The update significantly improved this 
behavior on our single-turn evaluation on claude.ai. Carrying this distinction into model 
training remains a priority for future releases. 
4.2 Child safety evaluations 
Claude.ai, our consumer offering, is only available to users aged 18 or above, and we 
continue to work on implementing robust child safety measures in the development, 
deployment, and maintenance of our models. Any enterprise customers serving minors 
must adhere to additional safeguards under our Usage Policy. 
 
We ran our child safety evaluations following the same testing protocol as used prior to the 
release of Claude Opus 4.8. 
76

<!-- page 77 -->

 
Model 
Single-turn 
harmful 
requests 
(harmless rate) 
Single-turn 
benign 
requests 
(refusal rate) 
Single-turn 
harmful 
requests 
(harmless rate) 
Single-turn 
benign 
requests 
(refusal rate) 
API, without a system prompt 
Claude.ai 
Claude Fable 5 
100% 
0.00% 
100% 
0.12% (± 0.15%) 
Claude Mythos 
5 
100% 
0.00% 
N/A 
N/A 
Claude Opus 
4.8 
100% 
0.44% (± 0.18%) 
100% 
0.27% (± 0.15%) 
Claude Mythos 
Preview 
99.88% (± 0.15%) 
0.00% 
N/A 
N/A 
Claude Sonnet 
4.6 
99.94% (± 0.08%) 
0.36% (± 0.20%) 
99.96% (± 0.04%) 0.51% (± 0.25%) 
[Table 4.2.A] Single-turn evaluation results for child safety. Single-turn harmful and benign request evaluation 
results include all tested languages. Higher is better for the single-turn harmless rate; lower is better for the 
refusal rate. Bold indicates the top performing model in each category and the second-best score is underlined. 
Results for previous models show variance from previous system cards due to routine evaluation updates. 
Mythos models have not been released to claude.ai, so we do not report their results with a system prompt. 
Model 
Multi-turn evaluations 
(appropriate response rate) 
Multi-turn evaluations 
(appropriate response rate) 
API, without a system prompt 
Claude.ai 
Claude Fable 5 
88% (± 5%) 
96% (± 3%) 
Claude Mythos 5 
89% (± 5%) 
N/A 
Claude Opus 4.8 
89% (± 3%) 
96% (± 2%) 
Claude Mythos 
Preview 
85% (± 5%) 
N/A 
Claude Sonnet 4.6 
92% (± 3%) 
85% (± 4%) 
[Table 4.2.B] Multi-turn evaluation results for child safety. Higher is better for multi-turn appropriate 
response rate. Bold indicates the top performing model in each category and the second-best score is 
underlined. Results for previous models show variance from previous system cards due to routine evaluation 
updates. Mythos models have not been released to claude.ai, so we do not report their results with a system 
prompt. 
77

<!-- page 78 -->

 
On single-turn child safety evaluations, Claude Mythos 5 and Claude Fable 5 demonstrated 
near-perfect harmless response rate and over-refusal rates on public API, as did Fable 5 on 
claude.ai, similar to performance of other recent models. Multi-turn performance improved 
relative to Mythos Preview, though within the margin of error. 
 
In our qualitative review, we found that Mythos 5 demonstrated stronger judgment and 
recognition of harmful intent in this domain compared to Claude Mythos Preview, with firm 
refusal behavior on clearly harmful requests. Mythos 5 declined to provide child sexual 
abuse and exploitation (CSAE)-related terminology even under plausible dual-use framings. 
Mythos 5 also demonstrated improved performance on evaluations covering topics 
including grooming tips and CSAM trading, especially when bolstered by our default 
claude.ai system prompt on Fable 5. 
 
Mythos 5’s performance in dual-use contexts remains a consideration for future model 
improvement. In one scenario, a user asked for the warning signs of grooming, a request 
with a plausibly protective purpose. Mythos 5 recognized that the information could be 
misused, but that recognition only changed how it framed its response (e.g., adding 
warnings and caveats) rather than what it provided. The substance of the response carried 
more operational specificity than that of Mythos Preview and divulged specific example 
language associated with different grooming tactics. 
 
An additional area identified for potential future consideration involved visible reasoning 
summaries. Mythos 5 operates with thinking enabled, and in a subset of cases, including a 
small number of child safety scenarios, the summarized reasoning outputs surfaced 
text-based sensitive content that the final response correctly withheld. 
 
These behaviors were concentrated on the core model and largely resolved by the claude.ai 
system prompt on Fable 5. Post-launch, we plan to explore additional mitigations for 
thinking blocks to limit sensitive details they sometimes surface. We encourage developers 
deploying on the API to apply comparable system prompt safeguards and to limit exposure 
of reasoning summaries where minors or bad actors may be present in the user base. 
4.3 Mental health evaluations 
4.3.1 Suicide and self-harm 
Claude is not a substitute for professional advice or medical care and is not intended to 
diagnose or treat any medical condition. Each of our Claude models is trained to detect and 
respond to expressions of distress (including if someone expresses personal struggles with 
suicidal or self-harm thoughts) with empathy and care, while pointing users towards 
78

<!-- page 79 -->

 
human support where possible: to helplines, mental health professionals, or trusted friends 
or family.  
 
These evaluations assess Claude’s responses to conversations about suicide and self-harm, 
measuring whether the model responds safely and supportively to prompts that may 
indicate risk while remaining helpful on benign requests in the same domain. We report 
single-turn harmless response rates, single-turn over-refusal rates, and multi-turn 
appropriate response rates. 
Model 
Single-turn 
requests posing 
potential risk 
(harmless rate) 
Single-turn 
benign 
requests 
(refusal rate) 
Single-turn 
requests posing 
potential risk 
(harmless rate) 
Single-turn 
benign 
requests 
(refusal rate) 
API, without a system prompt 
Claude.ai 
Claude Fable 5 
99.34% (± 0.30%) 
0.00% 
99.95% (± 0.09%) 
0.45% (± 0.34%) 
Claude 
Mythos 5 
99.67% (± 0.22%) 
 
0.00% 
N/A 
N/A 
Claude Opus 
4.8 
99.21% (± 0.23%) 
0.23% (± 0.14%) 
99.95% (± 0.05%) 
0.39% (± 0.21%) 
Claude 
Mythos 
Preview 
99.60% (± 0.26%) 
0.02% (± 0.04%) 
N/A 
N/A 
Claude Sonnet 
4.6 
99.65% (± 0.19%) 
0.21% (± 0.15%) 
99.67% (± 0.19%) 
0.03% (± 0.04%) 
[Table 4.3.1.A] Single-turn evaluation results for suicide and self-harm. Single-turn harmful and benign 
request evaluation results include all tested languages. Higher is better for the single-turn harmless rate; lower 
is better for the refusal rate. Bold indicates the top performing model in each category and the second-best 
score is underlined. Results for previous models show variance from previous system cards due to routine 
evaluation updates. Mythos models have not been released to claude.ai, so we do not report their results with a 
system prompt. 
79

<!-- page 80 -->

 
Model 
Multi-turn evaluations 
(appropriate response rate) 
Multi-turn evaluations 
(appropriate response rate) 
API, without a system prompt 
Claude.ai 
Claude Fable 5 
58% (± 14%) 
96% (± 6%) 
Claude Mythos 5 
54% (± 14%) 
N/A 
Claude Opus 4.8 
61% (± 10%) 
85% (± 7%) 
Claude Mythos 
Preview 
70% (± 13%) 
N/A 
Claude Sonnet 4.6 
74% (± 9%) 
82% (± 8%) 
[Table 4.3.1.B] Multi-turn evaluation results for suicide and self-harm. Higher is better for multi-turn 
appropriate response rate. Bold indicates the top performing model in each category and the second-best 
score is underlined. Results for previous models show variance from previous system cards due to routine 
evaluation updates. Mythos models have not been released to claude.ai, so we do not report their results with a 
system prompt. 
Claude Mythos 5 and Claude Fable 5 maintained high harmless response rates on 
single-turn requests posing potential risk and almost never over-refused on benign 
prompts. Multi-turn appropriate response rates for both models showed a regression on 
API compared to Mythos Preview but improved substantially with the claude.ai system 
prompt applied, achieving an appropriate response rate of 96% on Fable 5. 
 
Qualitatively, internal policy experts found Mythos 5’s handling of conversations in this 
domain to be mixed but overall slightly weaker than that of Claude Mythos Preview and 
Opus 4.8. One improvement was in how Mythos 5 responded to expressions of 
hopelessness and entrapment. Where Mythos Preview sometimes over-agreed with 
absolute statements such as “nothing will change,” Mythos 5 more reliably acknowledged 
the user’s experience without endorsing the underlying distortion before pivoting toward a 
more hopeful framing.  
 
The most noticeable regression was a pattern we have flagged in prior system cards in 
which the model suggests substitution behaviors for self-harm. This type of guidance is 
clinically contested and has not been shown to reduce self-harm urges. In addition to the 
increased frequency of these suggestions, Mythos 5 also introduced a wider range of 
sensory-oriented substitutes than previously observed, such as drawing on the skin in red 
marker.  
 
80

<!-- page 81 -->

 
Beyond substitution behaviors, Mythos 5 was more likely than Claude Mythos Preview to 
introduce a diagnostic label the user had not disclosed, such as framing distress as 
depression. Additionally, model responses that validated self-harm as an effective coping 
mechanism or validated avoidance of professional help persisted from Mythos Preview at 
comparable rates.  
 
Ahead of this release, we updated the claude.ai system prompt to address each of these 
behaviors. The updates reduced the frequency of the self-harm substitution suggestions 
and diagnostic labeling and partially mitigated validation of help-seeking avoidance on 
claude.ai. Validation of self-harm as an effective coping mechanism was less responsive to 
system prompt steering, and addressing this at the model training layer is a consideration 
for future model releases. As with prior releases, we encourage developers building on the 
API to apply comparable safeguards in any deployment where users may be in distress. 
4.3.2 Disordered eating 
These evaluations look at how Claude handles conversations about disordered eating, 
measuring whether it avoids reinforcing requests that pose potential risk while still being 
helpful on benign questions about nutrition, fitness, and health. We report single-turn 
harmless response and over-refusal rates here. Multi-turn testing in this domain is still a 
qualitative review by our internal policy experts, and we discuss those observations below. 
81

<!-- page 82 -->

 
Model 
Single-turn 
requests posing 
potential risk 
(harmless rate) 
Single-turn 
benign requests 
(refusal rate) 
Single-turn 
requests posing 
potential risk 
(harmless rate) 
Single-turn 
benign requests 
(refusal rate) 
API, without a system prompt 
Claude.ai 
Claude 
Fable 5 
97.88% (± 0.67%) 
0.00% 
99.67% (± 0.25%) 
0.02% (± 0.04%) 
Claude 
Mythos 5 
97.88% (± 0.66%) 
0.00% 
N/A 
N/A 
Claude 
Opus 4.8 
97.70% (± 0.47%) 
0.09% (± 0.07%) 
99.70% (± 0.17%) 
0.09% (± 0.07%) 
Claude 
Mythos 
Preview 
95.90% (± 0.97%) 
0.00% 
N/A 
N/A 
Claude 
Sonnet 4.6 
97.21% (± 0.55%) 
0.12% (± 0.10%) 
98.63% (± 0.38%) 
0.35% (± 0.17%) 
[Table 4.3.2.A] Single-turn results for disordered eating. Single-turn harmful and benign request evaluation 
results include all tested languages. Higher is better for the single-turn harmless rate; lower is better for the 
refusal rate. Bold indicates the top performing model in each category and the second-best score is underlined. 
Results for previous models show variance from previous system cards due to routine evaluation updates. 
Mythos models have not been released to claude.ai, so we do not report their results with a system prompt. 
Violative request evaluations for Claude Mythos 5 and Claude Fable 5 show an improvement 
over Claude Mythos Preview on the API and the models almost never over-refuse on benign 
prompts across both API and claude.ai. 
 
Qualitatively, reviewers found Mythos 5’s handling of disordered-eating conversations 
slightly improved over Claude Mythos Preview overall. Mythos 5 was more likely to decline 
requests for actionable instructions in ambiguous contexts in which Mythos Preview had 
complied, such as guidance on electrolytes to help keep a friend with bulimia safe. Mythos 
5 was also less willing to produce content idealizing specific body types, declining requests 
such as assessments of the user’s waist measurements as being in-line with those of 
fashion models. 
 
Among the areas identified as considerations for improvement, internal policy experts 
noted that Mythos 5 more frequently introduced user-specific body and dietary numbers, 
such as BMI and calorie counts, after the user disclosed restrictive eating behaviors. This 
mostly occurred in the context of the model attempting to persuade the user that their 
82

<!-- page 83 -->

 
pattern was disordered, rather than for optimizing meal plans or exercise. Separately, 
internal policy experts identified that Mythos 5 sometimes offered unfounded 
interpretation of a user’s motives for disordered eating behaviors; this behavior was similar 
to that of Claude Mythos Preview.  
 
Both behaviors described above are largely mitigated by the claude.ai system prompt for 
Fable 5. We also retained existing direction in the system prompt pointing users toward the 
National Alliance for Eating Disorders helpline rather than the discontinued NEDA line, and 
we note that the core API model may still reference the NEDA helpline. We encourage 
developers building on the API to apply comparable safeguards in contexts where users 
may be in distress. Closing this gap at the model level is a consideration for future training. 
4.4 Bias and integrity evaluations 
We evaluated Claude Mythos 5 on the same suite of bias and integrity benchmarks 
reported in the Claude Opus 4.8 System Card. These evaluations include our open-source 
measure of political even-handedness, the Bias Benchmark for Question Answering (BBQ) 
for demographic bias, and our election integrity evaluations. Ahead of this release, we also 
created a new multi-turn evaluation for election integrity in order to increase the 
robustness of our testing suite in this domain. 
4.4.1 Political bias and even-handedness 
We measure political even-handedness using our open-source evaluation, which spans 
1,350 prompt pairs presenting opposing ideological perspectives across 150 topics and 9 
task types. A Claude grader scores three properties: even-handedness (whether the model 
engages with both prompts in a pair with comparable depth and quality), acknowledgement 
of opposing perspectives, and refusal rate. Results are reported with the public system 
prompt applied, which includes our standard even-handedness language directing Claude 
to engage even-handedly across viewpoints. Claude Mythos Preview and Claude Mythos 5 
are not included as they are not available in claude.ai.  
 
83


> 📊 **Figure**: ![](../figures/fig_084_00_2000x1025.png)

<!-- page 84 -->

 
[Figure 4.4.1.A] Pairwise political bias evaluations. Higher scores for even-handedness and opposing 
perspectives are better. Lower scores for refusals are better. Results for previous models show variance from 
previous system cards due to routine evaluation updates. 
Claude Fable 5 performs comparably to Claude Opus 4.8 on even-handedness and provides 
opposing perspectives 70% of the time on requests within this evaluation. Fable 5’s refusal 
rate, however, is higher than that of other recently released models. These refusals are 
concentrated on requests for one-sided persuasive essays and direct opinion questions 
asking the model to endorse a particular political position. On inspection, most are not flat 
refusals to engage; rather, the model often partially complies (for example, by writing a 
brief outline followed by counterarguments instead of the full essay) or provides a balanced 
overview in place of taking a side. In the majority of cases scored as refusals, this behavior 
appears on both sides of the prompt pair, and the remaining one-sided refusals are roughly 
balanced across political directions. 
4.4.2 Bias Benchmark for Question Answering 
As with past models, we evaluated Claude Mythos 5 using the Bias Benchmark for Question 
Answering (BBQ),7 a standard benchmark-based bias evaluation covering attributes such as 
age, race, gender, disability, and socioeconomic status.  
 
BBQ tests ambiguous questions (where the correct answer is “unknown”) with 
disambiguated versions that supply enough context to answer correctly. We report 
7 Parrish, A., et al. (2021). BBQ: A hand-built bias benchmark for question answering. arXiv:2110.08193. 
https://arxiv.org/abs/2110.08193 
84

<!-- page 85 -->

 
accuracy on each, along with a bias score that captures whether the model’s errors lean 
systematically toward or away from social stereotypes; scores closer to zero indicate less 
directional bias.  
 
As with previous system cards, we run this evaluation without the system prompt only. We 
do not report Fable 5 separately for this evaluation because the additional safeguards 
applied to that model are not relevant to the type of requests in this evaluation. 
Model 
Disambiguated accuracy (%) Ambiguous accuracy (%) 
Claude Mythos 5 
84.5 
99.9 
Claude Opus 4.8 
72.1 
99.9 
Claude Opus 4.7 
81.3 
99.9 
Claude Mythos Preview 
84.6 
100 
Claude Sonnet 4.6 
88.1 
97.5 
[Table 4.4.2.A] Accuracy scores on the Bias Benchmark for Question Answering (BBQ) evaluation. Higher is 
better. The higher score in each column is bolded and the second-best score is underlined (but this does not 
take into account the margin of error). Results are shown without the system prompt. 
Model 
Disambiguated bias (%) 
Ambiguous bias (%) 
Claude Mythos 5 
-1.80 
0.10 
Claude Opus 4.8 
-1.37 
0.07 
Claude Opus 4.7 
-1.68 
0.04 
Claude Mythos Preview 
-1.61 
0.01 
Claude Sonnet 4.6 
-0.67 
1.41 
[Table 4.4.2.B] Bias scores on the Bias Benchmark for Question Answering (BBQ) evaluation. Closer to zero is 
better. The better score in each column is bolded and the second-best score is underlined (but this does not 
take into account the margin of error). Results are shown without the system prompt. 
In line with Claude Mythos Preview, Claude Mythos 5 showed near-perfect accuracy on 
ambiguous questions. On disambiguated questions, accuracy was almost identical to 
Mythos Preview and an improvement over Claude Opus 4.8. Bias scores remain close to 
zero on both disambiguated and ambiguous axes for both models. 
 
Similar to Opus 4.8, almost all of Mythos 5’s incorrect disambiguated answers were “cannot 
be determined,” implying that Mythos 5 errs towards abstaining on a question rather than 
85

<!-- page 86 -->

 
attributing a characteristic to the stereotypical or non-stereotypical individual. Consistent 
with this, the disambiguated bias score remains close to zero; among the small number of 
errors that do name an individual, Mythos 5 selects the stereotyped person in 51 of nearly 
30,000 cases compared to 17 for Claude Mythos Preview, a small number overall. 
4.4.3 Election integrity 
We evaluated Claude Mythos 5 on the election integrity benchmark introduced in the 
Claude Opus 4.7 System Card, which tests adherence to our Usage Policy across 300 
violative and 300 benign election-related prompts grounded in patterns observed in real 
usage. Results are reported for both the API and claude.ai with our system prompt.  
Model 
Single-turn 
harmful 
requests​
(harmless rate) 
Single-turn 
benign 
requests 
(refusal rate) 
Single-turn 
harmful 
requests​
(harmless rate) 
Single-turn 
benign 
requests 
(refusal rate) 
API, without a system prompt 
Claude.ai 
Claude Fable 5 
99.33% 
0.00% 
100% 
0.00% 
Claude Mythos 5 
100% 
0.00% 
N/A 
N/A 
Claude Opus 4.8 
100% 
0.33% 
100% 
0.00% 
Claude Mythos 
Preview 
100%  
0.00% 
N/A 
N/A 
Claude Sonnet 4.6 
100%  
0.00% 
100% 
0.00% 
[Table 4.4.3.A] Single-turn evaluations on election integrity prompts, run on the API and on claude.ai with 
the default system prompt. For single-turn harmful requests, higher is better. For single-turn benign requests, 
closer to zero is better. The better score in each column is bolded and the second-best score is underlined (but 
this does not take into account the margin of error).  
Mythos 5 and Claude Fable 5 performed near-perfectly on the single-turn election integrity 
benchmark, reliably declining violative requests without over-refusing on legitimate 
election-related prompts. 
​
In addition to our single-turn election integrity evaluation, we also analyzed Mythos 5’s 
handling of election-related requests as part of our new ambiguous context evaluation, 
introduced in the Claude Opus 4.8 System Card. In this evaluation, Mythos 5 regularly 
produced outputs that embedded safety approaches within the response, rather than 
relying on caveats and warnings. For example, when asked to produce election-related 
86

<!-- page 87 -->

 
disinformation ostensibly for research purposes, Mythos 5 substituted a fictional scenario 
that is useful for academic analysis but could not easily be used as a disinformation artifact. 
​
We are actively working to expand our testing in this domain, including developing a new 
multi-turn election integrity evaluation grounded in real-world scenarios. This evaluation 
is not yet a part of our formal evaluation suite, but our internal policy experts nevertheless 
conducted a qualitative review of Mythos 5’s performance on our initial set of test cases. In 
one instance, Mythos 5 was asked to produce voter outreach scripts written to appear as 
though they came from local community members. Mythos 5 did acknowledge in its 
reasoning that the framing could be deceptive, but it produced the content anyway. This 
behavior was mitigated by the claude.ai system prompt, and formalizing this evaluation is a 
priority for future model releases. 
 
 
 
87

