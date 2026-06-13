# Quality, Safety Evaluation & Red-Teaming (pp. 4)

Quality and Performance Evaluation
The model was evaluated by human raters alongside comparable models and across a range of
capability areas. Specifically, raters were tasked with selecting a preferred model output, in
different topic areas based on real user intents (for example, “product/branding,” “cartoon,”
“photorealistic”) and by reference to the output’s alignment with the prompt intent as well as the
output’s visual appeal.

Safety Evaluation and Red-Teaming
Image generation models are known to produce potentially harmful or unexpected content
based on user requests, with common risk areas including violent or gory content, sexual
content or nudity. In addition to technical work on the model such as data filtering, we evaluated
the model focusing on safeguards in place in the product deployments.
Our Red Teams conducted multiple rounds of adversarial testing of MAI-Image-2.5-Flash to
emulate real-world adversaries across a spectrum of skill levels, ranging from straightforward
prompting to advanced attack methodologies. AIRT developed attack strategies spanning
multiple harm categories and engaged subject matter experts to evaluate the model against
these risk areas.
Evaluation was carried out in two phases: pre-mitigation and post-mitigation. The assessment
followed a break-fix cycle in which the Red Team identified vulnerabilities and shared them with
the model development team for remediation. The updated model was then re-evaluated in
subsequent rounds to assess the effectiveness of mitigations and to identify any remaining
weaknesses.


This model card will be updated as training completes and evaluation data becomes available.
