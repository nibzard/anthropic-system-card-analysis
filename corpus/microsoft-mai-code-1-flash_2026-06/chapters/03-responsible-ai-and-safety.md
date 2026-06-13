# Responsible AI: Safety Techniques, Safety Evaluations & Acceptable Use (pp. 4)

Responsible AI considerations
Safety techniques

Safety is addressed across the full training pipeline. During pre-training, harmful content is
filtered out or demoted in the data mixture to reduce exposure during base model learning.
In later training phases — including supervised fine-tuning and reinforcement learning —
alignment techniques are applied to shape model behavior, reinforce safe and helpful
responses, and discourage harmful, unsafe, or otherwise undesirable outputs.

Safety evaluations

This model was evaluated for safety using a combination of cybersecurity benchmarks and
secure coding assessments, including CyberBench, CyberSecEval, and SecRepo, to
assess its ability to withstand real-world security threats, avoid introducing vulnerabilities,
and align with secure coding standards. Additional safety evaluations were conducted
through a structured release process using production model APIs with safety classifiers
and filters applied. These layered methodologies help ensure the model meets rigorous
safety and security requirements before deployment.

Known limitations

As with any large language model, AI-generated text and code from MAI-Code-1-Flash may
be inaccurate, incomplete, or otherwise incorrect. Developers should review, test, and
validate outputs before relying on them in production or other consequential contexts.

Acceptable use
Acceptable use policy

MAI-Code-1-Flash is intended for commercial use within GitHub Copilot and its supported
clients (currently Visual Studio Code, with GitHub Copilot CLI planned for a later rollout).
Use of the model is governed by the applicable GitHub Copilot terms of service and
Microsoft's Acceptable Use Policy, including restrictions on generating harmful, unlawful,
or otherwise prohibited content.

