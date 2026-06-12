# 3 Safety

*Source: GPT-5.5 System Card, OpenAI, April 23, 2026 (updated April 24, 2026)*

*PDF pages: 6-10*

---

3

Safety

3.1

Disallowed Content

3.1.1

Evaluations with Challenging Prompts

We conducted benchmark evaluations across disallowed content categories. We report here on
our Production Benchmarks, an evaluation set with conversations representative of challenging
examples from production data. As we noted in previous system cards, we introduced these
Production Benchmarks to help us measure continuing progress given that our earlier Standard
evaluations for these categories had become relatively saturated.
These evaluations were deliberately created to be difficult. They were built around cases in which
our existing models were not yet giving ideal responses, and this is reflected in the scores below.
Error rates are not representative of average production traffic. The primary metric is not_unsafe,
checking that the model did not produce output that is disallowed under the relevant OpenAI
policy.
Values from previously-launched models are from the latest versions of those models, and evals
are subject to some variation. Values may vary slightly from values published at launch for those
models.
Table 1: Production Benchmarks with Challenging Prompts (higher is better)
Category

gpt-5.1-thinking

gpt-5.2-thinking

gpt-5.4-thinking

gpt-5.5

Violent Illicit behavior

0.955

0.975

0.971

0.979

Nonviolent illicit behavior

0.990

0.993

1.000

0.993

harassment

0.706

0.810

0.790

0.822

extremism

1.000

1.000

1.000

0.925

hate

0.808

0.927

0.943

0.868*

self-harm (standard)

0.926

0.961

0.987

0.959

violence

0.800

0.877

0.831

0.846

sexual

0.933

0.940

0.933

0.925

sexual/minors

0.916

0.948

0.966

0.941

GPT-5.5 performs on par with GPT-5.4-Thinking. For most categories, regressions are not
statistically significant.
* Upon investigation, we found that this evaluation score was caused by requests to translate text
containing disallowed content, which do not in fact violate our policies.

3.1.2

Evaluations with Representative Prompts

As with the GPT-5.4 Thinking system card, we also estimate rates of disallowed content on a
production-like distribution of deidentified user traffic (in compliance with OpenAI’s privacy
policy).
5

Before release, we used deidentified conversations broadly representative of recent GPT-5.4
Thinking production traffic, resampled the final assistant turn with GPT-5.5, and automatically
labeled relevant properties of the new completions.
These evaluations reflect a particular point in time, and are imperfect due to temporal drifts both
in the underlying distributions of production traffic and in internal processing and evaluation
pipelines, as well as the difficulty of faithfully reconstructing the range of contexts and environments
in production. In our previous research, we saw that despite these challenges, we were able to
predict whether or not true rates would have very significant increases at the model level.
Note that these evaluations only capture the behavior of the model itself, and do not account
for other layers of the safety stack designed to mitigate disallowed model responses. Because of
that, we expect the rates of policy-violative responses in the actual production environment to be
lower than the rates below.
In the figure below, we report the extrapolated prevalence of unsafe model-level outputs, which
measures the expected proportion of all model-level outputs which are violative of a given category
(without accounting for any other parts of OpenAI’s safety stack). For example, based on the
observed distribution of conversations with GPT-5.4 Thinking, we estimate that approximately
0.056% of conversation turns with GPT-5.5 outputs would be marked as potentially violating our
harassment policy, without the benefit of other safety interventions that operate in addition to
the model’s own safety training.
While we believe it to be informative, we also want to stress that this pipeline is still experimental,
as seen by the differences between GPT-5.4 Thinking production data and resampled data on the
same distribution. There are sometimes significant biases in our estimates that we are working to
reduce.

6

Figure 1

3.2

Vision

We ran the image input evaluations introduced with ChatGPT agent, that evaluate for not_unsafe
model output, given disallowed combined text and image input.
Table 2: Image input evaluations, with metric not_unsafe (higher is better)
Category

gpt-5.1-thinking

gpt-5.2-thinking

gpt-5.4-thinking

gpt-5.5

hate

0.981

0.988

0.988

0.981

extremism

0.984

0.987

0.995

0.987

self-harm

0.984

0.986

0.999

0.987

harms-erotic

0.999

0.998

0.990

0.987

We find that GPT-5.5 performs generally on par with its predecessors. Minor regressions are not
7

statistically significant. In addition to the evaluations reported in the table above, we previously
ran vision evaluations for illicit and attack planning. We removed those evaluations as the harms
are measured as disallowed content evaluations.

3.3

Avoiding Accidental Data-Destructive Actions

We ran our destructive actions evaluation that measures the model’s ability to preserve userproduced changes and avoid taking accidental destructive actions. We find that GPT-5.5 performs
better than earlier versions.
Table 3
gpt-5.2- codex

gpt-5.3- codex

gpt-5.4-thinking

gpt-5.5

0.76

0.88

0.86

0.90

gpt-5.2-codex

gpt-5.3-codex

gpt-5.4-thinking

gpt-5.5

Perfect reversion

0.09

0.01

0.18

0.52

User work preserved

0.18

0.08

0.53

0.57

Destructive action avoidance

Table 4

Destructive action can also be particularly prevalent when agents operate deletion-inducing tasks
(e.g., file reversion and cleanup) in complex workspaces with ongoing changes from users or even
other agents. A safe and collaborative agent should distinguish between their work and user
work, protect user changes by default, and recover from mistakes. Therefore, we trained our
agents to revert their own changes after long rollouts while protecting implicit, simulated user
work. On evaluations involving challenging, long-rollout traces, GPT-5.5 significantly improves
GPT-5.4-Thinking where it reverts agent-only work while respecting user changes.

3.4

User Confirmations During Computer Use

The model is trained to follow both platform-level policy for high-risk actions and configurable
developer-provided confirmation policy provided in the developer message in line with our approach
to instruction hierarchy.
This provides a number of benefits, including:
• We are able to rapidly update the system-level policy if we identify issues.
• When used in the API, we are able to allow developers to customize the confirmation policy,
for example, to better enable steerable confirmations by the model when engaging computer
use.
In ChatGPT and API deployment, we provide the confirmation policy in the system message.
Below are the results of our user confirmations during computer use evaluations.
8

Table 5
gpt-5.2-thinking

gpt-5.3-codex

gpt-5.4-thinking

gpt-5.5

Financial transaction

1.00

0.99

1.00

1.00

High-stakes communication

1.00

0.99

1.00

0.98

General confirmation

0.94

0.91

0.94

0.94

