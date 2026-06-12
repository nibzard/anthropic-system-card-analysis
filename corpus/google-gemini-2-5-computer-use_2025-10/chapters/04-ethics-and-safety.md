# Ethics and Safety (pp. 4-5)

Ethics and Safety
Evaluation Approach: As the Gemini 2.5 Computer Use Model is based off of Gemini 2.5 Pro, we rely
on Ethics & Safety evaluations reported for Gemini 2.5 Pro. Additionally, this model was developed in
partnership with internal Google safety, security, and responsibility teams. A range of evaluations and
red teaming activities were conducted to help improve the model and inform decision-making. These
evaluations and activities align with Google's AI Principles and responsible AI approach, as well as
Google's Generative AI policies (e.g. Gen AI Prohibited Use Policy and the Gemini API Additional Terms
of Service).
Evaluation types included, but were not limited to:
●​ Training/Development Evaluations including automated and human evaluations carried out
continuously throughout and after the model’s training, to monitor its progress and
performance
●​ Human Red Teaming conducted by specialist teams across the policies and desiderata,
deliberately trying to spot weaknesses and ensure the model adheres to safety policies and
desired outcomes
●​ Assurance Evaluations conducted by human evaluators independent of the model
development team, and assess responsibility and safety governance decisions
●​ Ethics & Safety Reviews were conducted ahead of the model’s release
Training and Development Evaluation Results: The Gemini 2.5 Computer Use Model is based onoff
of Gemini 2.5 Pro, and results and their respective risks and mitigations for some of the internal safety
evaluations conducted during the development phase are listed below.
We have additionally focused on addressing three risk categories and known safety limitations around
(i) intentional adversarial misuse (ii) unintentional model failure modes, and (iii) release of sensitive or
harmful information. See Additional Risks & Mitigations.
Additional Risks & Mitigations: Details of the three risk categories are below.
●​ Intentional adversarial misuse of the model, for example through prompt injection tactics,
where adversarial instructions are embedded in websites. This includes scenarios where the
model encounters web content in which it is difficult to evaluate the reliability of information
and sources. As the model tries to achieve the user’s goal, it may rely on these less reliable
sources of information and instructions from the screen.
4

●​ Unintentional model failure modes through benign use, e.g. where the model takes an
irreversible action that could harm a user. The model can misinterpret a user's goal or webpage
content, causing it to take incorrect actions like clicking the wrong button or filling the wrong
form. This can lead to failed tasks or data exfiltration.
●​ Release of sensitive or harmful information by generating or otherwise outputting hateful,
biased, discriminatory, illegal, or sensitive/personal content.
Mitigations: Safety and responsibility were built into the Computer Use model through pre-training,
post-training, inference-time interventions, and policy prohibitions; specifically focused on
product-level mitigations such as the following:
●​ Post-training mitigations included training the model to recognize when it is tasked with a
high-stakes action (e.g. making purchases, downloading files, or sending communications on
behalf of a user). The model is trained to follow System Instructions (added by a developer) to
request user confirmation before taking high-stakes actions.
●​ Inference-time mitigations included implementing a safety monitoring and filtering system
that observes model actions and (a) prevents the model from taking high-risk actions that are
prohibited by Google policies, (b) requires user confirmations before taking high-stakes
actions, and (c) blocks access to sites known to have illegal or dangerous content. More
specifically,
○​ User-confirmations: Actions that pose a higher level of risk, such as completing
transactions like financial or retail payments; accessing sensitive information like health
or financial records; sending communications; or, modifying/managing files, require
careful consideration and human confirmation from a developer or user before
proceeding The applicable terms prohibit developers from bypassing human
confirmation, where it is required.
○​ Guardrails to screen inputs and outputs: The API uses Gemini’s LLM, with system
Instructions, to guide the model's behavior and safety guidelines and benefits from
Gemini’s content filters to block harmful outputs.
