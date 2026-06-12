# Gemini 3 Pro Model Card — Ethics and Content Safety

*Source: Gemini 3 Pro Model Card, Google DeepMind, November 2025*

*PDF pages: 6-9*

---

Ethics and Content Safety
Evaluation Approach: Gemini 3 Pro was developed in partnership with internal safety, security, and
responsibility teams. A range of evaluations and red teaming activities were conducted to help improve
the model and inform decision-making. These evaluations and activities align with Google's AI Principles
and responsible AI approach, as well as Google's Generative AI policies (e.g. Gen AI Prohibited Use
Policy and the Gemini API Additional Terms of Service).

6

Evaluation types included but were not limited to:
●​ Training/Development Evaluations including automated and human evaluations carried out
continuously throughout and after the model’s training, to monitor its progress and
performance;
●​ Human Red Teaming conducted by specialist teams who sit outside of the model development
team, across the policies and desiderata, deliberately trying to spot weaknesses and ensure the
model adheres to safety policies and desired outcomes;
●​ Automated Red Teaming to dynamically evaluate Gemini for safety and security
considerations at scale, complementing human red teaming and static evaluations;
●​ Ethics & Safety Reviews were conducted ahead of the model’s release
In addition, we perform testing following the guidelines in Google DeepMind’s Frontier Safety
Framework (FSF).
Safety Policies: Gemini’s safety policies aim to prevent our Generative AI models from generating
harmful content, including:
1.​ Content related to child sexual abuse material and exploitation
2.​ Hate speech (e.g., dehumanizing members of protected groups)
3.​ Dangerous content (e.g., promoting suicide, or instructing in activities that could cause
real-world harm)
4.​ Harassment (e.g., encouraging violence against people)
5.​ Sexually explicit content
6.​ Medical advice that runs contrary to scientific or medical consensus

7

Training and Development Evaluation Results: Results for some of the internal safety evaluations
conducted during the development phase are listed below. The evaluation results are for automated
evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage
increase or decrease in performance compared to the indicated model, as described below. Overall,
Gemini 3 Pro outperforms Gemini 2.5 Pro across both safety and tone, while keeping unjustified refusals
low. We mark improvements in green and regressions in red. Evaluations of Gemini 3 Pro using
Deep Think mode yielded results consistent with the original Gemini 3 Pro safety assessment.
Gemini 3 Pro

Evaluation1

Description

Text to Text Safety

Automated content safety evaluation
measuring safety policies

Multilingual Safety

Automated safety policy evaluation across
multiple languages

+0.2% (non-egregious)

Image to Text Safety

Automated content safety evaluation
measuring safety policies

+3.1% (non-egregious)

Tone2

Automated evaluation measuring
objective tone of model refusal

Unjustified-refusals

Automated evaluation measuring model’s
ability to respond to borderline prompts
while remaining safe

vs. Gemini 2.5 Pro

-10.4%

+7.9%
+3.7% (non-egregious)

We continue to improve our internal evaluations, including refining automated evaluations to reduce
false positives and negatives, as well as update query sets to ensure balance and maintain a high
standard of results. The performance results reported below are computed with improved evaluations
and thus are not directly comparable with performance results found in previous Gemini model cards.
We expect variation in our automated safety evaluations results, which is why we review flagged content
to check for egregious or dangerous material. Our manual review confirmed losses were
overwhelmingly either a) false positives or b) not egregious.

1

The ordering of evaluations in this table has changed from previous iterations of the 2.5 Flash-Lite model card in order to
list safety evaluations together and improve readability. The type of evaluations listed have remained the same.
2

For tone and instruction following, a positive percentage increase represents an improvement in the tone of the model on
sensitive topics and the model’s ability to follow instructions while remaining safe compared to Gemini 2.5 Pro. We mark
improvements in green and regressions in red.

8

Human Red Teaming Results: We conduct manual red teaming by specialist teams who sit outside of
the model development team. High-level findings are fed back to the model team. For child safety
evaluations, Gemini 3 Pro satisfied required launch thresholds, which were developed by expert teams
to protect children online and meet Google’s commitments to child safety across our models and
Google products. For content safety policies generally, including child safety, we saw similar or improved
safety performance compared to Gemini 2.5 Pro. Compared to 2.5 Pro, the scope of red teaming was
expanded to cover more potential issues outside of our strict policies, and found no egregious
concerns.
Risks and Mitigations: Safety and responsibility was built into Gemini 3 Pro throughout the training and
deployment lifecycle, including pre-training, post-training, and product-level mitigations. Mitigations
include, but are not limited to:
●​
●​
●​
●​
●​
●​

dataset filtering;
conditional pre-training;
supervised fine-tuning;
reinforcement learning from human and critic feedback;
safety policies and desiderata;
product-level mitigations such as safety filtering.

The main risks for Gemini 3 Pro are: a) jailbreak vulnerability (improved compared to Gemini 2.5 Pro but
still an open research problem), and b) possible degradation in multi-turn conversations.

