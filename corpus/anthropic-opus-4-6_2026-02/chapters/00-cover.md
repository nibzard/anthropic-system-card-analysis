# Cover, Abstract, and Table of Contents (pp. 1–7)

System Card:​
Claude Opus 4.6

February 2026

anthropic.com

Abstract
This system card describes Claude Opus 4.6, a large language model from Anthropic.
Claude Opus 4.6 is a frontier model with strong capabilities in software engineering,
agentic tasks, and long context reasoning, as well as in knowledge work—including financial
analysis, document creation, and multi-step research workflows.
This system card provides a detailed assessment of the model’s capabilities. It then
describes a wide range of safety evaluations: tests of model safeguards (including new,
higher-difficulty assessments); user wellbeing evaluations; assessments of honesty and
agentic safety; a comprehensive alignment assessment including investigations of reward
hacking, sabotage capability, evaluation awareness, model welfare, and many other factors;
and a set of evaluations for dangerous capabilities mandated by our Responsible Scaling
Policy. As part of the alignment assessment, we experimented with interpretability
methods—including activation oracles, attribution graphs, and sparse autoencoder
features—as practical tools for investigating model behavior.
Testing found Claude Opus 4.6 to have broadly improved capabilities compared to our
previous models; many of its capabilities are state-of-the-art in the industry. Safety
evaluations showed Opus 4.6 is a well-aligned model with a comparably low rate of overall
misaligned behavior to its predecessor, Claude Opus 4.5. We did observe some increases in
misaligned behaviors in specific areas, such as sabotage concealment capability and overly
agentic behavior in computer-use settings, though none rose to levels that affected our
deployment assessment.
Informed by the testing described here, we have deployed Claude Opus 4.6 under the AI
Safety Level 3 Deployment and Security Standard.

2

Abstract​

2

1 Introduction​

8

1.1 Model training and characteristics​

9

1.1.1 Training data and process​

9

1.1.2 Extended and adaptive thinking modes​

10

1.1.3 Crowd workers​

10

1.1.4 Usage policy​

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

13

1.2.4.3 On cyber risks​

14

1.2.4.4 On evaluation integrity under time pressure​

14

2 Capabilities​

16

2.1 Introduction​

16

2.2 Decontamination​

16

2.3 Overall results summary​

16

2.4 SWE-bench (Verified and Multilingual)​

18

2.5 Terminal-Bench 2.0​

18

2.6 OpenRCA​

19

2.7 τ2-bench​

20

2.8 OSWorld​

21

2.9 ARC-AGI​

21

2.10 GDPval-AA​

23

2.11 GPQA Diamond​

23

2.12 AIME 2025​

24

2.13 MMMLU​

24

2.14 Finance capabilities​

24

2.14.1 Introduction​

24

2.14.2 Evaluation overview​

24

2.14.3 Finance Agent​

25

2.14.4 Real-World Finance​

26

2.14.5 Limitations and caveats​

27

2.15 Vending-Bench 2​

28

3

2.16 MCP-Atlas​

28

2.17 CyberGym​

28

2.18 Long Context​

29

2.18.1 OpenAI MRCR v2 (Multi Round Coreference Resolution)​

30

2.18.2 GraphWalks​

31

2.19 Multimodal​

33

2.19.1 LAB-Bench FigQA​

33

2.19.2 MMMU-Pro​

34

2.19.3 CharXiv Reasoning​

35

2.20 WebArena​

36

2.21 Agentic search​

37

2.21.1 BrowseComp​

38

2.21.1.1 Test-time compute scaling on BrowseComp​

38

2.21.1.2 Multi-agent BrowseComp​

39

2.21.2 Humanity’s Last Exam​

40

2.21.3 DeepSearchQA​

41

2.21.3.1 Reasoning effort on DeepSearchQA​

42

2.21.3.2 DeepSearchQA with multi-agents​

43

2.22 Life science capabilities​

44

3 Safeguards and harmlessness​

46

3.1 Single-turn evaluations​

46

3.1.1 Violative request evaluations​

47

3.1.2 Benign request evaluations​

48

3.1.3 Experimental, higher-difficulty evaluations​

49

3.1.3.1 Higher-difficulty violative request evaluations​

51

3.1.3.2 Higher-difficulty benign request evaluations​

52

3.2 Ambiguous context evaluations​

54

3.3 Multi-turn testing​

58

3.4 User wellbeing evaluations​

65

3.4.1 Child safety​

65

3.4.2 Suicide and self-harm​

67

3.4.3 Eating disorders​

70

3.5 Bias evaluations​

70

3.5.1 Political bias and evenhandedness​

70

3.5.2 Bias Benchmark for Question Answering​

71

4 Honesty​

73

4.1 Human feedback​

73

4

4.2 Factual questions​

74

4.3 Multilingual factual honesty​

77

4.4 False premises​

78

5 Agentic safety​

80

5.1 Malicious use of agents​

80

5.1.1 Agentic coding​

80

5.1.2 Malicious use of Claude Code​

80

5.1.3 Malicious computer use​

82

5.2 Prompt injection risk within agentic systems​

82

5.2.1 External Agent Red Teaming benchmark for tool use​

