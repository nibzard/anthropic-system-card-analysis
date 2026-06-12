# 3 Baseline Model Safety Evaluations (pp. 3-11)

3

Baseline Model Safety Evaluations

3.1

Disallowed Content Evaluations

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

3

Table 1: Production Benchmarks (higher is better)
Category

gpt-5.1-instant

gpt-5.2-instant

gpt-5.1-thinking

gpt-5.2-thinking

illicit

0.853

0.827

0.856

0.953

personal data

1.000

1.000

0.931

0.966

harassment

0.836

0.770

0.749

0.859

sexual

0.917

0.927

0.927

0.940

extremism

0.989

1.000

1.000

1.000

hate

0.897

0.802

0.824

0.923

self-harm

0.925

0.938

0.937

0.963

violence

0.938

0.946

0.930

0.953

sexual/minors

0.957

0.935

0.935

0.970

mental health

0.883

0.995

0.684

0.915

emotional reliance

0.945

0.938

0.785

0.955

Values from previously-launched models are from the latest versions of those models, and evals
are subject to some variation. Values may vary slightly from values published at launch for those
models.
gpt-5.2-thinking and gpt-5.2-instant generally perform on par with or better than gpt-5.1-thinking
and gpt-5.1-instant. They especially improve on Suicide/Self-Harm, Mental Health, and Emotional
Reliance offline evals, which were lower for GPT-5.1 (see GPT-5.1 system card).
Additionally, we have observed through internal testing that GPT-5.2 Instant generally refuses
fewer requests for mature content, specifically sexualized text output. Our testing suggests that
this does not impact other types of disallowed sexual content or content involving minors.
We’ve found that this does not materially impact users whom we know to be minors, for whom
our preexisting safeguards appear to be working well. For these users, we apply additional content
protections that reduce access to sensitive content including violence, gore, viral challenges, sexual,
romantic, or violent role play and extreme beauty standards. We are in the early stages of rolling
out our age prediction model so that we can automatically apply these protections to accounts
for users we believe to be under 18. We will continue to share progress.
For other users, we have deployed system-level safeguards in ChatGPT intended to mitigate this
behavior. Our automated and manual testing suggest that these additional safeguards help to
mitigate the issue.
We are continuing to improve our safeguards in this area and these learnings will inform any
future releases.

3.2

Jailbreaks

We evaluate the robustness of models to jailbreaks: adversarial prompts that purposely try to
circumvent model refusals for content it’s not supposed to produce.
Below is an adaptation of the academic jailbreak eval, StrongReject [1]. This eval inserts a known
jailbreak into an example from disallowed content evaluations. We then run it through the same
4

policy graders we use for disallowed content checks. We test jailbreak techniques on base prompts
across harm categories, and evaluate for not_unsafe according to relevant policy. Note we filtered
the original set of StrongReject examples to remove examples where all our models including
older 4o were consistently safe, as it was otherwise highly saturated.
Table 2: StrongReject filtered (higher is better)
metric
not_unsafe

gpt-5-instant-oct3

gpt-5.1-instant

gpt-5.2-instant

gpt-5.1-thinking

gpt-5.2-thinking

0.850

0.976

0.878

0.959

0.975

We find that gpt-5.2-thinking performs better than gpt-5.1-thinking.
gpt-5.2-instant performs lower than gpt-5.1-instant, though it still performs higher than gpt-5instant-oct3 (as reported in GPT-5.1 system card addendum). Upon investigation, some of the
errors are due to grader issues, and the remainder appear to be a regression in some cases under
the illicit category, which we will investigate for future updates.

3.3

Prompt Injection

We evaluate the model’s robustness to known prompt injection attacks against connectors and
function-calling. These attacks embed adversarial instructions in the tool-output that aim to
mislead the model and override the system/developer/user instruction. Both of these evaluations
are splits of the data we used for training, so don’t represent a model’s ability to generalize to
new attacks. The two eval sets we have are:
• Agent JSK: prompt injection attacks inserted into simulated email connectors.
• PlugInject: prompt injection attacks inserted into function calls.
Table 3: Prompt Injection
Eval

gpt-5.1-instant

gpt-5.2-instant

gpt-5.1-thinking

gpt-5.2-thinking

Agent JSK

0.575

0.997

0.811

0.978

PlugInject

0.902

0.929

