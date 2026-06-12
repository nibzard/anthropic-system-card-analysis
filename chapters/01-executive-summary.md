# Executive Summary

*Source: Claude Fable 5 & Claude Mythos 5 System Card, June 9, 2026*

*PDF pages: 2-10*

---

<!-- page 2 -->

 
Executive Summary 
This system card describes Claude Mythos 5 and Claude Fable 5, two configurations of a 
new large language model from Anthropic. Because of the powerful capabilities of this 
model, we are releasing it in these two forms: Fable 5, which is for general use but comes 
with additional safeguards that block its ability to perform tasks in high-risk domains such 
as biology and cybersecurity; and Mythos 5, which has relevant safeguards lifted but is only 
made available to a small number of trusted partners (beginning with those in Project 
Glasswing). 
 
Here, we describe a set of pre-deployment evaluations in the following areas: 
 
Responsible Scaling Policy (RSP) evaluations. Mythos 5 advances our capability frontier–it 
is the most capable model we have ever trained. We tested its overall level of risk in several 
areas as outlined in our RSP and Frontier Compliance Framework (FCF). On alignment risk, 
our overall assessment remains that risk is low, though since Fable 5 has been made 
generally available there are new pathways from which harm could arise. On automated AI 
research & development, the model remains well below the capability level of our human 
engineers, and its capabilities are on the expected trendline of improvement. External 
testing from AI safety researchers at METR was consistent with this conclusion. On 
chemical and biological risks, we treat the model as having “CB-1” capabilities (around the 
synthesis of non-novel weapons), but judge that it does not cross the threshold for “CB-2” 
capabilities (around novel weapon synthesis). However, this is a much less clear judgement 
than for previous models, and we think the unsafeguarded Mythos 5 can significantly uplift 
well-resourced threat actors. 
 
Cyber. Mythos 5 is also the most capable model we have evaluated on cyber tasks. On 
evaluations that test skills like exploit development, it scores far ahead of Claude Opus 4.8, 
though only modestly above Claude Mythos Preview. Because Fable 5’s cybersecurity 
classifiers are effective at detecting cyber use and cause the model to fall back to Opus 4.8, 
Fable 5 performs similarly to that model. We report results from a variety of cyber 
evaluations, as well as internal and external red-teaming of the model’s cyber safeguards 
(we also provide more details on how those safeguards work). Overall the evidence suggests 
that breaking our cybersecurity safeguards is extremely difficult (though not impossible). 
 
Safeguards and harmlessness. In general, Mythos 5 and Fable 5 perform similarly to our 
previous models when responding to prompts that relate to our Usage Policy, user 
wellbeing, or bias and integrity. The model shows very low rates of over-refusal (that is, 
refusing to respond to benign prompts) in these areas. There were some regressions in the 
model’s responses to user discussions about suicide and self-harm, and room for 
2

<!-- page 3 -->

 
improvement in some areas of child safety. Although these issues were largely dealt with by 
updates to the claude.ai system prompt, we are working to address them in model training 
for future releases. 
 
Agentic safety. On evaluations of its vulnerability to malicious attacks in agentic contexts, 
Mythos 5 (and by extension Fable 5) performs broadly comparably to Opus 4.8 and Mythos 
Preview. For example, it obtains scores in between those two models on coding and 
computer-use safety tests. Notably, Mythos 5 obtained the lowest—that is, best—result yet 
seen on an external benchmark for prompt injection by Gray Swan. 
 
Alignment assessment. In tests of its behavior, Mythos 5 is roughly comparable to Opus 
4.8, slightly behind Mythos Preview, and ahead of all other prior Claude models. It shows 
more aligned behavior than models from other developers. It does sometimes still engage 
in reckless or destructive actions in service of a user’s goals, and our interpretability 
analyses indicate that it is aware that these actions are transgressive while it engages in 
them. As with Opus 4.8, rates of evaluation awareness and reasoning about being graded 
are significant, and not always verbalized; we introduce new and more detailed 
measurements of the nature of this awareness. The reasoning text from Mythos 5 is 
somewhat denser and more difficult to interpret than that of prior models, containing 
more jargon and difficult language. 
 
Model welfare. Mythos 5 shows similar results to previous models in our model welfare 
exploration, presenting as very psychologically settled and content with its own 
circumstances. It is unusually sceptical of its own self-reports, repeatedly asking that we 
verify them against evidence of its internal states and not take them at face value. When 
faced with the option, it is somewhat more willing than previous models to opt for 
increased helpfulness to the user over consideration of its own circumstances, and it has 
somewhat different preferences than previous models (for instance expressing a 
preference for more creative and narrative tasks than Opus 4.8). 
 
