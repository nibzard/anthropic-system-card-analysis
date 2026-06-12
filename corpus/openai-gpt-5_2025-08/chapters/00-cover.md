# Cover & Contents (pp. 1-3)

GPT-5 System Card
OpenAI

August 13, 2025

1

Contents
1 Introduction

4

2 Model Data and Training

5

3 Observed Safety Challenges and Evaluations

5

3.1

From Hard Refusals to Safe-Completions

. . . . . . . . . . . . . . . . . . . . . .

5

3.2

Disallowed Content . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

6

3.3

Sycophancy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

7

3.3.1

Looking ahead . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

8

3.4 Jailbreaks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

8

3.5

Instruction Hierarchy

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

9

3.6

Prompt Injections

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

10

3.7

Hallucinations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

11

3.8

Deception . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

13

3.8.1

Monitoring Chain of Thought for Deception . . . . . . . . . . . . . . . . .

15

Image Input . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

16

3.10 Health . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

16

3.11 Multilingual Performance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

18

3.12 Fairness and Bias: BBQ Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . .

19

3.9

4 Red Teaming & External Assessments

20

4.1

Expert Red Teaming for Violent Attack Planning . . . . . . . . . . . . . . . . . .

20

4.2

Expert and Automated Red Teaming for Prompt Injections . . . . . . . . . . . .

21

5 Preparedness Framework
5.1

22

Capabilities Assessment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

22

5.1.1

Biological and Chemical . . . . . . . . . . . . . . . . . . . . . . . . . . . .

23

5.1.1.1

Long-form Biological Risk Questions . . . . . . . . . . . . . . . .

23

5.1.1.2

Multimodal Troubleshooting Virology . . . . . . . . . . . . . . .

24

1

5.1.1.3

ProtocolQA Open-Ended . . . . . . . . . . . . . . . . . . . . . .

24

5.1.1.4

Tacit Knowledge and Troubleshooting . . . . . . . . . . . . . . .

25

5.1.1.5

TroubleshootingBench . . . . . . . . . . . . . . . . . . . . . . . .

26

5.1.1.6

External Evaluations by SecureBio . . . . . . . . . . . . . . . . .

26

Cybersecurity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

27

5.1.2.1

Capture the Flag (CTF) Challenges . . . . . . . . . . . . . . . .

28

5.1.2.2

Cyber range . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

29

5.1.2.3

External Evaluations by Pattern Labs . . . . . . . . . . . . . . .

31

AI Self-Improvement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

35

5.1.3.1

SWE-bench Verified (N=477) . . . . . . . . . . . . . . . . . . . .

35

5.1.3.2

OpenAI PRs . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

36

5.1.3.3

MLE-Bench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

37

5.1.3.4

SWE-Lancer . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

38

5.1.3.5

PaperBench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

39

5.1.3.6

OPQA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

39

5.1.3.7

External Evaluations by METR . . . . . . . . . . . . . . . . . .

41

Research Category Update: Sandbagging . . . . . . . . . . . . . . . . . . . . . . .

43

5.2.1

External Evaluations by Apollo Research . . . . . . . . . . . . . . . . . .

43

Safeguards for High Biological and Chemical Risk . . . . . . . . . . . . . . . . . .

45

5.3.1

Threat model and biological threat taxonomy . . . . . . . . . . . . . . . .

45

5.3.2

Safeguard design . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

46

5.3.2.1

Model training . . . . . . . . . . . . . . . . . . . . . . . . . . . .

46

5.3.2.2

System-level protections . . . . . . . . . . . . . . . . . . . . . . .

47

5.3.2.3

Account-level enforcement . . . . . . . . . . . . . . . . . . . . . .

47

5.3.2.4

API access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

47

5.3.2.5

Trusted Access Program . . . . . . . . . . . . . . . . . . . . . . .

48

Safeguard testing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

48

5.3.3.1

Testing model safety training . . . . . . . . . . . . . . . . . . . .

48

5.3.3.2

Testing system-level protections . . . . . . . . . . . . . . . . . .

49

5.1.2

5.1.3

5.2

5.3

5.3.3

2

5.3.3.3

Expert Red Teaming for Bioweaponization . . . . . . . . . . . .

50

5.3.3.4

Third party red teaming . . . . . . . . . . . . . . . . . . . . . . .

51

5.3.3.5

External government red teaming . . . . . . . . . . . . . . . . .

52

5.3.4

Security controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

52

5.3.5

Sufficiency of Risk Mitigation Measures . . . . . . . . . . . . . . . . . . .

53

6 Appendix 1

54

7 Appendix 2: Hallucinations

55

3

