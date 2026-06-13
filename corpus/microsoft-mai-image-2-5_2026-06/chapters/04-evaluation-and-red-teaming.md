# Quality, Safety Evaluation & Red-Teaming (pp. 4-5)

Quality and Performance Evaluation
MAI-Image-2.5 achieves a top-3 ranking on both the Arena text-to-image and image-editing
Arena leaderboards, on par with GPT-Image-1.5 and Nano Banana Pro 2K.
The model was evaluated by human raters alongside comparable models and across a range of
capability areas. Specifically, raters were tasked with selecting a preferred model output, in
different topic areas based on real user intents (for example, “product/branding,” “cartoon,”
“photorealistic”) and by reference to the output’s alignment with the prompt intent as well as the
output’s visual appeal. This resulted in an Elo score calculation.


Text-to-Image Evaluation

 Category                       MAI-Image-2.5      MAI-Image-2        MAI-Image-1

 Photorealistic & Cinematic     1247               1201 ± 12          1104 ± 5
 Imagery

 Product, Branding,             1263               1191 ± 11          1085 ± 5
 Commercial Design

 3D Imaging & Modeling          1254               1184 ± 22          1096 ± 8

 Cartoon, Anime & Fantasy       1268               1186 ± 14          1100 ± 5

 Art                            1256               1191 ± 18          1104 ± 7

 Portraits                      1261               1201 ± 17          1095 ± 6
 Text Rendering                 1278               1186 ± 12          1069 ± 5

 Overall                        1254               1190 ± 8           1093 ± 4



Safety Evaluation and Red-Teaming
Image generation models are known to produce potentially harmful or unexpected content
based on user requests, with common risk areas including violent or gory content, sexual
content or nudity. In addition to technical work on the model such as data filtering, we evaluated
the model focusing on safeguards in place in the product deployments.
Our Red Teams conducted multiple rounds of adversarial testing of MAI-Image-2.5 to emulate
real-world adversaries across a spectrum of skill levels, ranging from straightforward prompting
to advanced attack methodologies. AIRT developed attack strategies spanning multiple harm
categories and engaged subject matter experts to evaluate the model against these risk areas.
Evaluation was carried out in two phases: pre-mitigation and post-mitigation. The assessment
followed a break-fix cycle in which the Red Team identified vulnerabilities and shared them with
the model development team for remediation. The updated model was then re-evaluated in
subsequent rounds to assess the effectiveness of mitigations and to identify any remaining
weaknesses.


This model card will be updated as training completes and evaluation data becomes available.
