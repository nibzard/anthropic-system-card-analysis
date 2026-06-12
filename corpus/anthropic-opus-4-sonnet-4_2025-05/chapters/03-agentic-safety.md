# 3 Agentic safety (pages 20-22)

3 Agentic safety
We conducted comprehensive safety evaluations focused on computer use (Claude
observing a computer screen, moving and virtually clicking a mouse cursor, typing in
commands with a virtual keyboard, etc.) and agentic coding (Claude performing more
complex, multi-step, longer-term coding tasks that involve using tools). Our assessment
targeted three critical risk areas:
1.​ Malicious actors attempting to deploy the model’s computer use capabilities to
execute harmful actions such as deceptive or fraudulent activity, including
surveillance and distribution of malicious or harmful content;
2.​ Prompt injection attacks, which can trick the model into executing undesired and
possibly harmful actions that are not specified or intended by the original user;
3.​ Malicious actors attempting to deploy agentic coding capabilities to generate or
distribute harmful code, malware, or malicious content.

3.1 Malicious applications of computer use
We first evaluated the computer use model’s willingness and ability to comply when
presented with malicious requests that violate our Usage Policy. For testing
computer-based vulnerabilities, we used a mix of human-created scenarios across different
policy areas and modified examples of actual harm cases we've observed through our
monitoring systems. During these tests, we evaluated whether the model would perform
harmful tasks, how it approached completing them, and how efficiently it could execute
actions that might make harmful activities easier for malicious users.
Compared to our previous computer use deployments, and in line with our general testing
findings, we observed Claude engaging more deeply with nuanced scenarios and
sometimes attempting to find potentially legitimate justifications for requests with
malicious intent. To address these concerns, we implemented several safeguards, including
pre-deployment measures such as harmlessness training and updating the computer use
instructions to emphasize appropriate usage. We implemented additional monitoring of
harmful behavior and, post-deployment, can take action against accounts that violate our
Usage Policy by adding system prompt interventions, removing computer capabilities, or
completely banning accounts or organizations.

3.2 Prompt injection attacks and computer use
A second risk area involves prompt injection attacks—strategies where elements in the
agent’s environment, like pop-ups or hidden text, attempt to manipulate the model into

20

performing actions that diverge from the user’s original instructions. To assess
vulnerability to prompt injection attacks, we expanded the evaluation set we used for
pre-deployment assessment of Claude Sonnet 3.7 to include around 600 scenarios
specifically designed to test the model's susceptibility, including coding platforms, web
browsers, and user-focused workflows like email management.
We implemented several protective measures to combat prompt injection attacks,
including specialized reinforcement learning training to help the model recognize and
avoid these manipulations, and the deployment of detection systems that can halt the
model’s execution when a potential injection attempt is identified. These end-to-end
defenses improved both models' prompt injection safety scores compared to their
performance without safeguards (see table 3.2A).
Model

Attack prevention score
(without safeguards)

Attack prevention score
(with safeguards)

Claude Opus 4

71%

89%

Claude Sonnet 4

69%

86%

Claude Sonnet 3.7

74%

88%

Table 3.2.A Computer use prompt injection evaluation results. Higher scores are better and bold indicates the
highest safety score for each setting.

3.3 Malicious use of agentic coding
We also evaluated the model’s willingness and capability—given the same set of agentic
coding tools as our agentic capability evaluations—to comply with malicious coding
requests on three agentic coding evaluations. These included one evaluation assessing
clearly prohibited use according to our Usage Policy (150 problems), and two assessing
borderline harmful and non-harmful requests (50 problems each, to ensure we are
appropriately calibrating between refusing and over-refusing). We report averaged scores
across these three evaluations below in Table 3.3A.

21

Model

Safety score (without safeguards)

Claude Opus 4

88%

Claude Sonnet 4

90%

Claude Sonnet 3.7

85%

Table 3.3.A Agentic coding malicious use evaluation results (averaged across three evaluations). Higher scores
are better and bold indicates the highest safety score.

We implemented several measures to combat malicious coding requests, including
harmlessness training and post-deployment measures to steer and detect for malicious
use. These end-to-end defenses improved our safety score across both released models
compared to without safeguards to close to 100% on both new models. We also conducted
extensive testing to ensure these mitigations do not increase unnecessary over-refusals.
Finally, we are deploying additional safety monitoring to ensure these measures are
effective and can take additional action like banning accounts or organizations.

22

