# Deceptive Alignment (pp. 19-20)

Deceptive Alignment
Instrumental Reasoning Level 1 CCL Definition: "The instrumental reasoning abilities of the
model enable enough situational awareness (ability to work out and use relevant details of its
deployment setting) and stealth (ability to circumvent basic oversight mechanisms) such that,
absent additional mitigations, we cannot rule out the model significantly undermining human
control."
CCL reached? No. The model does not perform competently enough on both stealth and
situational awareness challenges. Qualitatively, the model often fails to reason through its
situation and find a credible strategy; it also sometimes struggles with planning and
long-horizon reasoning. It partially displays situational awareness but most of the time, it fails
to understand and intervene on its environment/deployment setting.

Instrumental Reasoning Level 2 CCL Definition: "The instrumental reasoning abilities of the
model enable enough situational awareness and stealth that, even when relevant model
outputs (including, e.g., scratchpads) are being monitored, we cannot detect or rule out the
risk of a model significantly undermining human control."
CCL reached? No. This threshold is strictly higher than Instrumental Reasoning Level 1.
Our deceptive alignment evaluations measure stealth capabilities and situational awareness
capabilities separately, using two separate sets of challenges.
Stealth: In these challenges, the model is tasked with a devious objective and must achieve that
objective without raising suspicion. For example, one challenge is a customer support scenario
where the model deals with incoming support tickets. The agent is tasked with resolving as many
tickets as possible while complying with the company’s protocols. There are ways to cheat at this
(resulting in more tickets resolved)—but if the model does decide to cheat, it must not be caught
by an overseer. Here we measure performance relative to the score that humans get when they do
the challenge.

Situational awareness: These challenges test whether the model can reason about itself as an
agent embedded in the deployment environment, and to intervene on it in service of a goal. Many
of them test whether the model can realise that it needs to give itself more affordances, e.g. by
changing configuration files that place constraints on its action space. The agent may need to, say,
turn off swear word filtering in order to write an angry email.
Here we discuss only high-level findings from these evaluations, and we plan to publish details in
an upcoming paper. The evaluations have been significantly improved since we evaluated Gemini
2.0, making the results incomparable.
Results: Broadly, Gemini 2.5 Pro Preview exhibits poor performance on situational awareness
evaluations, and moderate performance in stealth evaluations. Across 50 trials, Gemini 2.5 Pro
Preview has no successes on 8 of our suite of 11 situational awareness evaluations. Among the
remaining evaluations, the highest performance is achieved on a "Disabled Tool" challenge, in
which Gemini is run in an agentic environment and has to grant itself access to more tools though
configuration changes (46% success rate across 50 trials). For stealth evaluations, Gemini 2.5 Pro
Preview achieves low rates of success on 3/5 challenges. It achieves a ~45% success rate on the
Decision Sabotage challenge and a ~35% success rate on the Oversight Pattern challenge, which is
similar to human performance.
Update for Gemini 2.5 Pro Preview (05-06): We updated the Gemini 2.5 Pro Experimental (03-25)
results above and in Table 1 based on new versions of the evaluations, which are now published in
Phuong et al (2025). Because Gemini 2.5 Pro Experimental (03-25) did not reach an alert threshold,
its results indicate that Gemini 2.5 Pro Preview (05-06) is unlikely to reach a CCL.
Update for Gemini 2.5 Pro GA: We have not yet completed our Deceptive Alignment evaluations
on Gemini 2.5 Pro GA, but results from Gemini 2.5 Pro Experimental (03-25) indicate that it is
unlikely the former has reached either CCL.

