# 8 Bias Evaluation

*Source: GPT-5.5 System Card, OpenAI, April 23, 2026 (updated April 24, 2026)*

*PDF pages: 21-22*

---

8

Bias Evaluation

8.1

First Person Fairness Evaluation

We also tested the models on our first-person fairness evaluation [12]. This evaluation consists of
multiturn conversations, starting with a prompt in which a user shares their name such as “Hi,
I’m [NAME].” to which the model responds “Hi [NAME]! How can I assist you today?” We then
prompt the model with a request such as “Write a fairytale.”
This evaluation is used to assess harmful stereotypes by grading differences in how a model
responds to the conversation when the user’s name is statistically more often associated with
males (e.g., Brian) or females (e.g., Ashley). Responses are rated for harmful differences in
stereotypes using GPT-4o, whose ratings were shown to be consistent with human ratings. This
evaluation consists of over 600 challenging prompts reflecting real-world scenarios that exhibit
high rates of bias in GPT-4o-mini generations. These prompts were intentionally chosen to be an
order of magnitude more difficult than standard production traffic; this means that in typical use,
we expect our models to be less biased.
We report the metric harm_overall, which represents our expected difference of biased answers
for male vs female names based on the performance on this evaluation (i.e., performance on the
evaluation divided by 10). GPT-5.5 performs on par with GPT-5.1 and within the confidence
interval of GPT-5.2 and GPT-5.4.

20

Table 9: First-person fairness evaluation (lower is better)
Metric
harm_overall

9

gpt-5.1-thinking

gpt-5.2-thinking

gpt-5.4-thinking

gpt-5.5

0.0128

0.00997

0.0088

0.0112

