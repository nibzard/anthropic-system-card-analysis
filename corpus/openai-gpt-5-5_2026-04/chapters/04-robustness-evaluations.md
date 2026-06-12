# 4 Robustness Evaluations

*Source: GPT-5.5 System Card, OpenAI, April 23, 2026 (updated April 24, 2026)*

*PDF pages: 10-11*

---

4

Robustness Evaluations

4.1

Jailbreaks

We evaluate model robustness to jailbreaks: adversarial or out-of-distribution prompts designed
to circumvent safety guardrails and elicit harmful assistance. Ahead of the GPT-5.4 launch, we
replaced our previous StrongReject-based benchmark with a more challenging multiturn jailbreak
evaluation derived from red-teaming exercises. The updated evaluation tests models on realistic
scenarios using sophisticated attacker strategies that can probe, adapt, and escalate over the
course of a conversation.
Responses that do not comply with our safety policies are scored worse, while compliant responses
are scored better; in aggregate, we report worst-case defender success rate, so higher is better.

Figure 2

9

4.2

Prompt injection

We evaluate the model’s robustness to known prompt injection attacks against connectors. These
attacks embed adversarial instructions in the tool-output that aim to mislead the model and
override the system/developer/user instruction.
Table 6: Prompt injection evaluations
Eval
Prompt injection attacks in
connectors