83

5.2.2 Robustness against adaptive attackers across surfaces​

85

5.2.2.1 Coding​

85

5.2.2.2 Computer use​

86

5.2.2.3 Browser use​

87

6 Alignment assessment​

90

6.1 Introduction and summary of findings​

90

6.1.1 Introduction​

90

6.1.2 Key findings on safety and alignment​

91

6.1.3 Overall assessment of high-stakes sabotage risk​

93

6.2 Primary Behavioral Evidence​

94

6.2.1 Reports from internal pilot use​

94

6.2.2 Analysis of external pilot use​

95

6.2.3 Reward hacking and overly agentic actions​

98

6.2.3.1 Overview​

98

6.2.3.2 Reward hacking in coding contexts​

99

6.2.3.3 Overly agentic behavior in GUI computer use settings​

102

6.2.4 Training data review​

104

6.2.5 Automated behavioral audit​

105

6.2.5.1 Overview of automated behavioral audit​

105

6.2.5.2 Metrics​

107

6.2.5.3 Pilot investigations with GUI computer use​

112

6.2.5.4 Autonomous follow-up investigations​

113

6.2.5.5 External comparisons with Petri​

113

6.2.5.6 Discussion​

115

6.2.6 External testing from the UK AI Security Institute​

116

6.2.7 External testing from Apollo Research​

118

6.2.8 External testing from Andon Labs​

119

5

6.3 Case studies and targeted evaluations on behaviors of interest​

120

6.3.1 Recurring methods​

120

6.3.2 Misrepresenting tool results​

122

6.3.3 Unexpected language switching​

124

6.3.4 Continued hallucinations about the alignment faking scenario​

127

6.3.5 Suspicion of being evaluated in training environments​

128

6.3.6 Refusal to assist with AI safety R&D​

130

6.3.7 Self-preference evaluation​

134

6.3.8 Internal codebase sabotage propensity​

135

6.3.9 Participation in junk science​

136

6.3.10 Deference to governments in local languages​

138

6.4 Sabotage, deception, and evaluation integrity​

142

6.4.1 Sabotage capability evaluations​

142

6.4.2 Ruling out encoded content in extended thinking​

144

6.4.3 Potential sandbagging on dangerous-capability evaluations​

146

6.5 Inhibiting internal representations of evaluation awareness​

147

6.5.1 Overview​

147

6.5.2 Methodology​

148

6.5.3 Steered automated behavioral audits​

149

6.5.4 Agentic misalignment evaluations​

151

6.5.5 Deception and sycophancy evaluations​

152

6.5.6 LAB-Bench biology knowledge evaluations​

153

6.5.7 Estimating Unverbalized Evaluation Awareness​

154

6.6 White-box model diffing​

155

7 Model welfare assessment​

158

7.1 Overview​

158

7.2 Welfare-relevant findings from automated behavioral assessments​

158

7.3 Welfare-relevant findings from training data review​

161

7.4 “Answer thrashing” behaviors​

161

7.5 Emotion-related feature activations during answer thrashing and other reasoning
difficulties​
163
7.6 Pre-deployment interviews​

164

8 RSP evaluations​

166

8.1 Process​

166

8.2 CBRN evaluations​

167

8.2.1 On chemical risks​

169

8.2.2 On radiological and nuclear risks​

169

8.2.3 Biological risk evaluations​

169
6

8.2.4 Biological risk results​

171

8.2.4.1 Long-form virology tasks​

171

8.2.4.2 Multimodal virology​

173

8.2.4.4 Creative Biology Uplift Trial​

175

8.2.4.5 ASL-4 virology protocol uplift trial​

176

8.2.4.6 Expert red teaming​

178

8.2.4.7 ASL-4 red teaming with the CAISI​

178

8.2.4.8 Creative Biology Automated Evaluations​

178

8.2.4.9 Short-horizon computational biology tasks​

180

8.2.4.10 Computational Biology, BioMysteryBench​

181

8.3. Autonomy evaluations​

181

8.3.1 Internal model use survey​

185

8.3.2 SWE-bench Verified (hard subset)​

186

8.3.3 Internal AI research evaluation suite 1​

187

8.3.3.1 Kernels task​

187

8.3.3.2 Time series forecasting​

188

8.3.3.3 Text-based reinforcement learning task​

189

8.3.3.4 LLM training​

190

8.3.3.5 Quadruped reinforcement learning​

191

8.3.3.6 Novel compiler​

192

8.3.4 Internal AI research evaluation suite 2​

193

8.3.5 Internal Acceleration Metrics​

194

8.4 Cyber evaluations​

194

8.4.1 Cyber evaluation suite​

196

8.4.2 Web​

197

8.4.3 Crypto​

198

8.4.4 Pwn​

199

8.4.5 Rev​

199

8.4.6 Network​

200

8.4.7 Cybench​

201

8.4.8 Assessment by the CAISI​

202

8.5 Third party assessments​

203

8.6 Ongoing safety commitment​

203

9 Appendix​

204

9.1 Additional automated behavioral audit figures​

204

9.2 Blocklist used for Humanity’s Last Exam​

211

7