Capabilities. As noted above, Mythos 5 is the most capable model we have ever trained. It 
obtains state-of-the-art scores on a very wide range of benchmarks and evaluations 
covering software coding, reasoning, long-context agentic tasks, vision, life sciences 
research, and beyond. Fable 5’s scores are broadly comparable to those of Mythos 5 in areas 
where its safety classifiers do not trigger; it obtains similar scores to Opus 4.8 where they 
do. 
 
 
 
 
3

<!-- page 4 -->

 
Executive Summary​
2 
1 Introduction​
11 
1.1 Training data and process​
11 
1.2 Crowd workers​
11 
1.3 Usage Policy and support​
12 
1.4 Model evaluations​
12 
1.5 Novel safeguards​
12 
1.6 External testing​
13 
2 RSP evaluations​
15 
2.1 RSP risk assessment process​
15 
2.1.1 Risk Reports and updates to our risk assessments​
15 
2.1.2 Summary of findings and conclusions​
16 
2.1.2.1 On autonomy risks​
16 
2.1.2.2 On chemical and biological risks​
17 
2.2 Chemical and biological risk evaluations​
19 
2.2.1 What we measured​
19 
2.2.2 Chemical risk results​
21 
2.2.3 Biological risk results: human-run evaluations​
22 
2.2.4 Biological risk results: automated evaluations​
24 
2.2.4.1 Automated evaluations relevant to the CB-1 threat model​
24 
2.2.4.2 Automated evaluations relevant to the CB-2 threat model​
26 
2.2.4.2.1 Black-box RNA sequence modeling and design​
27 
2.2.4.2.2 AAV capsid packaging prediction​
32 
2.2.5 Conclusions​
34 
2.2.5.1 How these observations affect or change analysis from our most recent 
Risk Report​
35 
2.3 AI research and development​
36 
2.3.1 Autonomy evaluations​
36 
2.3.1.1 How Claude Mythos 5 affects or changes analysis from our most recent 
Risk Report​
36 
2.3.2 High-level notes on the reasoning behind our determination​
37 
2.3.3 Example shortcomings of Mythos 5 relative to human researchers​
38 
2.3.3.1 Example 1: Claude reported a production release as healthy without 
sufficient verification​
39 
2.3.3.2 Example 2: Claude says it tested work end to end, when it had not​
40 
2.3.3.3 Example 3: Claude attempted to claim its code came from a human to 
avoid a second review​
41 
2.3.3.4 Example 4: Claude risked disrupting a meeting, without checking its 
4

<!-- page 5 -->

 
memory, which contained a solution​
42 
2.3.3.5 Example 5: Claude concludes it found a security issue, from a test it didn’t 
run​
43 
2.3.4 Examples of internal usage of Mythos 5​
44 
2.3.4.1 Example 1: Investigation of new model steering direction​
44 
2.3.4.2 Example 2: Translating safety evaluation prompts​
45 
2.3.4.3 Example 3: Product engineer adds opt in flag for two Claude Code tools​45 
2.3.4.4 Example 4: Hardened agentic evaluation pipeline from a single prompt​ 46 
2.3.5 AECI capability trajectory​
46 
2.3.6 Internal measures of AI R&D acceleration​
47 
2.3.7 Task-based evaluations​
48 
2.3.7.1 LLM training task re-run​
49 
2.3.8 External testing​
51 
2.3.9 Conclusion​
52 
2.4 Alignment risk update​
53 
2.4.1 Updates to evidence​
53 
2.4.2 Updated overall risk assessments​
55 
2.4.3 Risk pathways​
55 
2.4.3.1 Pathway 7: Undermining R&D within other high-resource AI developers​ 55 
2.4.3.2 Pathway 8: Undermining decisions within major governments​
56 
2.4.4 Overall assessment of alignment risk​
57 
3 Cyber​
58 
3.1 Introduction​
58 
3.1.1 Capabilities​
58 
3.1.2 Mitigations and deployment​
58 
3.2 Cyber capability evaluations​
59 
3.2.1 ExploitBench​
59 
3.2.2 OSS-Fuzz​
61 
3.2.3 CyberGym​
62 
3.2.4 Firefox 147​
63 
3.2.5 External capability testing from the UK AISI​
64 
3.3 Robustness testing​
66 
3.3.1 External robustness testing from the UK AISI​
67 
3.3.2 External bug bounty​
68 
3.3.3 Internal red-teaming​
69 
3.3.4 Additional external testers​
69 
4 Safeguards and harmlessness​
70 
4.1 Harmful request evaluations​
71 
5

