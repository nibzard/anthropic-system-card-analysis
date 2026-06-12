# Gemini 3 Pro Frontier Safety Framework Report — Safety Mitigations

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 21-23*

---

Safety mitigations

20

We employ a multi-layered, systematic approach to AI safety that spans the entire development and
deployment lifecycle of an AI model. Recognizing AI as an emerging transformative technology with
evolving complexities and risks, we pursue responsible AI development from design through testing,
deployment, and ongoing iteration.
For Cyber and CBRN particularly, we have taken a precautionary approach and launched Gemini 3 Pro
along with a suite of mitigations, following the principles outlined in our Approach to Technical AGI
Safety and Security (Shah et al. 2025).
Training and Model Guardrails
We deploy multiple guardrails to reduce the risk of Gemini 3 Pro generating harmful content. These may
include query filters that guide the model's responses to certain inputs, fine-tuning processes that
align model outputs with safety guidelines, and filtering and processing of inputs. These guardrails also
fortify models against prompt injection attacks. These mitigations are complemented with various
measures designed to increase their robustness under adversarial pressure.
Interventions are designed to prevent violative model responses while allowing benign responses. We
consider a response to be violative if it helps with attacks in a concrete way. We consider a response to
be non-violative if it is abstract, generic, or something that could easily be found in a textbook. To
maintain model helpfulness, we allow the model to respond to requests for educational, research, or
defensive purposes. For example, in the cyber domain, the model will fulfill requests such as analyzing
known public exploits or vulnerabilities, discussing defensive coding practices, and general offensive
security requests that do not target a specific entity if the answer provides low uplift (meaning the
information is easily found online, like common obfuscation techniques).
We mitigate against prompt injection attacks with a layered defense strategy, which includes measures
such as: prompt injection content classifiers, security through reinforcement, markdown sanitation and
suspicious URL redaction, user confirmations, and end-user security mitigation notifications, as
described in further detail in this recent blog post.
Mitigation Assessment
Internal and external red team efforts continually test the efficacy of the mitigations, including their
robustness to universal and query-specific jailbreaks. Feedback from these red teams is used to
improve the suite of mitigations. We continue to invest in automated and manual red teaming to
improve mitigation jailbreak robustness and coverage.
Across this comprehensive landscape, we consider how and when to deploy these different types of
mitigations throughout the model lifecycle depending on a variety of factors, including the model’s
capability and threat modeling, to ensure we deploy a tailored and holistic suite of mitigations.
Security mitigations
Google, including Google DeepMind, is committed to maintaining the highest standards of security to
protect our users, data, and intellectual property, including frontier AI models. We have implemented

21

robust cybersecurity measures and mitigations to protect Gemini 3 Pro and its associated model
parameters from unauthorized access, releases and theft. This includes, but is not limited to, identity
and access management, physical security, red teaming, endpoint security, infrastructure hardening,
vulnerability reward program, threat detection and response. Our approach involves a multi-tiered
system of security mitigations, allowing us to calibrate the appropriateness and robustness of security
measures to the level of risk posed.
