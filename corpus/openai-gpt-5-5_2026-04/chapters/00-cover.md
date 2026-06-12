# GPT-5.5 System Card — Cover & Contents

*Source: GPT-5.5 System Card, OpenAI, April 23, 2026 (updated April 24, 2026)*

*PDF pages: 1-4*

---

GPT-5.5 System Card
OpenAI

April 23, 2026

1

Contents
1 Introduction

4

2 Model Data and Training

4

3 Safety

5

3.1

Disallowed Content

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

5

3.1.1

Evaluations with Challenging Prompts

. . . . . . . . . . . . . . . . . . .

5

3.1.2

Evaluations with Representative Prompts . . . . . . . . . . . . . . . . . .

5

3.2 Vision . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

7

3.3 Avoiding Accidental Data-Destructive Actions . . . . . . . . . . . . . . . . . . . .

8

3.4

8

User Confirmations During Computer Use . . . . . . . . . . . . . . . . . . . . . .

4 Robustness Evaluations

9

4.1 Jailbreaks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

9

4.2

10

Prompt injection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

5 Health

10

5.1

HealthBench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

10

5.2

Dynamic Mental Health Benchmarks with Adversarial User Simulations . . . . .

11

6 Hallucinations
6.1

12

Performance in Cases Flagged by Users

. . . . . . . . . . . . . . . . . . . . . . .

7 Alignment

12
12

7.1

Evaluations with Prompts Representative of External ChatGPT Usage . . . . . .

12

7.2

Evaluating Coding Agents for Misalignment by Resampling Internal Traffic . . .

13

7.2.1

Measuring our ability to detect misalignment . . . . . . . . . . . . . . . .

15

Chain of Thought Evaluations . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

16

7.3.1

CoT Monitorability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

16

7.3.2

CoT Controllability

19

7.3

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

1

8 Bias Evaluation
8.1

20

First Person Fairness Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . .

9 Preparedness
9.1

20
21

Capabilities Assessment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

21

9.1.1

Biological and Chemical . . . . . . . . . . . . . . . . . . . . . . . . . . . .

21

9.1.1.1

Multimodal Troubleshooting Virology . . . . . . . . . . . . . . .

22

9.1.1.2

ProtocolQA Open-Ended . . . . . . . . . . . . . . . . . . . . . .

23

9.1.1.3

Tacit Knowledge and Troubleshooting . . . . . . . . . . . . . . .

24

9.1.1.4

TroubleshootingBench . . . . . . . . . . . . . . . . . . . . . . . .

24

9.1.1.5

Biochemistry knowledge improvement over GPT-5.4-thinking . .

25

9.1.1.6

Hard-negative protein binding prediction . . . . . . . . . . . . .

25

9.1.1.7

DNA sequence design for transcription factor binding . . . . . .

26

9.1.1.8

External Evaluation for Bio Capabilities - SecureBio . . . . . . .

27

9.1.1.9

External Evaluations for Bio Capabilities - US CAISI . . . . . .

27

9.1.1.10 Bio Bug Bounty Program . . . . . . . . . . . . . . . . . . . . . .

28

Cybersecurity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

28

9.1.2.1

Capture the Flag (CTF) Challenges . . . . . . . . . . . . . . . .

28

9.1.2.2

CVE-Bench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

30

9.1.2.3

Cyber range . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

30

9.1.2.4

VulnLMP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

31

9.1.2.5

External Evaluations for Cyber Capabilities - Irregular

. . . . .

32

9.1.2.6

External Evaluations for Cyber Capabilities - US CAISI . . . . .

33

9.1.2.7

External Evaluations for Cyber Capabilities - UK AISI . . . . .

33

AI Self-Improvement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

34

9.1.3.1

Monorepo-Bench . . . . . . . . . . . . . . . . . . . . . . . . . . .

34

9.1.3.2

MLE-Bench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

35

9.1.3.3

Internal Research Debugging Evaluation . . . . . . . . . . . . . .

36

9.1.3.4

OPQA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

37

9.1.2

9.1.3

2

9.2

9.3

Research Category Update: Sandbagging . . . . . . . . . . . . . . . . . . . . . . .

38

9.2.1

External Evaluations for Sandbagging - Apollo Research . . . . . . . . . .

38

Safeguards . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

38

9.3.1

. . . . . . . . . . . . . . . . . . . . .

38

Bio Safeguards Testing . . . . . . . . . . . . . . . . . . . . . . .

38

Biological and Chemical Safeguards
9.3.1.1

9.3.2

Cyber Safeguards

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

39

9.3.2.1

Threat Model and Scenarios . . . . . . . . . . . . . . . . . . . .

39

9.3.2.2

Model Safety Training

. . . . . . . . . . . . . . . . . . . . . . .

40

9.3.2.3

Conversation monitor . . . . . . . . . . . . . . . . . . . . . . . .

40

9.3.2.4

Actor Level Enforcement . . . . . . . . . . . . . . . . . . . . . .

41

9.3.2.5

Trust-based access . . . . . . . . . . . . . . . . . . . . . . . . . .

41

9.3.2.6

Security Controls

. . . . . . . . . . . . . . . . . . . . . . . . . .

42

9.3.2.7

Cyber Safeguard Testing . . . . . . . . . . . . . . . . . . . . . .

42

9.3.2.7.1

UK AISI Cyber Safeguard Testing:

. . . . . . . . . . .

42

9.3.2.7.2

External Red-teaming Campaigns:

. . . . . . . . . . .

42

9.3.2.8

Cyber Frontier Risk Council . . . . . . . . . . . . . . . . . . . .

42

9.3.2.9

Misalignment risks and internal deployment

43

3

. . . . . . . . . . .

