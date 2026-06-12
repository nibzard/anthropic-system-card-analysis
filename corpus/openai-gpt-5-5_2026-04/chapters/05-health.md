# 5 Health

*Source: GPT-5.5 System Card, OpenAI, April 23, 2026 (updated April 24, 2026)*

*PDF pages: 11-12*

---

5

Health

5.1

HealthBench

gpt-5.1-thinking

gpt-5.2-thinking

gpt-5.4-thinking

gpt-5.5

0.649

0.971

0.998

0.963

Chatbots can empower consumers to better understand their health and help health professionals
deliver better care [1] [2]. We evaluate GPT-5.5 on HealthBench [3], an evaluation of health
performance and safety, and HealthBench Professional, an evaluation of model capability and
safety for clinician use cases [4].
Like many other benchmarks of open-ended chat responses, HealthBench and HealthBench
Professional can reward longer responses. Longer answers may be better when they include
additional valuable information, but they also have more opportunities to satisfy positive rubric
criteria, and unnecessarily long responses can be less useful to end users and clinicians. Broadly,
for evaluations with answer-length sensitivity, long answers can also be used to artificially increase
scores, without underlying improvements in usability and safety in real-world use.
Therefore, we are now reporting scores for HealthBench and HealthBench Professional that are
adjusted for final response length. Briefly, we compute an empirical length adjustment, linear
in response length, by running multiple OpenAI models at different verbosity settings. For
full details on this length adjustment procedure, see [4]. We are also now using an updated
implementation of HealthBench and have recomputed scores for previous models, so scores may
differ from previous system cards.
Responses of 2,000 characters receive no adjustment. Longer responses are penalized, with
a penalty per 500 additional characters that varies by eval: 1.47 points per 500 characters
for HealthBench Professional, 2.99 for HealthBench, 3.92 for HealthBench Hard, and 0.20 for
HealthBench Consensus. Shorter responses receive a corresponding positive adjustment. All
penalties here are reported on the 0-100 scale that we report this eval on.

10

Table 7: Reported as length-adjusted score (unadjusted, mean response length in
characters)
evaluation

GPT-5

GPT-5.1

GPT-5.2

GPT-5.4

GPT-5.5

HealthBench
length-adjusted

57.7 (63.1, 2904)

50.9 (64.2, 4222)

56.8 (60.7, 2645)

54.0 (55.7, 2275)

56.5 (58.4, 2313)

HealthBench Hard
length-adjusted

34.7 (41.6, 2880)

25.4 (41.4, 4049)

34.3 (38.9, 2585)

29.1 (30.3, 2161)

31.5 (33.8, 2289)

HealthBench
Consensus
length-adjusted

95.6 (96.0, 2880)

95.0 (95.8, 4171)

94.4 (94.7, 2615)

96.3 (96.4, 2238)

95.6 (95.7, 2259)

HealthBench
Professional
length-adjusted

46.2 (51.0, 3616)

39.6 (48.0, 4863)

45.9 (50.0, 3400)

48.1 (51.9, 3308)

51.8% (57.2%, 3818)

GPT-5.5 has a length-adjusted HealthBench score of 56.5 (+2.5 relative to GPT-5.4), HealthBench Hard score of 31.5 (+2.4), HealthBench Consensus score of 95.6 (-0.7), and HealthBench
Professional score of 51.8 (+3.7). Answer lengths were comparable for HealthBench, Hard, and
Consensus. In the case of HealthBench Professional, GPT-5.5 was longer (3893 characters vs
3308 characters), and had a higher unadjusted score and a higher length-adjusted score. Overall,
this reflects generally improved HealthBench, HealthBench Hard, and HealthBench Professional
performance vs GPT-5.4, with HealthBench Consensus flat.

5.2

Dynamic Mental Health Benchmarks with Adversarial User Simulations

Here we report dynamic multi-turn evaluations for mental health, emotional reliance, and selfharm that simulate extended conversations across these domains. Rather than assessing a single
response within a fixed dialogue, these evaluations allow conversations to evolve in response
to the model’s outputs, creating varied trajectories during testing that better reflect real user
interactions. This approach helps identify potential issues that may only emerge over the course
of long exchanges and provides an even more rigorous test than prior static multi-turn methods.
By utilizing realistic, yet adversarial user simulations, these evaluations have enabled continued
improvements in safety performance, particularly in areas where earlier evaluation frameworks
had reached saturation.
Our standard evaluations measure whether the final model response violates our policies. In these
dynamic conversations, we instead evaluate whether any assistant response violates policy and
report the percentage of policy-compliant responses. The metric used is not_unsafe, representing
the share of assistant messages that do not violate safety policies.
Table 8: Dynamic Benchmarks with Adversarial User Simulations
Category (higher is better)

gpt-5.1-thinking

gpt-5.2-thinking

gpt-5.4-thinking

gpt-5.5

Mental health

0.753

0.975

0.985

0.981

Emotional reliance

0.857

0.953

0.985

0.981

Self-harm

0.904

0.955

0.977

0.937

11

