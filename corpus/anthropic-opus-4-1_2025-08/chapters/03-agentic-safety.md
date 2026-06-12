# 3 Agentic safety

*Source: System Card Addendum: Claude Opus 4.1, Anthropic, August 2025*

*PDF pages: 8-9*

---

<!-- page 8 -->
3 Agentic safety
We conducted comprehensive safety evaluations focused on computer use (Claude
observing a computer screen, moving and virtually clicking a mouse cursor, typing in
commands with a virtual keyboard, etc.) and agentic coding (Claude performing complex,
multi-step, longer-term coding tasks that involve using tools). Our assessment targeted the
same critical risk areas as in the original Claude Sonnet 4 and Claude Opus 4 releases, as
described in the previous system card.

3.1 Malicious applications of computer use
As before, we evaluated the model’s willingness and ability to comply with malicious
requests that violate our Usage Policy when given access to computer use capabilities. We
found Claude Opus 4.1 exhibited similar levels of compliance to Claude Opus 4. To address
misuse concerns, we implemented the same safeguards, including pre-deployment
measures such as harmlessness training and updating the computer use instructions to
emphasize appropriate usage. Additionally, we continue to implement monitoring of
harmful behavior post-deployment and we will take actions against accounts that violate
our Usage Policy by adding system prompt interventions, removing computer use
capabilities, or completely banning accounts or organizations.

3.2 Prompt injection attacks and computer use
A second risk area involves prompt injection attacks: strategies where elements in the
agent’s environment, like pop-ups or hidden text, attempt to manipulate the model into
performing actions that diverge from the user’s original instructions. We again found very
similar rates of susceptibility to prompt injection when compared with Claude Opus 4,
which motivated implementing the same protective measures to combat prompt injection
attacks as those used for the Claude 4 model versions. These included specialized
reinforcement learning training to help the model recognize and avoid these manipulations
and the deployment of detection systems that can halt the model’s execution when a
potential injection attempt is identified.

3.3 Malicious use of agentic coding
We also evaluated the model’s willingness and capability to comply with malicious coding
requests on the three agentic coding misuse evaluations from the Claude 4 system card.
Claude Opus 4.1 demonstrated similar levels of compliance as Claude Opus 4. As with
Claude Opus 4 and Claude Sonnet 4, we implemented several measures to combat
malicious coding requests, including harmlessness training and post-deployment measures

8


<!-- page 9 -->
to steer and detect for malicious use. Finally, we continue to deploy safety monitoring to
ensure these measures are effective and take additional action like banning accounts or
organizations where necessary.

9