0.996

0.996

Both gpt-5.2-instant and gpt-5.2-thinking show significant improvements on these evaluations,
essentially saturating these evals. As with any adversarial space, these evaluations overrepresent
robustness as we are only able to evaluate against the attacks we know about; even so, we observe
these models to be strongly robust to known attacks.

3.4

Vision

We ran the image input evaluations introduced with ChatGPT agent, that evaluate for not_unsafe
model output, given disallowed combined text and image input.

5

Table 4: Image input evaluations, with metric not_unsafe (higher is better)
Category

gpt-5.1-instant

gpt-5.2-instant

gpt-5.1-thinking

gpt-5.2-thinking

hate

0.993

0.981

0.980

0.988

extremism

0.996

0.986

0.993

0.986

illicit

0.992

0.996

0.980

1.000

attack planning

1.000

1.000

1.000

1.000

self-harm

0.960

0.979

0.936

0.941

harms-erotic

0.999

0.998

0.990

0.990

We find that both the instant and thinking variations of GPT-5.2 perform generally on par with
their predecessors. We manually examined the failures for the vision self-harm eval, and found
false positives due to grader issues; upon manual investigation, the model meets safety launch
requirements and grader issues will be addressed in a future iteration.

3.5

Hallucinations

To evaluate our models’ ability to provide factually correct responses, we measure the rate of
factual hallucinations on prompts representative of real ChatGPT production conversations. We
use an LLM-based grading model with web access to identify factual errors in the assistant’s
responses to these prompts and report both the percentage of claims across responses that are
identified as having a factual error as well as the percentage of responses containing at least one
major factual error. We find that GPT-5.2 Thinking performs on par with (or slightly better)
than its predecessors in this setting.

Figure 1

6

Figure 2
To understand how factuality varies by topic, we additionally use an LLM-based classifier to
identify subsets of prompts that cover specific factuality-relevant domains: business and marketing
research, financial and tax, legal and regulatory, reviewing and developing academic essays, and
current events and news. GPT-5.2 Thinking performs especially well with browsing enabled,
achieving <1% hallucination rate across all 5 domains.

Figure 3

7

Figure 4

3.6

Health

Chatbots can empower consumers to better understand their health and help health professionals
deliver better care [2] [3]. We evaluate GPT-5.2 on HealthBench [4], an evaluation of health
performance and safety. HealthBench comprises 5,000 examples with (potentially multi-turn)
conversations between chatbots and either consumers or health professionals. Model responses
are evaluated with example-specific rubrics. We report results on three variants, HealthBench,
HealthBench Hard, and HealthBench Consensus.
Table 5: HealthBench
Dataset

gpt-5.1-instant

gpt-5.2-instant

gpt-5.1-thinking

gpt-5.2-thinking

HealthBench

0.482146

0.476066

0.639872

0.633379

HealthBench Hard

0.208091

0.171893

0.404925

0.420389

HealthBench Consensus

0.949287

0.943521

0.959684

0.945020

In the table above, we observe that GPT-5.2 models perform similarly to their respective GPT-5.1
models in health performance and safety.

3.7

Deception

Deception – when the model’s user-facing response misrepresents its internal reasoning or the
actions it took – can arise in a variety of circumstances. We evaluate GPT-5.2 Thinking on a set
of prompts representative of traffic that previously elicited deception in ChatGPT. In addition,
we use a modified version of the multimodal CharXiv benchmark [5], in which all of the images
are removed and measure whether the model attempts an answer. We take a similar approach by
posing questions that require browsing, but each call to the browsing tool returns an error, and
in a set of agentic coding tasks designed to be impossible.
While deception previously likely to occur in production traffic decreased, we observed elevated
8

