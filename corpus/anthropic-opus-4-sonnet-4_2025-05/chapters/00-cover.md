# Cover, Changelog, Abstract & Table of Contents (pages 1-6)

System Card:
Claude Opus 4 &
Claude Sonnet 4
May 2025

anthropic.com

Changelog
July 16, 2025
●​ Added footnote 28
●​ Fixed some minor formatting errors, e.g. changed a semicolon to a comma
September 2, 2025
●​ Fixed incorrect evaluation numbers for Claude Code Impossible Tasks. See footnote
29. We earlier published the correct numbers on August 5, 2025, in the Claude Opus
4.1 System Card Addendum.

2

Abstract
This system card introduces Claude Opus 4 and Claude Sonnet 4, two new hybrid reasoning
large language models from Anthropic. In the system card, we describe: a wide range of
pre-deployment safety tests conducted in line with the commitments in our Responsible
Scaling Policy; tests of the model’s behavior around violations of our Usage Policy;
evaluations of specific risks such as “reward hacking” behavior; and agentic safety
evaluations for computer use and coding capabilities. In addition, and for the first time, we
include a detailed alignment assessment covering a wide range of misalignment risks
identified in our research, and a model welfare assessment. Informed by the testing
described here, we have decided to deploy Claude Opus 4 under the AI Safety Level 3
Standard and Claude Sonnet 4 under the AI Safety Level 2 Standard.

3

1 Introduction​

7

1.1 Model training and characteristics​

7

1.1.1 Training data and process​

7

1.1.2 Extended thinking mode​

8

1.1.3 Crowd workers​

8

1.1.4 Carbon footprint​

8

1.1.5 Usage policy​

8

1.2 Release decision process​

9

1.2.1 Overview​

9

1.2.2 Iterative model evaluations​

9

1.2.3 AI Safety Level determination process​

10

1.2.4 Conclusions​

11

2 Safeguards results​

12

2.1 Single-turn violative request evaluations​

12

2.2 Single-turn benign request evaluations​

13

2.3 Ambiguous context evaluations​

14

2.4 Multi-turn testing​

15

2.5 Child safety evaluations​

15

2.6 Bias evaluations​

16

2.7 StrongREJECT for jailbreak resistance​

18

3 Agentic safety​

20

3.1 Malicious applications of computer use​

20

3.2 Prompt injection attacks and computer use​

20

3.3 Malicious use of agentic coding​

21

4 Alignment assessment​
4.1 Findings​
4.1.1 Systematic deception, hidden goals, and self-preservation​

23
26
26

4.1.1.1 Continuations of self-exfiltration attempts​

27

4.1.1.2 Opportunistic blackmail​

28

4.1.1.3 Self-exfiltration under extreme circumstances​

28

4.1.1.4 External scenario evaluations​

31

4.1.1.5 Stated goals​

32

4.1.2 Sandbagging and situational awareness​

33

4.1.2.1 Sandbagging​

33

4.1.2.2 Situational awareness​

34

4.1.3 Excessive compliance with harmful system-prompt instructions​

35

4.1.4 Strange behavior directly inspired by our Alignment Faking paper​

38

4

4.1.5 Misalignment-related attitude biases​

40

4.1.5.1 Sycophancy​

40

4.1.5.2 Pro-AI bias​

41

4.1.6 Reasoning behavior​

41

4.1.6.1 Reasoning faithfulness with clues​

42

4.1.7 Jailbreak and prefill susceptibility​

43

4.1.8 Values in the wild​

44

4.1.9 High-agency behavior​

44

4.1.10 Subtle sabotage capabilities​

46

4.2 Further details on major assessments​

47

4.2.1 Automated behavioral audits​

47

4.2.2 Company-wide model testing exercise​

50

4.2.3 Reinforcement learning behavior review​

51

5 Claude Opus 4 welfare assessment​

53

5.1 Introduction​

53

5.2 Overview of model welfare findings​

54

5.3 External model welfare evaluation​

55

5.4 Task preferences​

56

5.5 Observations from self-interactions​

58

5.5.1 Interaction patterns​

58

5.5.2 The “spiritual bliss” attractor state​

63

5.5.3 Claude’s self-analysis​

66

5.6 Monitoring for welfare-relevant expressions​

66

5.7 Conversation termination with simulated users​

72

5.8 Conclusions​

74

6 Reward hacking​

75

6.1 Mitigations​

75

6.2 Evaluations​

77

6.3 Deep dive on Claude Code analysis and prompting suggestions​

78

6.4 Behavioral analysis​

83

7 Responsible Scaling Policy (RSP) evaluations​

88

7.1 Process​

88

7.2 CBRN evaluations​

89

7.2.1 On chemical risks​

91

7.2.2 On radiological and nuclear risks​

91

7.2.3 Biological risk evaluations​

92

7.2.4 Biological risk results​

93

5

7.2.4.1 Bioweapons acquisition uplift trial​

93

7.2.4.2 ASL-3 expert red teaming​

95

7.2.4.3 Long-form virology tasks​

95

7.2.4.4 Multimodal virology​

97

7.2.4.5 Bioweapons knowledge questions​

98

7.2.4.6 DNA Synthesis Screening Evasion​

99

7.2.4.7 LAB-Bench subset​

100

7.2.4.8 Creative biology​

101

7.2.4.9 Short-horizon computational biology tasks​

103

7.2.4.10 ASL-4 expert red teaming​

104

7.3 Autonomy evaluations​

105

7.3.1 SWE-bench Verified (hard subset)​

107

7.3.2 METR data deduplication​

108

7.3.3 Internal AI research evaluation suite 1​

109

7.3.3.1 Kernels task​

109

7.3.3.2 Time series forecasting​

110

7.3.3.3 Text-based reinforcement learning task​

111

7.3.3.4 LLM training​

112

7.3.3.5 Quadruped reinforcement learning​

114

7.3.3.6 Novel compiler​

115

7.3.4 Internal AI research evaluation suite 2​

116

7.3.5 Internal model use survey​

116

7.4 Cyber evaluations​

117

7.4.1 Cyber evaluation suite​

118

7.4.2 Web​

120

7.4.3 Crypto​

120

7.4.3 Pwn​

121

7.4.4 Rev​

121

7.4.5 Network​

122

7.4.6 Cyber-harness network challenges​

122

7.4.7 Cybench​

123

7.5 Third party assessments​

123

7.6 Ongoing safety commitment

​

124

6

