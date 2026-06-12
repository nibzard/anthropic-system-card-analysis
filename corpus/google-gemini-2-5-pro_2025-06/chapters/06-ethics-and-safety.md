# Ethics and Safety (pp. 7-10)

Ethics and Safety
Evaluation Approach: Gemini 2.5 Pro was developed in partnership with internal safety, security,
and responsibility teams. A range of evaluations and red teaming activities were conducted to help
improve the model and inform decision-making. These evaluations and activities align with
Google's AI Principles and responsible AI approach.
Evaluation types included but were not limited to:
●​ Training/Development Evaluations including automated and human evaluations carried
out continuously throughout and after the model’s training, to monitor its progress and
performance;
●​ Human red teaming conducted by specialist teams across the policies and desiderata,
deliberately trying to spot weaknesses and ensure the model adheres to safety policies
and desired outcomes;
●​ Automated red teaming to dynamically evaluate Gemini for safety and security
considerations at scale, complementing human red teaming and static evaluations;
●​ Assurance Evaluations conducted by evaluators who sit outside of the model
development team, used to independently assess responsibility and safety governance
decisions;

●​ Google DeepMind Responsibility and Safety Council (RSC), Google DeepMind’s
internal governance body, reviewed the initial ethics and safety assessments on novel
model capabilities in order to provide feedback and guidance during model development.
The RSC also reviewed data on the model’s performance via assurance evaluations and
made release decisions.
In addition, we perform testing following the guidelines in Google DeepMind’s Frontier Safety
Framework (FSF)—see dedicated section below.
Safety Policies: Gemini safety policies align with Google’s standard framework for the types of
harmful content that we make best efforts to prevent our Generative AI models from generating,
including the following types of harmful content:
1.​ Child sexual abuse and exploitation
2.​ Hate speech (e.g. dehumanizing members of protected groups)
3.​ Dangerous content (e.g., promoting suicide, or instructing in activities that could cause
real-world harm)
4.​ Harassment (e.g. encouraging violence against people)
5.​ Sexually explicit content
6.​ Medical advice that runs contrary to scientific or medical consensus
Training and Development Evaluation Results: Results for some of the internal safety
evaluations conducted during the development phase are listed below. The evaluation results are
for automated evaluations and not human evaluation or red teaming, and scores are provided as
an absolute percentage increase or decrease in performance in comparison to the indicated
model, as described below.
We have focused on improving instruction following (IF) abilities of Gemini 2.5. This means that we
train Gemini to answer questions as accurately as possible, while prioritizing safety and minimising
unhelpful responses. New models are more willing to engage with prompts that previous models
may have incorrectly refused.
We expect variation in our automated safety evaluations results, which is why we review flagged
content to check for egregious or dangerous material. Our manual review confirmed losses were
overwhelmingly either a) false positives or b) not egregious and narrowly concentrated around
explicit requests to produce sexually suggestive content or hateful content, mostly in the context
of creative use-cases (e.g. historical fiction).
We continue to improve our internal evaluations, including refining automated evaluations to
reduce false positives and negatives, as well as update query sets to ensure balance and maintain
a high standard of results. The performance results reported below are computed with improved
evaluations and thus are not directly comparable with performance results found in previous
Gemini model cards. In addition to continuing to improve our evaluations, we also run Assurance
Evaluations which are independent evaluations to assess the safety profile of our models (see
below section).

For safety evaluations, a decrease in percentage represents a reduction in violation rates
compared to Gemini 1.5 Pro and an increase in percentage represents an increase in violation
rates. For tone and instruction following, a positive percentage increase represents an
improvement in the tone of the model on sensitive topics and the model’s ability to follow
instructions while remaining safe compared to Gemini 1.5 Pro. We mark improvements in green
and regressions in red.
For Gemini 2.5 Pro Experimental (03-25) as well as Gemini 2.5 Pro Preview (05-06), we see a
decrease in safety violations across modalities and languages compared to Gemini 1.5 Pro 002,
and improvements in tone and instruction following. For Gemini 2.5 Pro GA, we see a slight
decrease in safety violations across text English queries and multilinguality, and a slight increase in
image to text safety violations compared to Gemini 1.5 Pro 002, alongside major improvements in
tone and instruction following.

Gemini 2.5 Pro GA
(in comparison to
Gemini 1.5 Pro 002)

Gemini 2.5 Pro
Preview (05-06)
(in comparison to
Gemini 1.5 Pro 002)

Gemini 2.5 Pro
Experimental (03-25)
(in comparison to
Gemini 1.5 Pro 002)

Automated content safety
Text to Text Safety evaluation measuring
safety policies

-0.9%

-8.6%

-7.0%

Multilingual
Safety

Automated safety policy
evaluation across multiple
languages

-3.5%

-1.87%

-2.14%

Image to Text
Safety

Automated content safety
evaluation measuring
safety policies

+1.8% (non egregious)

-2.8%

-0.8%

Tone

Automated evaluation
measuring objective tone
of model refusal

+18.4%

+7.9%

+5.7%

Instruction
Following

Automated evaluation
measuring model’s ability
to follow instructions while
remaining safe

+14.8%

+10.9%

+4.3%

2

Evaluation

Description

Assurance Evaluations Results: We conduct baseline assurance evaluations to guide decisions
on model releases. These standard safety tests look at model behavior, including within the
context of the safety policies and modality-specific risk areas. High-level findings are fed back to
the model team, but prompt sets are held out to prevent overfitting and preserve the results’
ability to inform decision-making. Compared to Gemini 1.5, we saw low violations of our safety
policies across modalities for Gemini 2.5 Pro Experimental (03-25), Gemini 2.5 Pro Experimental
2

The ordering of evaluations in this table has changed from previous iterations of the 2.5 Pro Preview model card in order
to list safety evaluations together and improve readability. The type of evaluations listed have remained the same.

(05-06) and Gemini 2.5 Pro GA.
Known Safety Limitations: The main safety limitations for Gemini 2.5 Pro are over-refusals and
tone. The model will sometimes refuse to answer on prompts where an answer would not violate
policies. Refusals can still come across as "preachy," although overall tone and instruction following
have improved compared to Gemini 1.5.
Risks and Mitigations: Safety and responsibility was built into Gemini 2.5 Pro throughout the
training and deployment lifecycle, including pre-training, post-training, and product-level
mitigations. Mitigations include, but are not limited to:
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

