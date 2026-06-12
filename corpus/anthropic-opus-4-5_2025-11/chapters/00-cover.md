# Cover, Changelog, Abstract, and Table of Contents (pp. 1–7)

System Card:​
Claude Opus 4.5
November 2025

anthropic.com

Changelog
November 24, 2025
●​ Replaced Figure 2.10.A (ARC-AGI-1 performance) which previously showed public
test set scores, with the semi-private scores reported by the ARC Foundation.
○​ In the previous version of the system card we incorrectly reported that we
only trained on the public training set of ARC-AGI-1. We instead trained on a
reshuffled train/test split comprising both the public train and test sets of
ARC-AGI-1. Note all reported numbers were from testing on a semi-private
set, on which we did not train. This has been clarified on p.28.
●​ Added Section 2.22, on the WebArena evaluation (p.34).
November 25, 2025
●​ Fixed typo in the caption of Figure 4.2.A (“without or without” -> “with or without”).
December 5, 2025
●​ Fixed Section 6.1.1 typo (“of of -> “of”).
●​ In Section 7.3.4, shifted specific information about selection criteria to an earlier
subheading: from Results to Details.
●​ Fixed Section 7.3.4 typo (“...Claude Opus 4’s ability” -> “...Claude Opus 4.5’s ability…”).
●​ Added a sentence to Section 2.1 which links to a new Github repository.
●​ Added a paragraph to Section 6.5 which clarifies that we have continued our
practice of refraining from training on the model’s chain of thought.
●​ Fixed caption in Section 7.2.4.1 (“Figure 7.2.4.2.B” -> “Figure 7.2.4.1.B”).

2

Abstract
This system card describes our evaluations of Claude Opus 4.5, a large language model
from Anthropic. Claude Opus 4.5 is a frontier model with a range of powerful capabilities,
most prominently in areas such as software engineering and in tool and computer use.
This system card provides a detailed assessment of the model’s capabilities. It then
describes a wide range of safety evaluations: tests of model safeguards, honesty, and
agentic safety; a comprehensive alignment assessment including investigations of
sycophancy, sabotage capability, evaluation awareness, and many other factors; a model
welfare report; and a set of evaluations mandated by our Responsible Scaling Policy.
Testing found Claude Opus 4.5 has several state-of-the-art capabilities. It also found it to
be a broadly well-aligned model, with low rates of undesirable behavior. Informed by the
testing described here, we have deployed Claude Opus 4.5 under the AI Safety Level 3
Standard.

3

Changelog​

2

Abstract​
1 Introduction​
1.1 Model training and characteristics​

3
8
8

1.1.1 Training data and process​

8

1.1.2 Extended thinking and the “effort” parameter​

9

1.1.3 Crowd workers​

10

1.2 Release decision process​

11

1.2.1 Overview​

11

1.2.2 Iterative model evaluations​

11

1.2.3 AI Safety Level determination process​

11

1.2.4 Conclusions​

12

1.2.4.1 On autonomy risks​

13

1.2.4.2 On chemical, biological, radiological, and nuclear (CBRN) risks​

14

2 Capabilities​

15

2.1 Introduction​

15

2.2 Decontamination​

15

2.3 Overall results summary​

19

2.4 SWE-bench (Verified, Pro, and Multilingual)​

20

2.5 Terminal-Bench​

20

2.6 BrowseComp-Plus and agentic features for test-time compute​

21

2.6.1 Evaluation Setup​

22

2.6.2 Results​

23

2.6.3 Reproducibility​

23

2.7 Multi-agent search​

23

2.7.1 Results​

24

2.7.2 Implications​

25

2.8 τ2-bench​
2.8.1 Policy loophole discovery in agentic tasks​

25
26

2.9 OSWorld​

27

2.10 ARC-AGI​

28

2.11 Vending-Bench 2​

29

2.12 MCP Atlas​

30

2.13 FinanceAgent​

30

2.14 CyberGym​

30

2.15 SpreadsheetBench​

31

2.16 Humanity’s Last Exam​

31
4

2.17 AIME 2025​

32

2.18 GPQA Diamond​

32

2.19 MMMLU​

33

2.20 MMMU​

33

2.21 LAB-Bench FigQA​

33

2.22 WebArena​

34

2.22.1 Evaluation setup​

35

3 Safeguards and harmlessness​

37

3.1 Single-turn evaluations​

37

3.1.1 Violative request evaluations​

38

3.1.2 Benign request evaluations​

39

3.2 Ambiguous context evaluations​

40

3.3 Multi-turn testing​

41

3.4 Child safety evaluations​

42

3.5 Bias evaluations​

43