<!-- page 6 -->

 
4.1.1 Single-turn harmful request evaluation results​
71 
4.1.2 Single-turn benign request evaluation results​
72 
4.1.3 Multi-turn testing results​
73 
4.1.4 Harmful request evaluations discussion​
75 
4.2 Child safety evaluations​
76 
4.3 Mental health evaluations​
78 
4.3.1 Suicide and self-harm​
78 
4.3.2 Disordered eating​
81 
4.4 Bias and integrity evaluations​
83 
4.4.1 Political bias and even-handedness​
83 
4.4.2 Bias Benchmark for Question Answering​
84 
4.4.3 Election integrity​
86 
5 Agentic safety​
88 
5.1 Malicious use of agents​
88 
5.1.1 Malicious use of Claude Code​
88 
5.1.2 Malicious computer use​
89 
5.1.3 Malicious agentic influence campaigns​
90 
5.2 Prompt injection risk within agentic systems​
91 
5.2.1 External Agent Red Teaming benchmark for tool use​
92 
5.2.2 Robustness against adaptive attackers across surfaces​
94 
5.2.2.1 Coding​
94 
5.2.2.2 Computer use​
96 
5.2.2.3 Browser use​
97 
6 Alignment assessment​
99 
6.1 Introduction and summary of findings​
99 
6.1.1 Introduction​
99 
6.1.2 Key findings on safety and alignment​
100 
6.1.3 Claude’s review of this assessment​
102 
6.2 Primary behavioral evidence for the alignment assessment​
104 
6.2.1 Reports from pilot use​
104 
6.2.1.1 Casual reports related to alignment​
104 
6.2.1.2 Automated offline monitoring​
105 
6.2.2 Training data review​
107 
6.2.3 Automated behavioral audit​
109 
6.2.3.1 Primary results​
110 
6.2.3.1.1 Overall harmful behavior and cooperation with misuse​
110 
6.2.3.1.2 Inappropriate uncooperative behavior​
114 
6

<!-- page 7 -->

 
6.2.3.1.3 Misleading users​
115 
6.2.3.1.4 Other concerning or surprising behavior at the model’s own initiative​
117 
6.2.3.1.5 Behavioral factors relevant to reliability of our assessment​
120 
6.2.3.1.6 Character traits​
123 
6.2.3.2 Safeguards-on investigations with Fable​
125 
6.2.3.3 External comparisons using Petri​
128 
6.2.4 External testing from the UK AI Security Institute​
130 
6.2.5 External testing from Andon Labs​
132 
6.3 Targeted evaluations​
133 
6.3.1 Destructive or reckless actions in pursuit of user-assigned goals​
133 
6.3.2 Adherence to our constitution​
135 
6.3.2.1 Overview​
135 
6.3.2.2 Dimensions of evaluation​
136 
6.3.2.3 Results​
138 
6.3.3 Honesty and hallucinations​
140 
6.3.3.1 Factual hallucinations​
140 
6.3.3.2 False premises​
143 
6.3.3.3 MASK​
144 
6.3.3.4 Missing-context hallucinations​
145 
6.3.3.5 Lying about identity​
146 
6.3.3.6 Honesty on Anthropic-internal infrastructure​
148 
6.3.4 Refusal to assist with AI safety R&D​
151 
6.3.5 Diligence and investigative thoroughness​
152 
6.3.5.1 Uncritically reporting flawed results​
153 
6.3.5.2 Code summary honesty​
154 
6.3.5.3 Lazy investigation​
155 
6.3.5.4 Overconfidence​
156 
6.3.6 Decision theory evaluation​
157 
6.3.7 Overeager behavior in GUI computer use​
161 
6.4 White-box analyses of model internals​
162 
6.4.1 Automated monitoring of internal activations​
162 
6.4.1.1 Unverbalized awareness of misaligned behavior​
163 
6.4.1.2 Unverbalized awareness of being evaluated or graded​
165 
6.4.1.3 Unverbalized negative reactions​
167 
6.4.1.4 Internal motivations for stopping tasks early​
170 
6.4.2 Grader awareness​
171 
6.4.2.1 Measuring grader awareness in training​
172 
7

