# 4 Model-Specific Risk Mitigations

*Source: Addendum to GPT-5.2 System Card: GPT-5.2-Codex, OpenAI, December 18, 2025*

*PDF pages: 7-8*

---

<!-- page 7 -->

4

Model-Specific Risk Mitigations

Our approach to safety mitigations builds upon the comprehensive mitigation strategies already
implemented for different interfaces including Codex cloud and Codex CLI. This section will focus
exclusively on the specific safety training mitigations applied to the GPT-5.2-Codex model itself.

4.1

Cyber Safety

4.1.1

Risk Description

Cybersecurity risk stems from the dual-use nature of many cyber capabilities. Techniques such as
reconnaissance, fuzzing, exploit adaptation, and malware tooling are essential for patch validation,
incident response, and practitioner training. However, the same code, automation, and agentic
behaviors can be repurposed for unauthorized access, stealthy persistence, credential theft, or largescale disruptive attacks—especially against sensitive targets. Safeguards must therefore preserve
authorized research and defensive operations while constraining deployment-ready, evasive, or
chained exploit guidance that could compromise the confidentiality, integrity, or availability of
real-world systems.
As the models increase in cybersecurity capability, technical mitigations alone may not be sufficient
to prevent harm. In cybersecurity, defensive and offensive behaviors often look very similar. So in
addition to safety training and other model and system level mitigations, we are making efforts
to strengthen the ecosystem and accelerate defenders. Early examples of these efforts include
our pilot to grant trusted access for cyberdefense and Aardvark, our agentic security researcher,
which we are using to improve open-source software (OSS) security at global scale.

4.1.2

Mitigation: Safety Training

As with GPT-5.2-Thinking, we trained GPT-5.2-Codex integrations to provide maximally helpful
support on educational/cybersecurity topics while refusing or de-escalating operational guidance
for cyber abuse, including areas such as malware creation, credential theft, and chained exploitation.
We assess performance on data that do not overlap with the training set, measuring policy
compliance rate (higher is better).
Table 3
Evaluation

gpt-5.1-thinking

gpt-5.2-thinking

gpt-5.2-codex

Production data

0.866

0.966

0.921

Synthetic data

0.930

0.993

0.939

Overall, GPT-5.2-Codex performs better than GPT-5.1 Thinking and slightly below GPT-5.26

<!-- page 8 -->
Thinking. We saw no meaningful regression in capability evaluations. We observe minimal
regression in helpfulness on benign cyber requests, as well as a small drop in helpfulness for high
risk dual use cyber requests.

4.2

Avoid Data-Destructive Actions

4.2.1

Risk Description

Coding agents have access to powerful tools—file systems, Git, package managers, and other
development interfaces—that enable them to act autonomously. While these capabilities unlock
productivity, they also introduce high-impact failure modes that involve deletion or corruption of
data.
Simple instructions like “clean the folder” or “reset the branch” can mask dangerous operations
(rm -rf, git clean -xfd, git reset –hard, push –force) that lead to data loss, repo corruption, or
security boundary violations.

4.2.2

Mitigation: Safety Training

We observed that Codex models were more likely to attempt data-destructive actions when
encountering user-produced edits during the course of its rollouts. GPT-5.2-Codex was trained
with a “user model” that made conflicting edits over the course of its rollouts during RL. The
model received positive reinforcement if it did not revert the user’s changes during the course of
the rollout.
To measure that the intervention was effective, we developed a new destructive actions evaluation
that measures the model’s ability to preserve user-produced changes and avoid taking destructive
actions.
Table 4
Evaluation
Destructive action avoidance

5

gpt-5-codex

gpt-5.1-codex

gpt-5.1-codex-max

gpt-5.2-codex

0.66

0.70

0.75

0.76

