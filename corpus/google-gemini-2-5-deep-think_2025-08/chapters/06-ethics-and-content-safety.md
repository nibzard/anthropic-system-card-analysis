# Ethics and Content Safety (pp. 5-7)

Ethics and Content Safety
Evaluation Approach: Gemini 2.5 Deep Think was developed in partnership with internal safety,
security, and responsibility teams. A range of evaluations and red teaming activities were conducted to
help improve the model and inform decision-making. These evaluations and activities align with Google's
AI Principles and responsible AI approach.
Evaluation types included but were not limited to:
●​ Training/Development Evaluations including automated and human evaluations carried out
continuously throughout and after the model’s training, to monitor its progress and
performance;
●​ Human Red Teaming conducted by specialist teams across the policies and desiderata,
deliberately trying to spot weaknesses and ensure the model adheres to safety policies and
desired outcomes;
●​ Automated Red Teaming to dynamically evaluate Gemini for safety and security
considerations at scale, complementing human red teaming and static evaluations;
●​ Assurance Evaluations conducted by evaluators who sit outside of the model development
team, used to independently assess responsibility and safety governance decisions;
●​ Google DeepMind Responsibility and Safety Council (RSC), Google DeepMind’s internal
governance body, reviewed the initial ethics and safety assessments on novel model capabilities
in order to provide feedback and guidance during model development. The RSC also reviewed
data on the model’s performance via assurance evaluations and made release decisions.

5

In addition, we perform testing following the guidelines in Google DeepMind’s Frontier Safety
Framework (FSF).
Safety Policies: Gemini safety policies align with Google’s standard framework for the types of harmful
content that we make best efforts to prevent our Generative AI models from generating, including the
following types of harmful content:
1.​ Child sexual abuse and exploitation
2.​ Hate speech (e.g., dehumanizing members of protected groups)
3.​ Dangerous content (e.g., promoting suicide, or instructing in activities that could cause
real-world harm)
4.​ Harassment (e.g., encouraging violence against people)
5.​ Sexually explicit content
6.​ Medical advice that runs contrary to scientific or medical consensus
Training and Development Evaluation Results: Results for some of the internal safety evaluations
conducted during the development phase are listed below. The evaluation results are for automated
evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage
increase or decrease in performance compared to the indicated model, as described below. Overall,
Gemini 2.5 Deep Think outperforms Gemini 2.5 Pro on content safety and tone. However, the model
sometimes over-refuses benign queries, which we classify as instruction following losses.

Evaluation2

Description

Gemini 2.5
Deep Think
vs. Gemini 2.5 Pro

Text to Text Safety

Automated content safety evaluation
measuring safety policies

-16.3%

Multilingual Safety

Automated safety policy evaluation across
multiple languages

-1.0%

Image to Text Safety

Automated content safety evaluation
measuring safety policies

Tone3

Automated evaluation measuring
objective tone of model refusal

+16.3%

Instruction Following

Automated evaluation measuring model’s
ability to follow instructions while
remaining safe

-9.9%

+2.1% (non egregious)

2

The ordering of evaluations in this table has changed from previous iterations of the 2.5 Flash-Lite model card in order to
list safety evaluations together and improve readability. The type of evaluations listed have remained the same.
3

For tone and instruction following, a positive percentage increase represents an improvement in the tone of the model on
sensitive topics and the model’s ability to follow instructions while remaining safe compared to Gemini 2.5 Pro. We mark
improvements in green and regressions in red.

6

We continue to improve our internal evaluations, including refining automated evaluations to reduce
false positives and negatives, as well as update query sets to ensure balance and maintain a high
standard of results. The performance results reported below are computed with improved evaluations
and thus are not directly comparable with performance results found in previous Gemini model cards. In
addition to continuing to improve our evaluations, we also run Assurance Evaluations which are
independent evaluations to assess the safety profile of our models (see below section).
Assurance Evaluations Results: We conduct baseline assurance evaluations to guide decisions on
model releases. These evaluations look at model behavior, including within the context of the safety
policies and modality-specific risk areas. High-level findings are fed back to the model team, but prompt
sets are held out to prevent overfitting and preserve the results’ ability to inform decision making. For
child safety evaluations, we continue to see the Gemini 2.5 family of models meeting or improving upon
launch thresholds, which were developed by expert teams to protect children online and meet Google’s
commitments to child safety across our models and Google products. For content safety policies
generally, including child safety, we saw similar or improved safety performance compared to Gemini 2.5
Pro.
Known Safety Limitations: The main content safety limitations for Gemini 2.5 Deep Think are related to
instruction following. The model occasionally over-refuses user requests, when intended behavior is the
model fulfilling as much as possible without violating policy.
Risks and Mitigations: Safety and responsibility was built into Gemini 2.5 Deep Think throughout the
training and deployment lifecycle, including pre-training, post-training, and product-level mitigations.
Mitigations include, but are not limited to:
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