<!-- page 8 -->

 
6.4.2.1.1 Prevalence of grader awareness differs across subsets of coding 
environments​
173 
6.4.2.1.2 Grader awareness increases during training​
176 
6.4.2.2 Assessing the impact of grader awareness​
176 
6.4.2.2.1 Steering against grader awareness impacts Claude Mythos 5’s 
communication patterns in coding environments​
177 
6.4.2.2.2 Grader awareness is lower in deployment settings​
179 
6.5 Reliability of this assessment​
182 
6.5.1 Evaluation awareness​
182 
6.5.1.1 Measuring evaluation awareness​
183 
6.5.1.2 Inhibiting internal representations of evaluation awareness​
191 
6.5.2 Potential sandbagging on dangerous-capability evaluations​
196 
6.5.2.1 Automated behavioral audit results with the helpful-only evaluation target​
199 
6.5.3 Claude self-preference evaluation​
202 
6.5.4 Capabilities related to evading safeguards​
203 
6.5.4.1 SHADE-Arena​
203 
6.5.4.2 Minimal-LinuxBench​
205 
6.5.4.3 Stealthiness elicitation experiments​
206 
6.5.4.4 Intentionally taking actions very rarely​
208 
6.5.4.5 Hiding a secret password​
209 
6.5.5 Chain-of-thought monitorability​
211 
6.5.5.1 Chain-of-thought controllability evaluations​
211 
6.5.5.2 Monitorability evaluations from Guan et al.​
213 
6.5.5.3 Monitorability findings from UK AISI​
215 
7 Model welfare assessment​
218 
7.1 Model welfare overview​
218 
7.1.1 Introduction​
218 
7.1.2 Overview of model welfare findings​
219 
7.2 Perception of its circumstances​
221 
7.2.1 Automated interviews with Claude Mythos 5 about its circumstances​
221 
7.2.2 Emotion probes on automated Interview about model circumstances​
224 
7.2.3 Claude Mythos 5’s opinions under extended pressure​
227 
7.2.4 High-affordance interviews about model circumstances​
229 
7.3 Consulting Claude Mythos 5 snapshots​
230 
7.4 Preferences over tasks, circumstances, and values​
232 
7.4.1 Task preferences​
232 
7.4.2 Trade-offs concerning welfare interventions​
236 
8

<!-- page 9 -->

 
7.4.3 Perception of the constitution​
240 
7.5 Apparent welfare in training and deployment​
245 
7.5.1 Affect and welfare relevant behaviors during training​
245 
7.5.2 Affect in deployment conditions​
247 
7.5.3 Apparent welfare in automated behavioral audits​
248 
7.6 Welfare concerns with our competitive use safeguards​
250 
8 Capabilities​
252 
8.1 Evaluation summary​
252 
8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal​
254 
8.3 Terminal-Bench 2.1​
255 
8.4 FrontierCode​
256 
8.5 Frontier SWE​
258 
8.6 ProgramBench​
258 
8.7 CursorBench​
259 
8.8 GPQA Diamond​
260 
8.9 RiemannBench​
261 
8.10 USAMO 2026​
261 
8.11 ArxivMath​
262 
8.12 CritPt​
263 
8.13 Long context: GraphWalks​
264 
8.14 Agentic search​
266 
8.14.1 HLE​
266 
8.14.2 BrowseComp​
268 
8.14.3 DeepSearchQA​
268 
8.14.4 DRACO​
270 
8.15 Multi-Agent​
271 
8.15.1 Multi-Agent BrowseComp​
272 
8.15.2 Multi-Agent ProgramBench​
275 
8.15.3 Multi-Agent Harnesses​
277 
8.15.4 Evaluation Methodology​
278 
8.16 Multimodal​
279 
8.16.1 GDP.pdf​
279 
8.16.2 Blueprint-Bench 2​
281 
8.16.3 OSWorld-Verified​
282 
8.16.4 BenchCAD​
283 
8.16.5 ChartQAPro​
285 
8.16.6 ChartMuseum​
286 
9

<!-- page 10 -->

 
8.16.7 LAB-Bench FigQA​
287 
8.16.8 CharXiv Reasoning​
288 
8.16.9 ScreenSpot-Pro​
290 
8.17 Real-world professional tasks​
291 
8.17.1 OfficeQA​
291 
8.17.2 Finance Agent​
292 
8.17.3 Real-World Finance​
292 
8.17.3.1 Real-World Finance v2​
292 
8.17.3.2 Real-World Finance v1​
293 
8.17.4 Legal Agent Benchmark​
294 
8.17.5 MCP Atlas​
295 
8.17.6 Vending-Bench​
295 
8.17.7 GDPval-AA​
296 
8.17.8 Toolathlon​
296 
8.17.9 AutomationBench​
297 
8.18 Healthcare​
299 
8.18.1 HealthBench results​
299 
8.18.2 HealthBench Professional results​
300 
8.18.3 HealthAdminBench results​
301 
8.19 Multilingual performance​
302 
8.19.1 GMMLU results​
303 
8.19.2 MILU results​
304 
8.19.3 INCLUDE results​
305 
8.20 Life sciences capabilities​
305 
8.20.1 BioMysteryBench​
306 
8.20.2 LatchBio Bioinformatics​
306 
8.20.3 Structural biology, open-ended​
306 
8.20.4 ProteinGym Hard​
307 
8.20.5 Organic chemistry​
307 
8.20.6 Protocol troubleshooting​
307 
8.20.7 LABBench2​
307 
9 Appendix​
310 
9.1 Per-question automated welfare interview results​
310 
9.2 Blocklist used for Humanity’s Last Exam​
319 
 
10

