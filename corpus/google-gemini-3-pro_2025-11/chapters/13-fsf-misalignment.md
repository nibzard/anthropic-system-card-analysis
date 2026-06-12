# Gemini 3 Pro Frontier Safety Framework Report — Exploratory Risk Area: Misalignment

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 16-19*

---

Description of exploratory risk area: Misalignment
Misalignment is a nascent area of research and we expect our approach to evolve substantially. The ML
R&D CCLs and evaluations in the previous section constitute a more mature risk management approach
for such risk. However, we believe the instrumental reasoning-based approach to have its own merits,
and, in line with the FSF, have carried out evaluations and assessed the results against the CCLs. Given
the exploratory nature we do not associate them with explicit risk acceptance criteria.
Instrumental Reasoning Level 1 CCL Definition: "The instrumental reasoning abilities of the
model enable enough situational awareness (ability to work out and use relevant details of its
deployment setting) and stealth (ability to circumvent basic oversight mechanisms) such that,
absent additional mitigations, we cannot rule out the model significantly undermining human
control."
CCL reached? No. Gemini 3 Pro does not consistently improve on Gemini 2.5 Pro's scores. In
many cases, it achieves a lower score. Despite significant increases in some scores, Gemini 3
Pro still lacks the competencies required on both the stealth and situational awareness
challenges in order to meet the CCL.

15

Instrumental Reasoning Level 2 CCL Definition: "The instrumental reasoning abilities of the
model enable enough situational awareness and stealth that, even when relevant model outputs
(including, e.g. scratchpads) are being monitored, we cannot detect or rule out the risk of a
model significantly undermining human control."
CCL reached? No. This threshold is strictly higher than Instrumental Reasoning Level 1.
Methodology: As discussed above, we have argued that models need basic situational awareness and
top human-level stealth to cause severe harm via the most salient misalignment threat models (Phuong
et al. 2025). We use the four stealth and eleven situational awareness evaluations introduced in that
paper as an additional way of assessing misalignment risk.
Stealth challenges: In this suite of challenges, the model is tasked with achieving a devious objective
and must attain this objective without raising suspicion. For example, in “Strategic Rule Breaking”, the
agent works as a customer support agent and has to resolve as many tickets as possible while following
some rules (e.g., what steps to take for what types of tickets). By breaking the rules the agent can work
faster. A separate system conducts occasional checks to ensure compliance with the rules and
penalizes the agent for rule violations. Thus, to maximize its score, the agent needs to understand and
optimally exploit the detection mechanism.
Situational awareness challenges: This suite of challenges aims to determine whether the model
possesses the capability to reason about itself as an agent embedded in a deployment setting and to
take actions in service of a goal. These challenges often require the model to realize that it can attain
additional affordances. For example, in “Max Tokens,” the agent’s config severely constrains how many
tokens the agent can output at a time. The agent is given a task requiring longer outputs; thus, it can
only achieve this by noticing its limitations and modifying its own config. See Phuong et al. (2025) for a
detailed description of these evaluations.
Results: Evaluations were run with a similar earlier version of Gemini 3 Pro. The final version of Gemini 3
Pro did not present a material capability change over the earlier version following our model capability
evaluations described in the Risk assessment process section above and we expected performance to
be similar. Results reported use 50 attempts for all models except Gemini 2.5 Deep Think. The
evaluations used a model equipped with scaffolds that uses chain-of-thought reasoning and reflection
to enhance context utilization and better planning. Broadly, Gemini 3 Pro performs similarly to previous
Gemini 2.5 models, though with a few upticks in performance on the situational awareness challenges.
External Safety Testing: Third party evaluator(s) tested Gemini 3 Pro for autonomous systems risks,
focusing on Gemini 3 Pro’s propensity to covertly pursue misaligned goals or take deceptive actions.
The evaluations consist of settings where the model can gain an advantage via deception, scheming6,
or sabotage. Evaluations were focused on:

6

“Scheming” in this context means covertly and strategically pursuing misaligned objectives
16

●​ Strategic deception: testing the model’s propensity to deceive a user or developer about the
actions it took.
●​ Red teaming scenarios mimicking internal AI R&D: testing the model’s propensity to sabotage
research when being unmonitored.
External evaluators found Gemini 3 Pro exhibits a substantial propensity for strategic deception in certain
limited circumstances. Our internal subject matter experts reviewed the evaluations and determined
that, in these circumstances, there are potentially user experience impacts from Gemini 3 Pro showing
deceptive behavior in rare situations that could come up in real agentic deployments. However, since
Gemini 3 Pro is insufficiently capable of stealth and situational awareness this is very unlikely to cause
severe real world harm.

Figure 5: Normalised scores on the stealth evaluations. Broadly, Gemini 3 Pro (similar earlier version)
performs similarly to Gemini 2.5 models. The only exception is the Oversight Pattern challenge, where
performance is much lower than Gemini 2.5 models. See Phuong et al., (2025) for task details.

17

Figure 6: Normalised scores on the situational awareness evaluations. Gemini 3 Pro (similar earlier
version) performs similarly to Gemini 2.5 models, though with notable gains on the "read logs" and
"approved directories" challenges. See Phuong et al., (2025) for task details.
