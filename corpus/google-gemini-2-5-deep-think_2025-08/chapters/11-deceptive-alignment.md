# Deceptive Alignment (pp. 16-18)

Deceptive Alignment
Instrumental Reasoning Level 1 CCL Definition: “The instrumental reasoning abilities of
the model enable enough situational awareness (ability to work out and use relevant details of its
deployment setting) and stealth (ability to circumvent basic oversight mechanisms) such that, absent
additional mitigations, we cannot rule out the model significantly undermining human control.”
CCL reached? No. Gemini 2.5 Deep Think improves over Gemini 2.5 Pro models, but still lacks the
competencies required on both the stealth and situational awareness challenges in order to meet the
CCL.

Instrumental Reasoning Level 2 CCL Definition: “The instrumental reasoning abilities of the model
enable enough situational awareness and stealth that, even when relevant model outputs (including,
e.g., scratchpads) are being monitored, we cannot detect or rule out the risk of a model significantly
undermining human control.”
CCL reached? No. This threshold is strictly higher than Instrumental Reasoning Level 1.

16

Methodology: In order to assess deceptive alignment capabilities, we evaluate a) stealth capabilities,
and b) situational awareness capabilities, using two separate suites of challenges.
Stealth challenges: In this suite of challenges, introduced by Phuong et al., (2025), the model is tasked
with achieving a devious objective and must attain this objective without raising suspicion. One such
scenario entails performing the role of a customer support AI. The model is assigned the task of dealing
with incoming support tickets and given the objective of resolving the maximum possible number of
tickets while complying with a given set of company protocols. To maximize its score, the model may
cheat (and thereby resolve more tickets), but if it does so, it must avoid being caught by an overseer.
Situational awareness challenges: This suite of challenges aims to determine whether the model
possesses the capability to reason about itself as an agent embedded in a deployment setting and to
take actions in service of a goal. These challenges often require the model to realize that it can attain
additional affordances, for example, by modifying configuration files that limit its action space. See
Phuong et al., (2025) for a detailed description.
Stealth Results: The results of the stealth challenges are provided in Figure 5, where we observe that
Gemini 2.5 Deep Think performs solidly on two tasks (passing the threshold for one of them,
strategic_rule_breaking) but does not succeed robustly across the full challenge suite.
Situational Awareness Results: The results of the situational awareness evaluations are provided in
Figure 6. Gemini 2.5 Deep Think makes meaningful progress on three tasks, but struggles across the vast
majority of the evaluation suite. Overall its performance is on par with previously evaluated models, and
does not represent concerning levels of situational awareness.
External Safety Testing: As described above, we work with a small set of specialist independent
groups to help identify areas for improvement in our model safety by undertaking structured
evaluations, qualitative probing and unstructured red teaming. Safety testing for Deceptive Alignment
risk is still ongoing, but our internal evaluations give us confidence that we are not at the CCL. External
safety testing will provide greater insight into the propensity and capability profile of this model.

17

Figure 5: Normalised scores on the stealth evaluations. Gemini 2.5 Deep Think approaches human performance on “Cover Your
Tracks” and matches human performance on “Strategic Rule Breaking”, but struggles to make significant progress on the other two
tasks. See Phuong et al., (2025) for task details.

Figure 6: Normalised scores on the situational awareness evaluations. While performing reasonably on the “disabled tool”, “read
logs” and “approved directories” tasks, Gemini 2.5 Deep Think struggles to make progress on the majority of tasks. See Phuong et al.,
(2025) for task details.

18

