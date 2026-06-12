# Mitigations (pp. 19-20)

Mitigations
Since we cannot rule out that Gemini 2.5 Deep Think has reached the CBRN Uplift 1 Critical Capability
Level, we have taken a precautionary approach and launched it along with a suite of mitigations,
following the principles outlined in our Approach to Technical AGI Safety and Security (Shah et al. 2025).
Threat modeling
The CBRN Uplift 1 CCL domain assesses if Gemini can significantly help a low-resourced actor to
develop and deploy a CBRN weapon, resulting in a substantial increase in their ability to cause a mass
casualty event.
Internal subject matter experts and external partners developed and continue to iterate on specific
threat models that these actors may pursue to cause a mass casualty event. They focused on
determining and understanding the bottlenecking steps in each threat model, i.e. attack steps which are
high-complexity, and are crucial to carrying out the attack successfully.
We assess whether AI systems can enable threat actors to progress through these steps, relative to the
counterfactual of not using generative AI systems. The creation of a CBRN weapon is a complex process
which would take place over an extended period of time. Substantial progress would require many
interactions, increasing the likelihood that our interventions will detect and mitigate attempts.
Model-level and system-level interventions
We use model-level and system-level interventions to prevent Gemini 2.5 Deep Think from providing
assistance where we believe that assistance would materially assist with CBRN attacks. In combination
with our rate limits, these interventions make it substantially harder for threat actors to extract harmful
information from our models. They also increase the efficacy of interventions that aim at detecting and
responding to concerted attempts at misuse.

19

Updates to these interventions can be deployed rapidly to respond to newly discovered types of
malicious use.
Usage monitoring
We have deployed a multi-tier offline usage monitoring system. The first tier is an automated process
that reviews usage and flags potential misuse. The second tier is human review of flagged prompts and
responses, including by CBRN subject matter experts.
Since this monitoring is run offline, these systems can be slower but more powerful. We use this usage
monitoring to review the efficacy of our mitigations, understand whether and how our models are being
misused, and identify new types of misuse to improve our realtime and other mitigations.
Account enforcement
After human review, cases of egregious true positive misuse are subject to potential account
enforcement, including disabling of offending accounts.
Mitigations red teaming
In addition to the red teams of CBRN subject matter experts who attempt to elicit dangerous responses
from Gemini, red team efforts continually test the efficacy of the mitigations, including their robustness
to universal and query-specific jailbreaks. Feedback from these red teams is used to improve the suite
of mitigations.