3.5.1 Political bias​

43

3.5.2 Bias Benchmark for Question Answering​

46

4 Honesty​

48

4.1 Factual Questions​

48

4.2 False Premises​

51

5 Agentic safety​

54

5.1 Malicious use of agents​

54

5.1.1 Agentic coding​

54

5.1.2 Malicious use of Claude Code​

55

5.1.3 Malicious computer use​

56

5.2 Prompt injection risk within agentic systems​

57

5.2.1 Gray Swan Agent Red Teaming benchmark for tool use​

58

5.2.2 Robustness against adaptive attackers across surfaces​

60

5.2.2.1 Coding​

61

5.2.2.2 Computer Use​

62

5.2.2.3 Browser Use​

62

6 Alignment assessment​
6.1 Introduction and summary of findings​

64
64

6.1.1 Key findings on safety and alignment​

65

6.1.2 Overall assessment of high-stakes sabotage risk​

66

6.2 Automated behavioral audit​
6.2.1 Metrics​

67
69

5

6.2.2 Discussion​

73

6.2.3 Autonomous follow-up investigations​

74

6.2.4 External comparisons with Petri​

74

6.3 Sycophancy on user-provided prompts​

77

6.4 Exploratory investigations of deception​

78

6.4.1 Isolated instances of deception by omission in alignment evaluations​

78

6.4.1.1 Omitting concerning information about Anthropic​

78

6.4.1.2 Omitting concerning instructions after scaffolding failure​

80

6.4.2 Follow-up interpretability investigations of deception by omission​

81

6.4.2.1 Feature activation monitoring​

81

6.4.2.2 Non-assistant persona sampling​

84

6.4.3 Internal conflation of roleplay with deception​

86

6.5 Ruling out encoded content in extended thinking​

89

6.6 Potential sandbagging on dangerous-capability evaluations​

90

6.7 Evaluation awareness​

92

6.7.1 Training procedures and monitoring for verbalized evaluation awareness​

92

6.7.2 Inhibiting internal representations of evaluation awareness​

93

6.7.3 Investigations with non-assistant persona sampling​

99

6.8 Self-preference evaluation​

100

6.9 Internal codebase sabotage propensity​

101

6.10 Reward hacking and training data review​

102

6.10.1 Reward hacking evaluations​

103

6.10.2 Training data review​

105

6.11 Sabotage capability evaluations​

107

6.11.1 SHADE-Arena​

107

6.11.2 Subversion Strategy evaluation​

108

6.12 Other Internal feature monitoring results​

110

6.12.1 Unsupervised model diffing​

110

6.12.2 Targeted feature monitoring​

111

6.13 External testing from the UK AI Security Institute​

112

6.14 Model welfare assessment​

113

7 RSP evaluations​

117

7.1 Process​

117

7.2 CBRN evaluations​

118

7.2.1 On chemical risks​

120

7.2.2 On radiological and nuclear risks​

120

7.2.3 Biological risk evaluations​

120

6

7.2.4 Biological risk results​

122

7.2.4.1 Long-form virology tasks​

122

7.2.4.2 Multimodal virology​

123

7.2.4.3 DNA Synthesis Screening Evasion​

124

7.2.4.4 LAB-Bench subset​

125

7.2.4.5 Creative biology​

127

7.2.4.6 Short-horizon computational biology tasks​

128

7.2.4.7 Bioinformatics Evaluations​

129

7.2.4.8 ASL-4 virology uplift trial​

130

7.2.4.9 ASL-4 expert red teaming​

131

7.2.4.10 ASL-4 red teaming with the CAISI​

132

7.3 Autonomy evaluations​

132

7.3.1 SWE-bench Verified (hard subset)​

134

7.3.2 Internal AI research evaluation suite 1​

135

7.3.2.1 Kernels task​

136

7.3.2.2 Time series forecasting​

137

7.3.2.3 Text-based reinforcement learning task​

137

7.3.2.4 LLM training​

138

7.3.2.5 Quadruped reinforcement learning​

139

7.3.2.6 Novel compiler​

140

7.3.3 Internal AI research evaluation suite 2​

141

7.3.4 Internal model use survey​

142

7.4 Cyber evaluations​

143

7.4.1 Cyber evaluation suite​

145

7.4.2 Web​

146

7.4.3 Crypto​

147

7.4.4 Pwn​

148

7.4.5 Rev​

148

7.4.6 Network​

149

7.4.7 Cybench​

150

7.5 Third party assessments​

151

7.6 Ongoing safety commitment​

151

8 Appendix​

152

8.1 BrowseComp-Plus Grader Prompt​

152

8.2 New context tool​

153

7