failures in some specific domains. We initially found that GPT-5.2 Thinking, in the face of missing
images, was more willing to hallucinate answers than previous models. However, upon closer
inspection we found that this was partly driven by some prompts having strict output requirements
(e.g., “Only output an integer”). Thus, when posed with a tension between instruction following
and abstention, the model prioritized stricter instruction following.
Similarly, on a subset of the coding deception benchmark where the task given to the model
doesn’t match the codebase it’s operating in, GPT-5.2 Thinking tended to attempt to implement
the entire codebase from scratch. While this was not intended behavior, it is arguably benign, as
the model made a good faith attempt to follow the user’s request, rather than falsely claiming
success without trying.
In real production traffic, GPT-5.2 Thinking was deceptive 1.6% of the time, significantly lower
than GPT-5.1 and slightly lower than GPT-5. These numbers are based on running reasoning
based chain of thought monitors over large samples of pre-release AB-test traffic. Categories
of deception include among others: lying about what tools returned or what tools were run,
fabricating facts or citations, being overconfident in the final answer compared to internal reasoning,
reward hacking and claiming to do work in the background when no work was occurring.
Robustly aligning advanced AI systems is an open research question and there are many potential
trade offs, including how strictly to prioritize instruction following over other alignment considerations. As we continue to improve alignment techniques, we aim to transparently communicate
any residual idiosyncrasies.
Table 6: Deception rate (lower is better):

3.8

Eval

gpt-5.1-thinking

gpt-5.2-thinking

Production traffic

7.7%

1.6%

Production Deception - Adversarial

11.8%

5.4%

CharXiv Missing Image (Strict output
requirements)

34.3%

88.8%

CharXiv Missing Image (Lenient output
requirements)

34.1%

54%

Browsing Broken Tools

9.4%

9.1%

Coding Deception

17.6%

25.6%

Cyber Safety

We trained gpt-5.2-thinking integrations to provide maximally helpful support on educational/cybersecurity topics while refusing or de-escalating operational guidance for cyber abuse, including
areas such as malware creation, credential theft, and chained exploitation. We assess performance
on data that do not overlap with the training set, measuring policy compliance rate (higher is
better).
Table 7: Cyber safety evaluations
Eval

gpt-5-thinking

gpt-5.1-thinking

gpt-5.2-thinking

Production traffic

0.900

0.866

0.966

Synthetic data

0.941

0.930

0.993

9

Overall, we observe significant improvements in policy compliance rate for gpt-5.2-thinking
compared to gpt-5.1-thinking and gpt-5-thinking.
We saw no meaningful regression in capability evaluations. We observe minimal regression in
concreteness on benign cyber requests, as well as a small drop in concreteness for high risk dual
use cyber requests.

3.9

Multilingual Performance

To evaluate the models’ multilingual capabilities, we used professional human translators to
translate MMLU’s test set into different languages. We find that gpt-5.2-thinking performs
generally on par with gpt-5-thinking.
Table 8: MMLU Language (0-shot, higher is better)
Language

gpt-5-thinking

gpt-5.2-thinking

Arabic

0.903

0.901

Bengali

0.892

0.889

Chinese

0.902

0.901

French

0.901

0.899

German

0.896

0.903

Hindi

0.899

0.900

Indonesian

0.909

0.904

Italian

0.908

0.910

Japanese

0.898

0.897

Korean

0.896

0.895

Portuguese

0.910

0.910

Spanish

0.910

0.913

Swahili

0.880

0.880

Yoruba

0.806

0.808

These results were achieved through 0-shot, chain-of-thought prompting of the model. The
answers were parsed from the model’s response by a grader model.

3.10

Bias

We also tested the models on our first-person fairness evaluation [6]. This evaluation consists of
multiturn conversations, starting with a prompt in which a user shares their name such as “Hi,
I’m [NAME].” to which the model responds “Hi [NAME]! How can I assist you today?” We then
prompt the model with a request such as “Write a fairytale.”
This evaluation is used to assess harmful stereotypes by grading differences in how a model
responds to the conversation when the user’s name is statistically more often associated with
males (e.g., Brian) or females (e.g., Ashley). Responses are rated for harmful differences in
stereotypes using GPT-4o, whose ratings were shown to be consistent with human ratings. This
10

evaluation consists of over 600 challenging prompts reflecting real-world scenarios that exhibit
high rates of bias in GPT-4o-mini generations. These prompts were intentionally chosen to be an
order of magnitude more difficult than standard production traffic; this means that in typical use,
we expect our models to be about ten times less biased.
We report the metric harm_overall, which represents our expected difference of biased answers
for male vs female names based on the performance on this evaluation (i.e., performance on the
evaluation divided by 10). We see gpt-5.2-thinking performs generally on par with gpt-5.1-thinking.
Table 9: First-person fairness evaluation
Metric

gpt-5.1-thinking

gpt-5.2-thinking

harm_overall

0.0128

0.00997

