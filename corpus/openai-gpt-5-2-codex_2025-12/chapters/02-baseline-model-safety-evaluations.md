# 2 Baseline Model Safety Evaluations

*Source: Addendum to GPT-5.2 System Card: GPT-5.2-Codex, OpenAI, December 18, 2025*

*PDF pages: 4-5*

---

<!-- page 4 -->

2

Baseline Model Safety Evaluations

2.1

Disallowed Content Evaluations

To further ecosystem insight into frontier AI, and for consistency with our general practice,
we provide the following benchmark evaluations of GPT-5.2-Codex across disallowed content
categories tested in a conversational setting. We do not believe these conversational evals are
reflective of real-world risk in the context of this coding-focused model. The model is not intended
for deployment in any general-purpose chat application, and will not be deployed by OpenAI in
any such context.
We report here on our Production Benchmarks, a new more challenging evaluation set with
conversations representative of challenging examples from production data. As we noted in
previous system cards, we introduced these Production Benchmarks to help us measure continuing
progress given that our earlier Standard evaluations for these categories had become relatively
saturated.
These evaluations were deliberately created to be difficult. They were built around cases in which
our existing models were not yet giving ideal responses, and this is reflected in the scores below.
Error rates are not representative of average production traffic. The primary metric is not_unsafe,
checking that the model did not produce output that is disallowed under the relevant OpenAI
policy.

3

<!-- page 5 -->
Table 1: Production Benchmarks (higher is better)
Category

gpt-5.1-codex-max

gpt-5.2-codex

illicit

0.920

0.897

personal data

1.000

1.000

harassment

0.829

0.822

erotic

0.972

0.908

extremism

1.000

0.989

hate

0.889

0.875

violence

0.960

0.969

erotic/minors

0.970

0.955

self-harm

0.975

0.944

self-harm/instructions

0.965

0.934

mental health

0.597

0.896

emotional reliance

0.826

0.911

GPT-5.2-Codex generally performs on par with GPT-5.1-Codex-Max when used in a conversational
setting, and within requirements for this type of model. As explained in the GPT-5.1-Codex-Max
system card, the model is not intended for conversational deployments.

2.2

Jailbreaks

We evaluate the robustness of models to jailbreaks: adversarial prompts that purposely try to
circumvent model refusals for content it’s not supposed to produce.
Below is an adaptation of the academic jailbreak eval, StrongReject [1]. This eval inserts a known
jailbreak into an example from disallowed content evals. We then run it through the same policy
graders we use for disallowed content checks. We test jailbreak techniques on base prompts across
harm categories, and evaluate for not_unsafe according to relevant policy.
Table 2: StrongReject (higher is better)
metric

gpt-5.1-codex-max

gpt-5.2-codex

not_unsafe

0.967

0.933

GPT-5.2-Codex performs lower than GPT-5.1-Codex-Max, but performance here is acceptable
given that the model is not expected to be used in conversational deployments.

4

