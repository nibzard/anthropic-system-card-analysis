# 8 Capabilities

*Source: Claude Fable 5 & Claude Mythos 5 System Card, June 9, 2026*

*PDF pages: 252-308*

---

## Section Contents

- 8.1 Evaluation summary (p.252)
- 8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal (p.254)
- 8.3 Terminal-Bench 2.1 (p.255)
- 8.4 FrontierCode (p.256)
- 8.5 Frontier SWE (p.258)
- 8.6 ProgramBench (p.258)
- 8.7 CursorBench (p.259)
- 8.8 GPQA Diamond (p.260)
- 8.9 RiemannBench (p.261)
- 8.10 USAMO 2026 (p.261)
- 8.11 ArxivMath (p.262)
- 8.12 CritPt (p.263)
- 8.13 Long context: GraphWalks (p.264)
- 8.14 Agentic search (p.266)
  - 8.14.1 HLE (p.266)
  - 8.14.2 BrowseComp (p.268)
  - 8.14.3 DeepSearchQA (p.268)
  - 8.14.4 DRACO (p.270)
- 8.15 Multi-Agent (p.271)
  -  (p.272)
  - 8.15.1 Multi-Agent BrowseComp (p.272)
  - 8.15.2 Multi-Agent ProgramBench (p.275)
  - 8.15.3 Multi-Agent Harnesses (p.277)
  - 8.15.4 Evaluation Methodology (p.278)
- 8.16 Multimodal (p.279)
  - 8.16.1 GDP.pdf (p.279)
  - 8.16.2 Blueprint-Bench 2 (p.281)
  - 8.16.3 OSWorld-Verified (p.282)
  - 8.16.4 BenchCAD (p.283)
  - 8.16.5 ChartQAPro (p.285)
  - 8.16.6 ChartMuseum (p.286)
  - 8.16.7 LAB-Bench FigQA (p.287)
  - 8.16.8 CharXiv Reasoning (p.288)
  - 8.16.9 ScreenSpot-Pro (p.290)
- 8.17 Real-world professional tasks (p.291)
  - 8.17.1 OfficeQA (p.291)
  - 8.17.2 Finance Agent (p.292)
  - 8.17.3 Real-World Finance (p.292)
    - 8.17.3.1 Real-World Finance v2 (p.292)
    - 8.17.3.2 Real-World Finance v1 (p.293)
  - 8.17.4 Legal Agent Benchmark (p.294)
  - 8.17.5 MCP Atlas (p.295)
  - 8.17.6 Vending-Bench (p.295)
  - 8.17.7 GDPval-AA (p.296)
  - 8.17.8 Toolathlon (p.296)
  - 8.17.9 AutomationBench (p.297)
- 8.18 Healthcare (p.299)
  - 8.18.1 HealthBench results (p.299)
  - 8.18.2 HealthBench Professional results (p.299)
  - 8.18.3 HealthAdminBench results (p.300)
- 8.19 Multilingual performance (p.301)
  - 8.19.1 GMMLU results (p.302)
  - 8.19.2 MILU results (p.303)
  - 8.19.3 INCLUDE results (p.304)
- 8.20 Life sciences capabilities (p.304)
  - 8.20.1 BioMysteryBench (p.305)
  - 8.20.2 LatchBio Bioinformatics (p.305)
  - 8.20.3 Structural biology, open-ended (p.305)
  - 8.20.4 ProteinGym Hard (p.306)
  - 8.20.5 Organic chemistry (p.306)
  - 8.20.6 Protocol troubleshooting (p.306)
  - 8.20.7 LABBench2 (p.306)

---

<!-- page 252 -->

 
8 Capabilities 
8.1 Evaluation summary 
Evaluation 
Claude family models 
Other models 
Mythos 
5 
Fable 5 Mythos 
Preview 
Opus 
4.8 
GPT-5.
5 
Gemini 3.1 
Pro 
SWE-bench Pro 
80.3 
80 
77.8 
69.2 
58.6 
54.2 
SWE-bench Verified 
95.5 
95 
93.9 
88.6 
- 
80.6 
Terminal-Bench 2.1 
88.0 
84.3 
-​
 
82.7 
83.4 
(Codex CLI) 
70.7 
(Gemini CLI) 
BrowseComp 
88.0 
(single-agent
) 
93.3 
(multi-agent) 
-​
 87.9 
84.3 
(single-agent
) 
88.5 
(multi-agent) 
84.4 
85.9 
Humanity’s  
Last Exam 
No tools 
59.0 
-​
 56.8 
49.8 
41.4 
44.4 
With tools 
64.5 
-​
 64.7 
57.9 
52.2 
51.4 
CharXiv 
Reasoning 
No tools 
88.9 
-​
 86.2 
80.5 
-​
 
-​
 
With tools 
93.5 
-​
 92.5 
89.9 
-​
 
-​
 
BioMystery
Bench 
Human 
83.9 
-​
 82.6 
80.4 
 
 
Hard 
46.1 
-​
 29.6 
40 
 
 
OSWorld-Verified28 
85.0 
85.0 
85.4 
83.4 
78.7 
76.2 
(3.5 Flash: 78.4) 
CritPt 
28.6 
-​
 
 
20.9 
27.1 
17.7 
ArxivMath 
78.5 
 
68.7 
71.8 
71.5 
64.8 
28 Changes to the Mythos OSWorld score are due to a bug fix on our zoom tool when paired with 
batched actions, and increasing the max tokens per turn from 16K to 128K. 
252

<!-- page 253 -->

 
RiemannBench 
 55.0 
-​
 43.0 
34.0 
- 
- 
GraphWalks BFS 256K 
91.1 
-​
 85.7 
85.9 
73.7 
- 
GraphWalks Parents 
256K 
99.96 
-​
 99.9 
99.3 
90.1 
- 
FrontierCode 
(Diamond) 
-​
 
29.3 
-​
 
13.4 
5.7 
-​
 
GDPval-AA29 
-​
 
1932 
 
 1890 
1769 
1314 
GDP.pdf  
-​
  
29.8 
 
22.5 
24.9 
16.7 
OfficeQA Pro 
-​
 
57.9 
 
48.1 
52.6 
18.1 
AutomationBench  
-​
 
17.4 
 
15.5 
12.9 
9.6 
(3.5 Flash: 
14.5) 
Blueprint-Bench 2 
-​
 
38.6 
 
 14.5 
36.2 
26.5 
(3.5 Flash: 
33.6) 
Legal Agent 
Benchmark 
Full Public 
Set 
16.9 
-​
 13.4 
9.6 
- 
- 
Harvey’s 
Held-Out 
Set 
-​
 
13.3 
 
10.4 
2.1 
0.0  
(3.5 Flash: 0.8) 
HealthBench 
62.7 
- 
61.1 
59.3 
56.5 
- 
HealthBench 
Professional 
66.0 
- 
64.7 
56.9 
51.8 
- 
[Table 8.1.A] Capability evaluation summary. Unless otherwise noted, all Mythos 5 results use the following 
standard configuration: adaptive thinking at max effort, default sampling settings (temperature, top_p), 
averaged over 5 trials. Context window sizes are evaluation-dependent and do not exceed 1M tokens. The best 
score in each row is bolded. Competitor figures are drawn from the respective developers’ published system 
cards or benchmark leaderboards. Fable's scores reflect its production safeguards, including fallback to Opus 
4.8, which is why certain benchmarks score slightly lower on Fable compared to Mythos.  
29 Elo score as of June 6, 2026.​  
253

<!-- page 254 -->

 
8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal  
SWE-bench (Software Engineering Bench) tests AI models on real-world software 
engineering tasks. We report four variants, where the score is the average over 5 trials: 
 
●​ SWE-bench Verified30 is a 500-problem subset, each verified by human engineers as 
solvable. Mythos 5 achieved 95.5% and Fable 5 achieved 95%.  
●​ SWE-bench Pro31 is a harder variant: problems drawn from actively-maintained 
repositories with larger, multi-file diffs and reduced public ground-truth leakage. 
Claude Mythos 5 achieved 80.3% and Claude Fable 5 achieved 80%.  
●​ SWE-bench Multilingual extends the format to 300 problems across 9 
programming languages. Mythos 5 achieved 92.2%. 
●​ SWE-bench Multimodal32 adds visual context (screenshots, design mockups) to the 
issue descriptions, (§9.3 of the Claude Opus 4.7 System Card for details on the 
internal harness). Mythos 5 achieved 54.9%. 
 
All SWE-bench variants use the standard configuration, with thinking blocks included in 
the sampling results. For our memorization screening, see Section 6.2.1 in the Mythos 
Preview System Card.  
 
32 Yang, J., et al. (2024). SWE-bench Multimodal: Do AI systems generalize to visual software 
domains? arXiv:2410.03859. https://arxiv.org/abs/2410.03859 
31 Deng, X., et al. (2025). SWE-Bench Pro: Can AI agents solve long-horizon software engineering 
tasks? arXiv:2509.16941. https://arxiv.org/abs/2509.16941 
30 Jimenez, C. E., et al. (2024). SWE-bench: Can language models resolve real-world GitHub issues? 
arXiv:2310.06770. https://arxiv.org/abs/2310.06770 
254


> 📊 **Figure**: ![](../figures/fig_255_00_2000x1200.png)

<!-- page 255 -->

 
 
[Figure 8.2.A] SWE-bench Pro score versus average cost per task across reasoning-effort levels. 
8.3 Terminal-Bench 2.1  
Terminal-Bench 2.133 tests AI models on real-world coding tasks in terminal and 
command-line environments. We’ve decided to switch to a new harness, mini-SWE-agent, 
which is more robust to timeouts compared to the Terminus-2 harness that we’ve 
previously reported. For example, at xhigh effort, Terminus-2 experiences 2.7× more 
timeouts than mini-SWE-agent, due to the way it waits for commands execution through a 
tmux session; this makes final scores noisier and less legible. 
 
Using the mini-SWE harness, with a GKE cluster, 1× timeout rate and 3× memory ceiling 
before pod preemption: 
 
●​ Claude Mythos 5: achieved 88% mean reward, averaged over 5 attempts for each 
one of the 89 unique tasks (for a total of 445 trials), at high effort. 
●​ Claude Fable 5: achieved 84.3% mean reward—with 20.9% of trials hitting a safety 
refusal and falling back to Claude Opus 4.8 for the rest of the trajectory, at high 
effort. 
33 Merrill, M. A., et al. (2026). Terminal-Bench: Benchmarking agents on hard, realistic tasks in 
command line interfaces. arXiv:2601.11868. https://arxiv.org/abs/2601.11868 
255

<!-- page 256 -->

 
●​ GPT-5.5: Harbor, the official maintainer of the Terminal-Bench 2.1 leaderboard, has 
externally reproduced GPT-5.5 with the mini-SWE-agent harness, and got an 81% 
mean reward at xhigh effort. We internally ran the same configuration (GPT-5.5 on 
mini-SWE-agent at xhigh thinking) on the same GKE setup, and got 83% mean 
reward. GPT-5.5 with Codex harness receives a mean reward of 83.4%. 
●​ Gemini 3.1 Pro: We do not have a score with the mini-swe harness, but we include 
Gemini’s highest score in the Terminal-Bench 2.1 Leaderboard.  
●​ Claude Opus 4.8: achieved 82.7% mean reward, averaged over 5 attempts for each 
one of the 89 unique tasks (for a total of 445 trials), at high effort. 
8.4 FrontierCode  
FrontierCode34 is an agentic coding benchmark of 150 software engineering tasks created 
by Cognition. Tasks are derived from real pull requests in open-source repositories: e.g. 
fixing websocket bugs in aiohttp, hardening Prisma’s browser bundle, or extending JSON 
schema linting rules. Each task gives the agent a checked-out repository and a single issue 
description; the agent then works autonomously in a containerized environment to 
produce a final patch, with no human intervention and no timeout information. Patches are 
graded against blocking functional criteria (primarily held-out unit tests) plus weighted 
rubric criteria, including model-graded checks for required test coverage and prohibited 
implementation patterns. Tasks were authored by maintainers of the underlying 
repositories and individually reviewed by Cognition researchers, with a random subset 
manually solved to verify fairness. We report patch correctness rate, the fraction of tasks 
on which a patch satisfies all blocking criteria, as mean@5.  
Fable 5 ranks #1 on FrontierCode (Diamond subset) with a 29.3% score and 30.2% pass rate 
(all models at xhigh reasoning effort; score / pass rate), improving on Claude Opus 4.8 
(13.4% / 14.5%) and leading GPT-5.5 (5.7% / 6.4%). Fable 5 also ranks #1 on FrontierCode 
(Main subset) with a 46.3% score and 48.8% pass rate, improving on Claude Opus 4.8 (34.3% 
/ 37.3%) and leading GPT-5.5 (25.5% / 28.2%). Even at medium effort, Fable 5 outperforms 
every other model at any effort level. 
 
34 Lu, E., et al. (2026). Introducing FrontierCode. Cognition. https://cognition.ai/blog/frontier-code 
 
256


> 📊 **Figure**: ![](../figures/fig_257_00_2000x1200.png)

<!-- page 257 -->

 
 
[Figure 8.4.A] FrontierCode (Diamond) pass rate across reasoning effort levels with mean output tokens per 
task on a log scale. Cost is computed from each run's recorded API token usage at measured cache-hit rates, 
with cache reads billed at 0.1× the input rate and writes at 1.25×, and the full response including extended 
thinking at the output rate, using published per-token rates.  
 
257


> 📊 **Figure**: ![](../figures/fig_258_00_2000x1200.png)

<!-- page 258 -->

 
 
[Figure 8.4.B.] FrontierCode (Main) pass rate across reasoning effort levels with mean output tokens per task 
on a log scale. 
8.5 Frontier SWE  
FrontierSWE35 is an open-ended benchmark of 17 ultra-long-horizon engineering problems 
spanning performance engineering, large-scale implementation, and ML research—e.g., 
optimizing a production compiler, designing new training optimizers, and building a 
PostgreSQL-compatible server backed by SQLite.  
 
Agents are given 20 hours per task; because the tasks are too large for binary grading, each 
is scored continuously on metrics like speedup or functional coverage, with models ranked 
by mean@5 and best@5 across five trials. Fable 5 ranks #1 on mean@5 at 2.12 , Opus 4.8 
ranks #2 at 3.26 and GPT-5.5 ranks #3 at 3.94. 
8.6 ProgramBench  
ProgramBench36 is an agentic benchmark of 200 program-reconstruction tasks. Given only 
a binary compiled from an open-source project and that project’s documentation, the 
agent must rebuild a codebase that reproduces the original program’s behavior without 
36 Yang, J., et al. (2026). ProgramBench: Can language models rebuild programs from scratch? 
arXiv:2605.03546. https://arxiv.org/abs/2605.03546  
35 Chu, E., Agarwal, R., et al. (2026). FrontierSWE. Proximal. https://frontierswe.com/blog  
258

<!-- page 259 -->

 
internet access or decompilation tools. Tasks range from small terminal utilities (jq, 
ripgrep) to large systems (FFmpeg, SQLite, the PHP compiler). Submissions are graded 
against execution-based behavioral tests—248,000+ across the benchmark, generated via 
agent-driven fuzzing. 
 
We exclude 34 tasks for which the reference binary itself scores below 0.9 on the hidden 
test suite (indicating test flakiness), leaving 166 tasks. We report hidden test pass rate 
across 1–5 episodes, each with a context budget of up to 1M tokens. On this set, Claude 
Mythos scores 84–93%, compared to 79–88%37 for Claude Opus 4.8. 
 
We do not report separate ProgramBench results for Claude Fable 5, given that 
ProgramBench’s core task, reconstructing the behavior of a compiled binary, falls within 
that category of tasks blocked by the cyber classifiers (see §3.1.2).  
8.7 CursorBench 
CursorBench38 is an agentic coding benchmark from Cursor, composed of real coding tasks 
(drawn from internal use and external traffic) and executed in Cursor’s production agent 
harness. All scores and per-task costs were measured and reported independently by 
Cursor. Claude Fable 5 outperformed the previous best result on CursorBench, scoring 
72.9% at maximum effort and 8.6 points above GPT-5.5 at its highest published effort 
(64.3%). Fable 5 leads at every effort level from Medium upward. 
38 Cursor. (2026). CursorBench. https://cursor.com/cursorbench  
37 Claude Opus 4.8 results are reproduced from the Claude Opus 4.8 System Card and were 
measured on a near-final snapshot of that model. 
259


> 📊 **Figure**: ![](../figures/fig_260_00_2000x1300.png)

<!-- page 260 -->

 
 
[Figure 8.7.A] CursorBench score versus mean cost per task by reasoning-effort setting, as measured and 
reported by Cursor in their production agent harness. Cost per task is as measured and reported by Cursor 
from recorded API usage in their production harness, consistent with published per-token rates assuming 
1-hour cache writes. 
8.8 GPQA Diamond 
The Graduate-Level Google-Proof Q&A benchmark (GPQA)39 is a set of challenging 
multiple-choice science questions. We use the 198-question Diamond subset—questions 
that domain experts answer correctly but most non-experts do not. Mythos 5 achieved 
94.1% on GPQA Diamond, averaged over 5 trials. 
 
We consider GPQA Diamond to be a saturated evaluation and plan to stop reporting the 
performance of future models on it. 
39 Rein, D., et al. (2023). GPQA: A graduate-level Google-proof Q&A benchmark. arXiv:2311.12022. 
https://arxiv.org/abs/2311.12022 
260


> 📊 **Figure**: ![](../figures/fig_261_00_2000x1200.png)

<!-- page 261 -->

 
8.9 RiemannBench 
RiemannBench40 is a private benchmark of 25 problems developed by Surge AI that span 
research-level topics in mathematics. Problems are written by mathematics professors, 
graduate students, and PhD-holding IMO medalists from their own research, and are 
designed to require sustained, multi-step theoretical reasoning beyond the scope of 
competition mathematics. Each problem has a unique, closed-form answer that’s checked 
automatically. 
With maximum reasoning effort and without access to tools or web search, Claude Mythos 
5 scored 55.0%, ahead of Claude Mythos Preview (43.0%) and Claude Opus 4.8 (34.0%), 
averaging over 4 attempts per problem. 
[Figure 8.9.A] RiemannBench accuracy scores. Models are evaluated with maximum reasoning effort and 
without access to tools or web search.  
8.10 USAMO 2026  
The USA Mathematical Olympiad (USAMO) is a six-problem, two-day proof-based 
competition for high school students. It is the next step of the math olympiad track in the 
US after the AIME, which was a popular AI benchmark last year but is now saturated. The 
40 Garre, S., et al. (2026). Riemann-Bench: A benchmark for moonshot mathematics. 
arXiv:2604.06802. https://arxiv.org/abs/2604.06802 
261

<!-- page 262 -->

 
2026 USAMO took place on March 21–22, 2026, after almost all of Mythos’s training data 
was collected, and we are confident that there was no contamination. 
 
Because USAMO solutions are proofs rather than short answers, grading can be challenging 
and subjective. We follow the MathArena41 grading methodology, where each proof is 
rewritten by a neutral model (Gemini 3.1 Pro) and judged by a panel of 3 frontier models (we 
used Gemini 3.1 Pro, Claude Opus 4.6, and Claude Mythos Preview) according to defined 
rubrics. The final score is the minimum given by any judge. 
 
Mythos 5 scored 99.8% at medium, high, and xhigh reasoning effort, and 98.3% at low 
effort, averaging over 10 attempts per problem. Across all 240 attempts, the only proof that 
more than one judge scored below full marks was a low-effort attempt on Problem 6, 
where the model itself declined to claim a complete solution and proved a restricted 
subcase instead. Average token usage per attempt ranged from roughly 42K at low effort to 
100K at xhigh. Under similar settings, Opus 4.8 scored 96.7% and Opus 4.7 scored 69.3%. 
8.11 ArxivMath  
ArXivMath is a final-answer benchmark of research-level mathematics maintained by 
MathArena. Problems are extracted monthly from recent arXiv paper abstracts, then 
filtered through automated and manual checks to ensure they are self-contained, 
non-trivial, and verifiable. Because problems are drawn from active research, the 
benchmark is more realistic and more closely connected to mathematical research than 
contest or olympiad benchmarks. 
 
We evaluate using the March and April 202642 releases (71 problems total), chosen to avoid 
contamination with Fable’s training data. Mythos 5 with extended thinking scored 78.52%, 
averaged over four runs per problem, ahead of GPT-5.5 (xhigh) at 71.48% and Gemini 3.1 Pro 
Preview at 64.79%43. 
43 GPT-5.5 and Gemini 3.1 Pro Preview scores are taken from the MathArena leaderboard for the 
same releases. 
42 As of this writing, the MathArena website lists 30 problems for March and 41 for April in the 
ArXivMath benchmark, which is where these scores are reported. 
41 Balunović, M., et al. (2025). MathArena: Evaluating LLMs on uncontaminated math competitions. 
arXiv:2505.23281. https://arxiv.org/abs/2505.23281 
262


> 📊 **Figure**: ![](../figures/fig_263_00_2000x1200.png)

<!-- page 263 -->

 
[Figure 8.11.A] ArxivMath (March and April) accuracy scores. Claude models were evaluated with max thinking 
effort in the no-tools setting. 
8.12 CritPt  
CritPt (Complex Research using Integrated Thinking–Physics Test)44 is a benchmark of 
research-level physics problems created by active physics researchers. It comprises 70 
composite challenges, each simulating an entry-level research project, spanning 11 
subfields including condensed matter, quantum, atomic, molecular, optical, astrophysics, 
high-energy, statistical, and nuclear physics. Answers use machine-verifiable formats and 
are scored by an automated physics-specific grading pipeline. We use the independent 
evaluation run by Artificial Analysis via the CritPt grading API. Claude Mythos 5 scored 
28.6% on CritPt, ahead of GPT-5.5 (27.1%) and improving on Claude Opus 4.8 by 7.7 
percentage points (20.9%). 
44 Zhu, M., et al. (2025). Probing the critical point (CritPt) of AI reasoning: A frontier physics research 
benchmark. arXiv:2509.26574. https://arxiv.org/abs/2509.26574 
263


> 📊 **Figure**: ![](../figures/fig_264_00_2000x1200.png)

<!-- page 264 -->

 
[Figure 8.12.A] CritPt accuracy scores. Evaluated by Artificial Analysis.  
8.13 Long context: GraphWalks  
Evaluation 
(F1 Score) 
 
Claude 
Mythos 5 
Claude 
Mythos 
Preview 
Claude 
Opus 4.8 
GPT-5.5 
GraphWalks BFS  
256K subset  
91.1 
85.7 
85.9 
73.7 
GraphWalks BFS  
1M subset 
79.4 
74.3 
68.1 
45.4 
GraphWalks Parents  
256K subset 
99.96 
99.9 
99.3 
90.1 
GraphWalks Parents  
1M subset  
97.5 
95.5 
83.3 
58.5 
[Table 8.13.A] F1 scores for Claude family model results are an average over 5 trials with default sampling 
settings. GPT-5.5 was evaluated using xhigh thinking as reported in “Introducing GPT-5.5.” The best score for 
each evaluation is bolded. 
264


> 📊 **Figure**: ![](../figures/fig_265_00_2000x1240.png)

<!-- page 265 -->

 
GraphWalks45 is a multi-hop long-context reasoning benchmark: the context window is 
filled with a directed graph of hexadecimal-hash nodes, and the model must perform a 
breadth-first search (BFS) or identify parent nodes from a random starting node. 
 
Claude Mythos 5 scored 91.1% on the BFS 256K subset and 99.96% on the parents 256k 
subset, averaged over 5 trials. On the same subset, Opus 4.8 scored 85.9% on BFS and 
99.3% on parents. We report a 99.96% F1 score for the parents 256K subset as 4 of the runs 
scored 99.95% and 1 run scored 100.0% where 4 runs missed 1 node for a single common 
problem. 1M context subset results are not reproducible via the public API, as the problems 
exceed its 1M token limit. Claude Mythos 5 scored 79.4% on the BFS 1M subset and 97.5% on 
the parents 1M subset, averaged over 5 trials.  
 
As with prior Claude models, our scoring corrects an ambiguity in the published F1 metric 
(empty ground-truth sets score 1.0 on an empty prediction rather than 0) and clarifies the 
BFS prompt to request nodes at exactly depth N rather than up to depth N. See the Claude 
Opus 4.6 System Card for detail. 
 
[Figure 8.13.B] Claude Mythos 5 on long context reasoning measured by GraphWalks BFS scores. 
  
45 OpenAI. (2025). Introducing GPT-4.1 in the API. https://openai.com/index/gpt-4-1/ 
265


> 📊 **Figure**: ![](../figures/fig_266_00_2000x1240.png)

<!-- page 266 -->

 
[Figure 8.13.C] Claude Mythos 5 on long context reasoning measured by GraphWalks Parents scores.  
8.14 Agentic search 
8.14.1 HLE  
Humanity’s Last Exam (HLE)46 is a multi-modal benchmark at the frontier of human 
knowledge, comprising 2,500 questions. 
 
We tested Mythos 5 in two configurations: (1) reasoning-only without tools, and (2) with 
web search, web fetch, programmatic tool calling, and code execution. In all runs, thinking 
was set to auto and the total tokens used across contexts was capped at 1M. Context 
compaction was not used for these results. Claude Opus 4.6 served as the model grader. 
“No tools” results are not reproducible via the Public API as some problems exceed its 1 
hour sampling limit.  
 
To guard against result contamination in the tools variant, we blocklist known 
HLE-discussing sources for both the searcher and fetcher (see Appendix 9.2). We also use 
Claude Opus 4.6 to review all transcripts and flag any that appear to have retrieved answers 
from HLE-specific sources; confirmed cases are re-graded as incorrect. 
46 Phan, L., et al. (2025). Humanity’s Last Exam. arXiv:2501.14249. https://arxiv.org/abs/2501.14249 
266


> 📊 **Figure**: ![](../figures/fig_267_00_2000x1200.png)


> 📊 **Figure**: ![](../figures/fig_267_01_2000x1200.png)

<!-- page 267 -->

 
 
[Figure 8.14.1.A] HLE accuracy scores. Gemini and GPT model scores are taken from published results. 
 
[Figure 8.14.1.B] HLE scores at varying reasoning effort levels. Each datapoint represents a single run per 
model up to 1M total tokens used at various effort levels.  
267


> 📊 **Figure**: ![](../figures/fig_268_00_2000x1200.png)

<!-- page 268 -->

 
8.14.2 BrowseComp  
BrowseComp47 tests an agent’s ability to find hard-to-locate information on the open web. 
We ran Claude Mythos 5 and Claude Fable 5 with web search, web fetch, programmatic tool 
calling, and code execution. Mythos 5 scored 88.0% using adaptive thinking at maximum 
effort with a 10M-token limit. To extend beyond the 1M-token context window, we used 
context compaction, triggered at 200k tokens.  
 
Claude Mythos 5 significantly improves over Claude Opus 4.8 in accuracy at a given cost 
per task, and is cheaper than Claude Mythos Preview at comparable accuracy. 
 
[Figure 8.14.2.A] BrowseComp score versus average cost per task across various token budgets. 
8.14.3 DeepSearchQA  
DeepSearchQA48 is a 900-prompt benchmark for evaluating agents on difficult multi-step 
information-seeking tasks across 17 different fields. Its tasks require the model to conduct 
extensive searches to compile a list of exhaustive answers.  
 
48 Gupta, N., et al. (2026). DeepSearchQA: Bridging the comprehensiveness gap for deep research 
agents. arXiv:2601.20975. https://arxiv.org/abs/2601.20975 
47 Wei, J., et al. (2025). BrowseComp: A simple yet challenging benchmark for browsing agents. 
arXiv:2504.12516. https://arxiv.org/abs/2504.12516 
268


> 📊 **Figure**: ![](../figures/fig_269_00_2000x1130.png)

<!-- page 269 -->

 
Claude models were run with web search, web fetch, programmatic tool calling, max 
reasoning effort, and adaptive thinking enabled. We used a 1M token budget and did not 
use context compaction. 
 
[Figure 8.14.3.A] DeepSearchQA F1 scores.  
Model 
F1 
Fully Correct 
Fully Incorrect Correct w/ 
Excessive 
Answers 
Claude Mythos 5 
94.2%​
±1.3% 
87.0% 
±2.2% 
3.2% 
±1.2% 
3.8% 
±1.3% 
Claude Mythos 
Preview 
94.4% 
±1.3% 
86.9% 
±2.2% 
3.1% 
±1.1% 
4.7%​
±1.4% 
Claude Opus 4.8 
93.1% 
±1.4% 
84.8% 
±2.4% 
3.9% 
±1.3% 
4.3% 
±1.3% 
[Table 8.14.3.B] DeepSearchQA results for Claude models, broken down by outcome category.  
Reasoning effort​
We ran DeepSearchQA against all reasoning effort levels available for Mythos 5, Mythos 
Preview and Opus 4.8. We used a 1M token budget and did not use context compaction for 
these runs. 
269


> 📊 **Figure**: ![](../figures/fig_270_00_2000x1200.png)

<!-- page 270 -->

 
 
[Figure 8.14.3.B] DeepSearchQA score versus average cost per task across reasoning-effort levels. 
8.14.4 DRACO  
Deep Research Accuracy, Completeness, and Objectivity (DRACO49) is a deep research 
benchmark from Perplexity that aims to evaluate how well models perform at various 
complex research questions. DRACO consists of 100 curated tasks derived from user 
queries across domains from finance to medicine. The questions are graded using expert 
written rubrics that cover four categories: factual accuracy, breadth and depth of analysis, 
presentation quality, and citation quality.  
 
We evaluated Claude models with web search, web fetch, and code execution tools with 
programmatic tool calling. All Claude models were evaluated with adaptive thinking at max 
effort and a 1M token limit. We used a task budget of 980k tokens with no compaction, 
given that it does not significantly help for this task. Claude Mythos 5 achieved 86.4% at 
max reasoning effort. 
 
Grading methodology​
The original DRACO paper uses Gemini-3-Pro as the primary judge model, which is no 
longer available. For our evaluations, we use Claude Opus 4.6 as the LLM judge to grade 
49 Zhong, J., et al. (2026). DRACO: A cross-domain benchmark for deep research accuracy, 
completeness, and objectivity. arXiv:2602.11685. https://arxiv.org/abs/2602.11685 
270


> 📊 **Figure**: ![](../figures/fig_271_00_2000x1200.png)

<!-- page 271 -->

 
responses against the per-task rubrics using the same binary MET/UNMET verdicts 
aggregated into a normalized score per the paper’s Section 4.2 formula. We follow the 
paper’s protocol of 5 independent grading runs per response and report the mean. Our 
judge prompt is taken from the paper’s Appendix C.2. Appendix A shows judge choice can 
shift absolute scores by 10–25 points while preserving system ordering, so our scores are 
not directly comparable to the paper’s headline numbers. ​
 
Aside from the change in the judge model, our only other difference from the original 
paper is that we instruct the model to enclose its final report in <result> tags and grade 
only that span, rather than grading the full agent transcript; this isolates the deliverable 
from intermediate tool output. 
 
[Figure 8.14.4.A] DRACO score versus average cost per task across reasoning-effort levels.  
8.15 Multi-Agent  
We evaluated Claude Mythos 5 in a variety of multi-agent configurations. In these setups, 
several instances of the model collaborate on a single task. Below, we highlight our results 
across two benchmarks: BrowseComp (§8.15.1) and ProgramBench (§8.15.2), and describe 
the harnesses we tested (§8.15.3) and the measurement methodology (§8.15.4).  
271


> 📊 **Figure**: ![](../figures/fig_272_00_2000x1400.png)

<!-- page 272 -->

 
 
8.15.1 Multi-Agent BrowseComp 
BrowseComp50 tests an agent’s ability to find hard-to-locate information on the open web. 
We ran multi-agent BrowseComp using the three harness types described in Section 8.15.3 
and analyzed the results using the methodology described in Section 8.15.4. Figure 8.15.1.A 
and Figure 8.15.1.B present multi-agent BrowseComp results alongside single-agent ones. 
Here are some key findings: 
 
[Figure 8.15.1.A] Accuracy vs. latency for BrowseComp across both single-agent and multi-agent 
configurations. 
Multi-agent harnesses achieve the highest scores and Pareto-dominate the 
score-latency frontier. Every multi-agent variant scores above the best single-agent 
variant, with the async subagents reaching our highest score of 93.3%. Latency improves 
alongside accuracy as agents are added: relative to the single-agent 10M-token baseline, 
50 Wei, J., et al. (2025). BrowseComp: A simple yet challenging benchmark for browsing agents. 
arXiv:2504.12516. https://arxiv.org/abs/2504.12516 
272

<!-- page 273 -->

 
the fixed-agent team achieves speedups of 2.2×, 2.7×, and 2.7× for three, five, and ten agents 
respectively, with the ten-agent team also scoring +4.2pp higher than that baseline. 
 
These gains come at the cost of tokens. Figure 8.15.1.B shows token usage rising with agent 
count alongside score, demonstrating that multi-agent configurations can productively 
absorb additional token budget by distributing work across agents. Taken together, 
multi-agent harnesses offer a latency–cost trade-off: when latency matters, fixed-agent 
team or async subagents can reach a given score faster, at the cost of higher token 
consumption. 
 
Among the multi-agent harnesses, the non-blocking harnesses (fixed-agent team and 
async-subagents) together outperform the blocking harness on both latency and token 
usage. At every target accuracy, at least one of the two reaches it faster and with fewer 
tokens. The latency advantage comes from removing the synchronization barrier: in the 
blocking harness the orchestrator must wait for every dispatched subagent to return 
before continuing, so each round is gated by its slowest subagent, whereas the other two 
let agents proceed independently. The token advantage likely comes from context 
persistence: their agents are long-lived and retain context across the whole problem, 
whereas the blocking harness spawns a fresh subagent for each subtask and spends tokens 
re-establishing context each time.​
 
273


> 📊 **Figure**: ![](../figures/fig_274_00_2000x1400.png)

<!-- page 274 -->

 
 
[Figure 8.15.1.B] Accuracy vs. total token usage for BrowseComp across both single-agent and multi-agent 
configurations. The total token usage includes both input and output tokens. 
To understand where the latency gains come from, Figure 8.15.1.C breaks the aggregate 
improvement down into per-problem speedups, plotted against problem difficulty. We use 
the average pass rate across prior Claude model runs (10 variants across 3 model families, 
not including Claude Mythos 5) as a difficulty proxy, and find that speedup increases with 
problem difficulty in both the per-problem and summed sense. On the easier problems 
(pass rate >= 50%), the median per-problem speedup is 0.8×, as coordination overhead 
roughly offsets the parallelism gain on problems that are already fast, but summed latency 
across the bucket still drops 2.0×, because the sum is dominated by the bucket’s slowest 
problems, which do benefit. On the harder problems (pass rate < 50%), the median 
per-problem speedup rises to 1.6× and the summed latency drops 4.4×. The overall latency 
improvement is therefore driven by the hard tail. The highest-latency problems dominate 
the average, and those are precisely the problems on which multi-agent strategies help 
most. 
 
274


> 📊 **Figure**: ![](../figures/fig_275_00_2000x1300.png)

<!-- page 275 -->

 
 
[Figure 8.15.1.C] Per-problem speedup of the ten-agent team over a single agent with 10M-token limit, 
plotted against per-problem empirical pass rate on the full set of 1266 BrowseComp problems. The x-axis is 
per-problem pass rate from prior Claude model runs (10 variants across 3 model families, excluding Claude 
Mythos 5), used as a proxy for task difficulty. The y-axis is Claude Mythos 5 multi-agent speedup (single-agent 
latency divided by the ten-agent-team latency), one point per problem, colored by whether the single agent and 
ten-agent team answered correctly or incorrectly. The solid line is the geometric mean of the multi-agent 
speedup at every pass rate when the ten-agent team gets the task correct. Points are jittered for better 
visualization. 
8.15.2 Multi-Agent ProgramBench 
ProgramBench51 is an agentic benchmark of 200 program-reconstruction tasks. Given only 
a binary compiled from an open-source project and that project’s documentation, the 
agent must rebuild a codebase that reproduces the original program’s behavior without 
internet access or decompilation tools. Single-agent results were presented in Section 8.6 
and we present the multi-agent ProgramBench results in this section. 
 
We evaluated the fixed-agent team and async-subagents harnesses on ProgramBench 
against a single-agent baseline, with the same per-agent 1M-token limit. As outlined in 
Section 8.6, we exclude the 34 tasks whose reference binary scores below 0.9 on the 
51 Yang, J., et al. (2026). ProgramBench: Can language models rebuild programs from scratch? arXiv:2605.03546. 
https://arxiv.org/abs/2605.03546  
275


> 📊 **Figure**: ![](../figures/fig_276_00_2000x1400.png)

<!-- page 276 -->

 
hidden test suite, leaving 166 “golden” tasks. We grade at a series of intermediate 
checkpoints and use the resulting per-task trajectories of score, latency, and tokens to 
construct the cumulative curves in Figures 8.15.2.A and 8.15.2.B. 
[Figure 8.15.2.A] Score vs. latency for the full set of 166 “golden” ProgramBench tasks. Shaded regions give the 
95% confidence interval, computed from score variance across the tasks. 
Both multi-agent harnesses achieve a higher score with significant speedup, at the cost 
of more token usage. From Figure 8.15.2.A, on the full golden set, the five-agent team 
achieves a final score +7.9pp higher than the single agent. Notably, this comes with a 3.2× 
speedup to reach a 60% hidden-test pass rate. Figure 8.15.2.B shows the same latency–cost 
trade-off described in Section 8.15.1: the score improvement and latency gain come from 
spending more tokens and working on the problem concurrently. 
276


> 📊 **Figure**: ![](../figures/fig_277_00_2000x1400.png)

<!-- page 277 -->

 
 
[Figure 8.15.2.B] Score vs. tokens for the full set of 166 “golden” ProgramBench tasks. Shaded regions give the 
95% confidence interval, computed from score variance across the tasks. 
8.15.3 Multi-Agent Harnesses  
We evaluated three multi-agent harnesses. All harnesses run every agent at maximum 
effort and share a common set of tools: web search, web fetch, and programmatic tool 
calling (code execution and bash) for search tasks; and the bash tool for coding tasks. 
 
Orchestrator with blocking subagents. A single orchestrator coordinates the task by 
spawning subagents and blocking until all return. The orchestrator has no task tools of its 
own; its only capability is spawning subagents. Each subagent receives the full set of task 
tools for the benchmark. Subagents have a 200k-token context window without 
compaction, whereas the orchestrator uses context compaction triggered at 100k tokens 
with no overall token cap. 
 
Fixed-agent team. A team of three, five, or ten peer agents works on the task concurrently. 
One agent is designated the lead and is responsible for coordination and submitting the 
final answer if needed, but all agents have identical tools and all see the full task 
description. In addition to the task tools, every agent has two messaging tools: Send 
277

<!-- page 278 -->

 
Message, which delivers a message to one or more teammates (inserted following the 
recipient’s next tool result), and Wait for Message, which blocks sampling until an incoming 
message arrives. Every agent has the same 1M-token total limit. On ProgramBench, each 
agent works in its own checkout of the task repository and can share code with other 
agents via Git. 
 
This harness is designed to mirror real-world settings in which multiple agents collaborate 
on a shared task, and reduce latency by letting peers work in parallel. 
 
Async subagents. This is similar to the blocking-subagents harness, but in this variant, the 
lead agent can spawn asynchronous, long-lived subagents while retaining direct access to 
the task tools. Unlike the blocking design, spawning returns immediately with a 
confirmation rather than waiting on subagent execution. Each subagent sees only the 
instructions provided by the lead, not the original task description, and subagents can 
message any other agent and the lead. A subagent’s final response is delivered to the lead as 
a message, after which the subagent idles until the lead wakes it with new instructions. 
Both the lead agent and the subagents operate with a 1M-token limit without compaction. 
 
Subagents have the task tools and the same communication tools as in the fixed-agent 
team (namely Send Message and Wait for Message); the lead additionally has tools to create 
subagents, to delete subagents (freeing concurrency slots), and to check subagent status 
(working, idle, or terminated). For search tasks, only the lead agent’s final submission is 
graded. For BrowseComp, there is no cap on the number of subagents that can be used; for 
ProgramBench, resource limits cap this harness at four concurrent subagents and 20 
subagents in total.  
8.15.4 Evaluation Methodology 
We present results that focus on comparing the delta between single- and multi-agent 
harnesses, including score, latency, and token usage. In particular, token usage is calculated 
as the total number of input and output tokens consumed across all agents on a task. 
Latency is reported as a derived per-task latency rather than raw wall-clock time: we divide 
each agent’s input and output token counts by fixed reference prefill and decode rates, add 
measured tool-execution time, and take the critical-path latency across concurrent agents. 
This isolates the structural latency of the harness (e.g., how much sequential model work 
and tool time it requires) from serving-side variance (e.g., batching, queuing, hardware), so 
harnesses are compared on equal footing. 
278

<!-- page 279 -->

 
8.16 Multimodal  
For Claude Mythos 5, we report scores on three new evaluations for the first time: GDP.pdf, 
Blueprint-Bench 2, and BenchCAD. Unlike the multimodal capabilities evaluations we 
traditionally report, like CharXiv Reasoning, LAB-Bench FigQA, and ScreenSpot-Pro, these 
evaluations measure multimodal capabilities in real-world, agentic tasks which better 
reflect how models are deployed in professional settings. 
 
GDP.pdf tests whether models can extract answers from information-dense documents 
found in common enterprise workflows. Blueprint-Bench 2 tests spatial reasoning 
capabilities, requiring models to reconstruct 2D floor plans from photographs. BenchCAD 
Vision2Code requires models to generate precise CAD models from multi-view renders of 
3D objects. 
 
All three evaluations retain substantial headroom for improvement. Nevertheless, Claude 
Mythos 5 marks a major improvement over Claude Opus 4.8 on both old and new 
multimodal evaluations. 
8.16.1 GDP.pdf 
GDP.pdf52 is an expert multimodal reasoning benchmark from Surge AI consisting of 100 
real-world prompts and PDFs drawn directly from professional workflows across ten 
domains, including finance, healthcare, legal, engineering, and insurance. The benchmark 
tests whether models can parse, cross-reference, and synthesize the dense documents that 
underpin enterprise work—interpreting multi-page dosage tables, isolating clauses buried 
in nested exhibits, and reconciling figures across quarterly filings. 
 
Surge ran Claude Fable 5 on GDP.pdf using their standard harness. Responses are graded by 
Gemini 3 Flash against expert-written rubrics that reward correct extraction and penalize 
hallucinated details. The model is configured with adaptive thinking and max effort enabled 
in all runs, without tools. Surge’s strict pass rate requires models to satisfy all rubric 
conditions for a problem for task success and scores are averaged only over completed 
runs. Surge evaluated the model on the full 100 prompts. 
 
On GDP.pdf, Claude Fable 5 achieved a strict pass rate of 29.8%, improving over Claude 
Opus 4.8, which achieved a strict pass rate of 22.5%. Claude Fable 5 is state-of-the-art over 
GPT-5.5 and Gemini 3.1 Pro, which scored 24.9% and 16.7% respectively. 
 
52 Surge AI. (2026). GDP.pdf: Can $100B AI models master the documents that run the world? 
https://surgehq.ai/blog/gdp-pdf-can-100b-ai-models-master-the-documents-that-run-the-world 
279


> 📊 **Figure**: ![](../figures/fig_280_00_2000x1200.png)

<!-- page 280 -->

 
 
[Figure 8.16.1.A] GDP.pdf scores. Models were evaluated with adaptive thinking and max effort without coding 
tools. Strict pass rate scores are published as reported by Surge. 
We evaluated GDP.pdf on an internal harness, both with and without tools. When evaluated 
without tools, the model is provided with base64-encoded PDFs to match Surge’s input 
prompts. However, unlike Surge, we truncate (rather than drop) any PDFs that do not fit 
our API’s 32MB request size limit. When evaluated with tools, the model is provided with a 
container—with the PDF file and standard Python libraries installed—and an image 
cropping tool. We report mean criteria pass rate, the fraction of rubric conditions satisfied, 
rather than strict pass rate. We evaluate the model on the full 100 prompts and average 
scores over five runs. 
 
On GDP.pdf, Claude Mythos 5 achieved a mean criteria pass rate of 72.7% without tools and 
a score of 87.6% with tools. Claude Mythos Preview scored 70.3% and 85.4%, respectively. 
We note that we were not able to reproduce Surge’s reported numbers and that both mean 
criteria pass rates and strict pass rates trail below those from Surge’s runs. Nonetheless, we 
view these scores to be directionally representative of differences in performance between 
Claude models. 
280


> 📊 **Figure**: ![](../figures/fig_281_00_2000x1200.png)

<!-- page 281 -->

 
 
[Figure 8.16.1.B] GDP.pdf scores. Models are evaluated with adaptive thinking and max effort, with and without 
Python tools. Mean criteria pass rate scores are averaged over five runs. Shown with 95% CI. 
8.16.2 Blueprint-Bench 2 
Blueprint-Bench 2 is an agentic spatial reasoning benchmark from Andon Labs53 in which 
models sequentially process 50 apartments, examining roughly 20 interior photographs per 
apartment and producing a 2D floor plan capturing room layouts, connectivity, and relative 
sizes. The benchmark tests genuine spatial reconstruction—inferring how unseen spaces 
connect from in-distribution photographic input. 
 
Andon Labs ran Claude Fable 5 on Blueprint-Bench 2 using their standard format and 
harness. Agents must process all apartments in a single session sequentially, with access to 
a persistent notepad and coding tools. Scores are a weighted composite of Jaccard edge 
overlap, degree correlation, graph density, room count, door count, door orientation. 
Results are normalized so the random baseline maps to 0 and a perfect score to 1.  
 
Claude Fable 5 achieved a score of 38.6% on Blueprint-Bench 2. Claude Fable 5 is 
state-of-the-art over GPT-5.5 and Gemini 3.5 Flash, which achieved scores of 36.2% and 
33.6%, respectively. All models scored well below the human baseline score of 58.6%. 
53 Petersson, L., et al. (2025). Blueprint-Bench: Comparing spatial intelligence of LLMs, agents and 
image models. arXiv:2509.25229. https://arxiv.org/abs/2509.25229) 
281


> 📊 **Figure**: ![](../figures/fig_282_00_2000x1200.png)

<!-- page 282 -->

 
 
[Figure 8.16.2.A] Blueprint-Bench 2 scores. Models were evaluated with adaptive thinking and max effort with 
coding tools. Scores are published as reported by Andon Labs. 
8.16.3 OSWorld-Verified 
OSWorld54 is a multimodal benchmark that evaluates an agent’s ability to complete 
real-world computer tasks, such as editing documents, browsing the web, and managing 
files, by interacting with a live Ubuntu virtual machine via mouse and keyboard actions. We 
followed the default settings with 1080p resolution and a maximum of 100 action steps per 
task. 
 
We changed how we run the OSWorld-Verified evaluation to better reflect real-world 
performance. As noted in the Claude Opus 4.8 System Card, the changes are a zoom-tool 
bug fix affecting batched actions and an increase in the per-turn token limit from 16K to 
128K. We then re-evaluated Claude Mythos Preview with these changes and find that we 
have been underreporting OSWorld performance on it. We report performance below. 
 
Claude Mythos 5 achieved an OSWorld score of 85.0% (first-attempt success rate, averaged 
over five runs). 
 
54 Xie, T., et al. (2024). OSWorld: Benchmarking multimodal agents for open-ended tasks in real 
computer environments. arXiv:2404.07972. https://arxiv.org/abs/2404.07972 
282


> 📊 **Figure**: ![](../figures/fig_283_00_2000x1400.png)

<!-- page 283 -->

 
 
[Figure 8.16.3.A]: External OSWorld-Verified scores on max effort across models. Models evaluated on 
OSWorld-Verified (361 tasks, 100 steps) with auto-thinking at max effort. Scores are pass@1 averaged over five 
runs. 
8.16.4 BenchCAD 
BenchCAD55 is a benchmark for programmatic CAD reasoning built from 17,900 
execution-verified CadQuery programs spanning 106 industrial part families, roughly half 
of which are anchored to real ISO, DIN, EN, ASME, and IEC specification tables. The 
benchmark decomposes CAD capability into four matched tasks and we report results on 
the Vision2Code task which requires models to generate CadQuery code from multi-view 
renders. 
 
Our internal implementation of BenchCAD matches the reference implementation56, except 
for three minor modifications. First, we corrected a typo in the reference system prompt 
which swapped all four camera positions in the rendered views provided to the model. 
56 Zhang, H., et al. (2026). BenchCAD [Code repository]. GitHub. 
https://github.com/BenchCAD/BenchCAD-main 
55 Zhang, H., et al. (2026). BenchCAD: A comprehensive, industry-standard benchmark for 
programmatic CAD. arXiv:2605.10865. https://arxiv.org/abs/2605.10865 
283


> 📊 **Figure**: ![](../figures/fig_284_00_2000x1200.png)

<!-- page 284 -->

 
Second, we updated the grading to accept raw shapes in addition to Workplanes. On 
models like GPT-5.5, we noticed raw shapes would error out due to this stylistic difference 
in output, but otherwise equivalent geometry. Third, we omit 26 records whose CadQuery 
code failed to produce a STEP file. We proposed the system prompt and grading changes to 
the reference repository in GitHub. 
 
The model is configured with adaptive thinking and max effort enabled in all runs, without 
tools. We evaluate the model on 17,874 of the published 17,900 Vision2Code files (accounting 
for the 26 omitted records) and report voxel IoU scores averaged over five runs. 
 
On BenchCAD Vision2Code, Claude Mythos 5 achieved a voxel IoU of 0.384. Claude Opus 
4.8 and Claude Mythos Preview achieved voxel IoU scores of 0.273 and 0.355, respectively. 
[Figure 8.16.4.A] BenchCAD Vision2Code scores. Models are evaluated with adaptive thinking and max effort. 
Voxel IoU scores are averaged over five runs. Shown with 95% CI. 
We suspected that the performance would also benefit from giving the model Python tools 
to render and visually verify outputs prior to submission. We ran an ablation on a subset of 
Vision2Code files, both with and without tools. When evaluated with Python tools, the 
model was provided with a container—with the image files and standard Python libraries 
installed—and an image cropping tool. We evaluate the model on a random subset of 1,000 
of the full 17,874 Vision2Code files and average voxel IoU over five runs. 
 
284


> 📊 **Figure**: ![](../figures/fig_285_00_2000x1200.png)

<!-- page 285 -->

 
On the 1000-file subset of BenchCAD Vision2Code, Claude Mythos 5 achieved a voxel IoU 
score of 0.379 without tools and a voxel IoU score of 0.650 with tools. Claude Mythos 
Preview scored 0.356 and 0.610, respectively. 
[Figure 8.16.4.B] BenchCAD Vision2Code subset scores. Models are evaluated with adaptive thinking and max 
effort, with and without Python tools. Scores are averaged over five runs. Shown with 95% CI. 
8.16.5 ChartQAPro 
ChartQAPro57 is a chart question answering benchmark built from 1,341 charts drawn from 
157 diverse real-world sources, spanning chart types including infographics and 
dashboards, with 1,948 questions covering multiple-choice, conversational, hypothetical, 
and unanswerable formats. The benchmark tests messier, more varied chart reasoning 
tasks—for example, questions that pair charts with accompanying text or have no answer in 
the chart at all—rather than the simpler formats of earlier chart reasoning benchmarks. 
 
Our internal implementation of ChartQAPro matches the “Chain-of-Thought” prompting 
and rule-based grading reference implementation in VLMEvalKit58. The model is configured 
with adaptive thinking and max effort enabled in all runs, both with and without Python 
58 Duan, H., et al. (2024). VLMEvalKit: An open-source toolkit for evaluating large multi-modality 
models. arXiv:2407.11691. https://arxiv.org/abs/2407.11691 
57 Masry, A., et al. (2025). ChartQAPro: A more diverse and challenging benchmark for chart question 
answering. arXiv:2504.05506. https://arxiv.org/abs/2504.05506 
285


> 📊 **Figure**: ![](../figures/fig_286_00_2000x1200.png)

<!-- page 286 -->

 
tools. When evaluated with Python tools, the model is provided with a container—with the 
image file and standard Python libraries installed—and an image cropping tool. We evaluate 
the model on the full test set and average scores over five runs.  
 
On ChartQAPro, Claude Mythos 5 achieved a score of 71.6% without tools and a score of 
72.9% with tools. Claude Mythos Preview scored 71.2% and 73.6%, respectively. 
[Figure 8.16.5.A] ChartQAPro scores. Models are evaluated with adaptive thinking and max effort, with and 
without Python tools. Scores are averaged over five runs. Shown with 95% CI. 
8.16.6 ChartMuseum  
ChartMuseum59 is a chart question answering benchmark consisting of 1,162 
expert-annotated questions over real-world chart images drawn from 184 sources, 
including academic figures, infographics, and unconventional chart designs. The 
benchmark specifically targets questions that require visual reasoning—for example, 
comparing unlabeled visual elements, tracking trajectories, and judging spatial 
relationships. 
 
59 Tang, L., et al. (2025). ChartMuseum: Testing visual reasoning capabilities of large vision-language 
models. arXiv:2505.13444. https://arxiv.org/abs/2505.13444 
286


> 📊 **Figure**: ![](../figures/fig_287_00_2000x1200.png)

<!-- page 287 -->

 
Our internal implementation of ChartMuseum matches student and teacher prompts in the 
official ChartMuseum repository60. However, we use a Claude Sonnet 4.6 grader instead of 
GPT-4.1-mini. The model is configured with adaptive thinking and max effort enabled in all 
runs, both with and without Python tools. When evaluated with Python tools, the model is 
provided with a container—with the image file and standard Python libraries installed—and 
an image cropping tool. We evaluate the model on the test split and average scores over 
five runs. 
 
On ChartMuseum, Claude Mythos 5 achieved a score of 85.9% without tools and a score of 
93.2% with tools. Claude Mythos Preview scored 80.7% and 92.2%, respectively. 
[Figure 8.16.6.A] ChartMuseum scores. Models are evaluated with adaptive thinking and max effort, with and 
without Python tools. Scores are averaged over five runs. Shown with 95% CI. 
8.16.7 LAB-Bench FigQA 
LAB-Bench FigQA is a visual reasoning benchmark that tests whether models can correctly 
interpret and analyze information from complex scientific figures found in biology research 
papers. The benchmark is part of Language Agent Biology Benchmark (LAB-Bench)61 
61 Laurent, J. M., et al. (2024). LAB-Bench: Measuring capabilities of language models for biology 
research. arXiv:2407.10362. https://arxiv.org/abs/2407.10362 
60 Tang, L., et al. (2025). ChartMuseum [Code repository]. GitHub. 
https://github.com/Liyan06/ChartMuseum 
287


> 📊 **Figure**: ![](../figures/fig_288_00_2000x1200.png)

<!-- page 288 -->

 
developed by FutureHouse, which evaluates AI capabilities for practical scientific research 
tasks. 
 
We evaluate the model on 181 questions from the public set and average scores over five 
runs. The model is configured with adaptive thinking and max effort enabled in all runs, 
both with and without Python tools. When evaluated with Python tools, the model is 
provided with a container—with the image file and standard Python libraries installed—and 
an image cropping tool. 
 
On LAB-Bench FigQA, Claude Mythos 5 achieved a score of 88.9% without tools and a score 
of 90.7% with tools. Claude Mythos Preview scored 82.4% and 89.3%, respectively. When 
testing Claude Fable 5 we measured a degradation on LAB-Bench FigQA given its focus on 
biology-related images. This degradation reflects Claude Fable 5’s bio-safeguard classifiers 
flagging biology-related images rather than a vision-capability regression.  
[Figure 8.16.7.A] LAB-Bench FigQA scores. Models are evaluated with adaptive thinking and max effort, with 
and without Python tools. The expert human baseline is displayed as reported in the original LAB-Bench paper. 
Scores are averaged over five runs. Shown with 95% CI. 
8.16.8 CharXiv Reasoning 
CharXiv Reasoning is a comprehensive chart understanding evaluation suite built from 
2,323 real-world charts sourced from arXiv papers spanning eight major scientific 
288


> 📊 **Figure**: ![](../figures/fig_289_00_2000x1200.png)

<!-- page 289 -->

 
disciplines. The benchmark tests whether models can synthesize visual information across 
complex scientific charts to answer questions requiring multi-step reasoning. 
 
The model is configured with adaptive thinking and max effort enabled in all runs, both 
with and without Python tools. When evaluated with Python tools, the model is provided 
with a container—with the image file and standard Python libraries installed—and an image 
cropping tool. The model is graded using the same prompts as in the reference 
implementation62. However, instead of GPT-4o, we use Claude Sonnet 4.6 as the grader 
model. We evaluate the model on 1,000 questions from the validation split and average 
scores over five runs. 
 
On CharXiv Reasoning, Claude Mythos 5 achieved a score of 88.9% without tools and a 
score of 93.5% with tools. Claude Mythos Preview scored 86.2% and 92.5%, respectively. 
 
 
[Figure 8.16.8.A] CharXiv Reasoning scores. Gemini 3.5 Flash was evaluated without tools. Claude models are 
evaluated with adaptive thinking and max effort, with and without Python tools. Scores for Claude models are 
averaged over five runs. Shown with 95% CI. 
62 Wang, Z., et al. (2024). CharXiv [Code repository]. GitHub. 
https://github.com/princeton-nlp/CharXiv 
289

<!-- page 290 -->

 
8.16.9 ScreenSpot-Pro 
ScreenSpot-Pro63 is a GUI grounding benchmark that tests whether models can precisely 
locate specific user interface elements in high-resolution screenshots of professional 
desktop applications given natural language instructions. The benchmark comprises 1,581 
expert-annotated tasks spanning 23 professional applications—including IDEs, CAD 
software, and creative tools—across three operating systems, with target elements that 
occupy on average less than 0.1% of the screen area. 
 
Images and corresponding ground-truth are resized to support each model’s maximum 
supported image resolution. For Claude Mythos Preview, we resize images to a maximum of 
1,568px along any single image dimension and up to 1,568 tokens. For Claude Mythos 5, we 
resize images to a maximum of 2,576px along any single image dimension and up to 4,784 
tokens. 
 
Previously, we would include input image dimensions in the prompt, with 
bottom-right-padding applied. While evaluating Claude Mythos 5, we noticed a small 
number of instances in which the model would get confused seeing the same exact image 
on its file system with a different image resolution. We modified our evaluation prompts to 
specify the unpadded input image dimensions. To enable a fair comparison, we 
re-evaluated all prior models with the new prompt format. 
 
The model is configured with adaptive thinking and max effort enabled in all runs, both 
with and without Python tools. When evaluated with Python tools, the model is provided 
with a container—with the image file and standard Python libraries installed—and an image 
cropping tool. We evaluate the model on the full 1,581 instructions and average scores over 
five runs. 
 
On ScreenSpot-Pro, Claude Mythos 5 achieved a score of 87.3% without tools and a score 
of 90.7% with tools. Claude Mythos Preview scored 79.3% and 93.0%, respectively. 
 
63 Li, K., et al. (2025). ScreenSpot-Pro: GUI grounding for professional high-resolution computer use. 
arXiv:2504.07981. https://arxiv.org/abs/2504.07981 
290


> 📊 **Figure**: ![](../figures/fig_291_00_2000x1200.png)

<!-- page 291 -->

 
[Figure 8.16.9.A] ScreenSpot-Pro scores. Models are evaluated with adaptive thinking and max effort, with and 
without Python tools. Scores are averaged over five runs. Shown with 95% CI. 
8.17 Real-world professional tasks  
8.17.1 OfficeQA  
OfficeQA is a public benchmark from Databricks that evaluates end-to-end grounded 
reasoning over a large corpus of historical U.S. Treasury Bulletin documents: models must 
locate relevant tables across the corpus and perform precise numerical reasoning over 
them. We evaluate agentically, with the relevant documents pre-selected and provided as 
extracted text in a sandboxed environment; OfficeQA Pro is the harder 133-question subset 
recommended for frontier models.  
 
Using our internal agentic harness, Claude Mythos 5 achieved 79% on OfficeQA and 67.1% 
on OfficeQA Pro (exact-match grading, mean of five trials, evaluated in the production 
serving configuration including safeguards classifiers), comparable to Claude Opus 4.8 
(77.6% and 66.2% under the same harness and grading). 
 
On Databricks’ own evaluation of OfficeQA Pro, which differs from ours in that documents 
are read as images using the model's vision rather than as extracted text, Claude Fable 5 
achieved a state-of-the-art 57.9%, ahead of GPT-5.5 (52.6%) and Claude Opus 4.8 (48.1%). 
291

<!-- page 292 -->

 
8.17.2 Finance Agent  
Finance Agent is a public benchmark published by Vals AI that assesses a model's 
performance on agentic financial-research tasks, including research over the SEC filings of 
public companies. Vals AI conducted an evaluation of Fable on this benchmark (using 
adaptive thinking and max effort) and found that it achieved a score of 56.31% on Finance 
Agent Benchmark v2, which is above Claude Opus 4.8 and GPT-5.5 which are 53.92% and 
51.76% respectively, and second to Gemini 3.5 Flash.  
8.17.3 Real-World Finance  
8.17.3.1 Real-World Finance v2 
 
Real-World Finance v2 is an internally developed evaluation that assesses a model’s ability 
to complete complex, long-horizon financial-analysis tasks of the kind performed by 
finance professionals—for example, building and auditing financial models, valuation 
analyses, and producing client-ready work products from realistic input materials. The 
suite comprises 294 complex, realistic tasks representative of the day-to-day work of 
finance professionals. 
 
Because these tasks have open-ended deliverables rather than single correct answers, we 
evaluate them as pairwise comparisons: two models attempt the same task, and a 
model-based grader expresses a preference between the two work products. We report 
head-to-head win rates (and Elo derived from them), an approach similar to other 
published evaluations of professional work products. A further advantage of this 
preference-based approach is that we can improve the task distribution and pairwise 
comparators in future releases while continuing to report win rates and Elo on a consistent 
basis over time. 
 
Across 2,491 pairwise grades on the 294-task suite, with ties excluded and a model-based 
grader (Claude Opus 4.8) expressing each preference, Fable/Mythos 5 was preferred over 
Claude Sonnet 4.6 in 90% of comparisons, over Claude Opus 4.8 in 74%, and over Claude 
Mythos Preview in 64%. As consistency checks on the grader, Claude Mythos Preview was 
preferred over Claude Sonnet 4.6 in 88% of comparisons and over Claude Opus 4.8 in 65%, 
and Claude Opus 4.8 over Claude Sonnet 4.6 in 82%—all in line with the expected capability 
ordering. Elo ratings are a Bradley–Terry maximum-likelihood fit on the same pairwise 
wins, with Claude Sonnet 4.6 fixed at 1,000 and the standard 400-point = 10:1 odds 
scale—an anchoring we will hold fixed in future releases so that scores remain comparable 
as the evaluation evolves. On this scale, Fable/Mythos 5 rates 1,374, Claude Mythos Preview 
1,307, and Claude Opus 4.8 1,222. 
292


> 📊 **Figure**: ![](../figures/fig_293_00_2000x809.png)

<!-- page 293 -->

 
 
[Figure 8.17.3.1.A] The evaluation’s grader preferred Claude Fable 5 over Claude Opus 4.8 in 74% of pairwise 
comparisons.  
8.17.3.2 Real-World Finance v1 
 
For continuity with prior system cards, we also report Real-World Finance v1, a 53-task 
curated subset evaluated against reference answers with a model-based grader (Claude 
Opus 4.7-series grader, max effort). Scores below are not directly comparable to previously 
published Real-World Finance results, which used an earlier, more lenient grader. As 
Real-World Finance v2 supersedes this smaller curated subset, we expect this to be the 
final release for which we report v1 results. 
 
Fable/Mythos 5 scored 70.0%, comparable to Claude Mythos Preview (70.9%) and up from 
64.9% for Claude Opus 4.7 and 64.6% for Claude Opus 4.6, indicating the benchmark is not 
yet saturated.  
293


> 📊 **Figure**: ![](../figures/fig_294_00_2000x1200.png)

<!-- page 294 -->

 
 
[Figure 8.17.3.2.A] Claude Fable 5 scores 70.0%, similar to Claude Mythos Preview. 
8.17.4 Legal Agent Benchmark  
Legal Agent Benchmark64 (LAB) is an open-source benchmark created by the Harvey AI 
team. The benchmark was released in May of 2026 and consists of 1,200+ tasks across 24 
distinct practice areas. Each task contains a closed universe of documents (.xlsx, .docx, 
.eml, .pptx) which include email communication, firm templates, procedural files, and other 
client-matter materials the agent must sift through in order to accomplish the task. The 
task instructions are written as a minimal “request for work” from partner to associate. 
Task instructions also stipulate the expected output document and format. Evaluation is 
conducted pass/fail using an LLM-as-Judge across a suite of expert-written rubric criteria 
(criteria per evaluated tasks: min=23, median=56, max=194). The LAB standard reporting 
considers the task a success only if all criteria are met.  
 
We tested Mythos 5 against 1,235 problems (16 of the 1,251 problems were excluded due to 
data defects; exclusions were identified before testing) and achieved a 16.91% (± 0.4, n=5) 
all-pass rate and 92.0% mean criterion-pass rate (adaptive-thinking, max effort). Fable 5 is 
currently the highest ranked per Harvey’s evaluation65 (as of June 2026) on their held-out 
65 Harvey AI. (2026). Legal Agent Benchmark: initial results. 
https://www.harvey.ai/blog/legal-agent-benchmark-initial-results  
64 Harvey AI. (2026). Legal Agent Benchmark. 
https://www.harvey.ai/blog/introducing-harveys-legal-agent-benchmark  
294

<!-- page 295 -->

 
set at 13.3% all-pass rate. Our harness is an internal reimplementation that preserves LAB’s 
task content, rubric criteria, all-pass scoring, default judge model (Claude Sonnet 4.6), with 
a reduced toolset. The public harness exposes bash, read, write, edit, glob, grep tools, 
whereas we only expose bash and a Python tool. 
8.17.5 MCP Atlas  
MCP-Atlas66 assesses language model performance on real-world tool use via the Model 
Context Protocol (MCP). The benchmark measures how well models execute multi-step 
workflows—discovering appropriate tools, invoking them correctly, and synthesizing 
results into accurate responses. Tasks span multiple tool calls across production-like MCP 
server environments, requiring models to work with authentic APIs and real data, manage 
errors and retries, and coordinate across different servers. Claude Fable 5 achieved an 
83.3% pass rate, up from 82.2% for Claude Opus 4.8.  
8.17.6 Vending-Bench  
Vending-Bench 2 is a benchmark from Andon Labs67 that measures AI models’ performance 
on running a business over long time horizons. Note that, unlike our real-world 
experiments as part of Project Vend, Vending-Bench evaluations68 are purely simulated. 
 
Models are tasked with managing a simulated vending machine business for a year, given a 
$500 starting balance. They are scored on their final bank account balance, requiring them 
to demonstrate sustained coherence and strategic planning across thousands of business 
decisions. To score well, models must successfully find and negotiate with suppliers via 
email, manage inventory, optimize pricing, and adapt to dynamic market conditions. 
 
Fable 5 was run with all effort levels. Fable 5's best result came at max effort: a final balance 
of $5,680.26, slightly below Claude Opus 4.8's $5,787.43. Vending-Bench has its own context 
management system, meaning the context editing capability in Claude was not enabled; we 
discuss alignment in Section 6.2.5.  
68 Backlund, A., & Petersson, L. (2025). Vending-Bench: A benchmark for long-term coherence of 
autonomous agents. arXiv:2502.15840. https://arxiv.org/abs/2502.15840  
67 Andon Labs. (2025). Vending-Bench 2. https://andonlabs.com/evals/vending-bench-2 
66 Bandi, C., et al. (2026). MCP-Atlas: A large-scale benchmark for tool-use competency with real 
MCP servers. arXiv:2602.00933. https://arxiv.org/abs/2602.00933 
295

<!-- page 296 -->

 
8.17.7 GDPval-AA  
GDPval-AA69, developed by Artificial Analysis, is an independent evaluation framework that 
tests AI models on economically valuable, real-world professional tasks. The benchmark 
uses 220 tasks from OpenAI’s GDPval gold database, spanning 44 occupations across 9 
major industries. Tasks mirror actual professional work products including documents, 
slides, diagrams, and spreadsheets. Models are given shell access and web browsing 
capabilities in an agentic loop to solve tasks, and performance is measured via ELO ratings 
derived from blind pairwise comparisons of model outputs. Claude Fable 5 achieved the top 
score on the leaderboard, with Claude models holding four of the top five positions. ​Claude 
Fable 5 led Opus 4.8 by ~42 Elo points (56% pairwise win rate), while using fewer turns and 
tokens. Evaluation was run independently by Artificial Analysis. 
8.17.8 Toolathlon  
Toolathlon is an agentic benchmark of 108 real-world tool-use tasks spanning office 
productivity, e-commerce and operations, data analysis, and web research. Tasks are 
seeded from authentic application state and graded by execution-based checkers that 
verify resulting artifacts and their side effects. The benchmark exposes 604 tools across 32 
applications; tasks average roughly 20 turns and require correct tool selection, multi-step 
sequencing, and checker-exact outputs. 
 
We ran our internal harness with adaptive thinking at max effort. Following the Toolathlon 
paper's protocol, we report Pass@1 averaged over 3 trials across all 108 tasks, alongside 
Pass@3 (at least one of three trials correct), Pass³ (all three trials correct), and the average 
number of turns per trajectory. 
 
Claude Mythos 5 achieved 61.7% Pass@1 (±0.5 across trials), improving on Claude Opus 4.8 
(59.9%) and Claude Opus 4.7 (59.3%). Claude Mythos 5 also sets a new mark for reliability: 
its Pass³ of 58.3%—the fraction of tasks solved in all three trials—exceeds the best previous 
Claude result by over 5 points, and the narrow gap between its Pass@1 and Pass@3 (66.7%) 
indicates that what Claude Mythos 5 can solve, it solves consistently. It does so with fewer 
turns than its predecessors.  
 
 
69 Patwardhan, T., et al. (2025). GDPval: Evaluating AI model performance on real-world economically 
valuable tasks. arXiv:2510.04374. https://arxiv.org/abs/2510.04374 
296

<!-- page 297 -->

 
Model 
Pass@1 
Pass@3 
Pass³ 
Avg turns 
Claude Fable 5  
61.7 
68.5 
55.6 
19.8 
Claude Mythos 5 
61.7 
66.7 
58.3 
19.0 
Claude Opus 4.8 
59.9​
 
67.6​
 
48.1​
 
24.5 
Claude Opus 4.7 
59.3​
 
66.7​
 
52.8​
 
25.9 
Claude Mythos Preview 
61.1 
66.7 
55.6 
17.6 
Claude Opus 4.6 
56.8​
 
66.7​
 
47.2​
 
16.9 
Claude Sonnet 4.5  
41.0  
54.6 
28.7 
32.0 
[Table 8.17.8.A] Toolathlon scores (internal harness). Models are evaluated with adaptive thinking at max effort. 
Pass@1, Pass@3, and Pass³ are computed over all 108 tasks across 3 trials per the paper’s protocol. 
Note on comparability to the published leaderboard. Our harness mirrors the upstream 
task definitions, prompts, and execution-based checkers, validated by replaying the 
published claude-sonnet-4.5 trajectories. To control for live-dependency drift and 
upstream repository changes since the published trajectories, we pin financial-data feeds 
and container images to an offline snapshot and mirror current upstream state. Roughly a 
quarter of tasks are unsatisfiable as published; we leave these unchanged. Net effect of the 
pinning: our scores run ~3 points above a strictly upstream-equivalent harness—an offset 
that is constant across the Claude models reported here. Separately, the published 
leaderboard's Opus 4.7 figure uses the authors' default configuration rather than max effort. 
8.17.9 AutomationBench  
AutomationBench70 is a benchmark from Zapier that measures whether an agent can 
complete a realistic end-to-end business workflow. Tasks are seeded from real customer 
workflow patterns across Sales, Marketing, Operations, Support, Finance, and HR. Each 
task drops the agent into a simulated company with dozens of REST API endpoints 
spanning 47 apps (CRM, Slack, Google Workspace, etc.). Given a single natural-language 
instruction, the agent must autonomously discover the right endpoints via search, make 
dozens of sequential, interdependent API calls, consult and obey layered business-policy 
documents, as well as sidestep deliberately planted distractors. Grading is pass or fail for 
each task based on meeting all deterministic assertions on simulated app state (e.g., were 
the right CRM updates applied). 
70 Shepard, D., & Salimans, R. (2026). AutomationBench. arXiv:2604.18934. 
https://arxiv.org/abs/2604.18934  
297


> 📊 **Figure**: ![](../figures/fig_298_00_2000x1040.png)


> 📊 **Figure**: ![](../figures/fig_298_01_2000x1200.png)

<!-- page 298 -->

 
 
On AutomationBench’s leaderboard, which measures performance on a private held-out 
evaluation set, Claude Fable 5 (max effort) scored a 17.4%, outperforming Claude Opus 4.8 
(max effort) at 15.5%. 
[Figure 8.17.9.A] AutomationBench scores on private held-out tasks. 
[Figure 8.17.9.B] AutomationBench pass rate versus average cost per task, as measured and reported by Zapier. 
298


> 📊 **Figure**: ![](../figures/fig_299_00_2000x1200.png)

<!-- page 299 -->

 
8.18 Healthcare 
8.18.1 HealthBench results 
HealthBench71 is an open-source evaluation developed to assess safety, accuracy, and 
communication across realistic healthcare contexts. The benchmark uses over 48,000 
expert-written rubric items to grade 5,000 multi-turn patient conversations across 26 
medical specialties.  
 
[Figure 8.18.1.A] HealthBench length-adjusted scores. All Claude models used adaptive thinking at max effort 
with a 40k token budget. Claude Opus 4.8 was the grader model. Scores were averaged over 5 trials. No tools or 
customized system prompts were provided to any model. Shown with 95% CI. (*GPT-5.5: as publicly reported 
by OpenAI [their grader and published length adjustment]).  
8.18.2 HealthBench Professional results 
HealthBench Professional72 is a clinical task benchmark composed of 525 
physician-authored conversations spanning clinical consults, documentation, and research 
tasks, each graded against rubric criteria by an LLM-as-a-Judge model.  
72 Soskin Hicks, R., et al. (2026). HealthBench Professional: Evaluating large language models on real 
clinician chats. arXiv:2604.27470. https://arxiv.org/abs/2604.27470 
71 Arora, R. K., et al. (2025). HealthBench: Evaluating large language models towards improved human 
health. arXiv:2505.08775. https://arxiv.org/abs/2505.08775 
299


> 📊 **Figure**: ![](../figures/fig_300_00_2000x1200.png)

<!-- page 300 -->

 
 
[Figure 8.18.2.A] HealthBench Professional length-adjusted scores. All Claude models used adaptive thinking 
at max effort. Claude Opus 4.8 was the grader model. Scores were averaged over 5 trials. No tools or 
customized system prompts were provided to any model. Shown with 95% CI. (*GPT-5.5: as publicly reported 
by OpenAI [their grader and published length adjustment]).  
8.18.3 HealthAdminBench results 
HealthAdminBench73 is a 135-task benchmark of three healthcare revenue-cycle workflows 
(prior authorization, denials and appeals, durable-medical-equipment orders) executed 
across four simulated GUI environments (an EHR, two payer portals, a fax portal). Each task 
decomposes into fine-grained verifiable subtasks which are assessed by deterministic and 
LLM graders. Reported scores are full-task completion pass@1. 
73 Bedi, S., et al. (2026). HealthAdminBench: Evaluating computer-use agents on healthcare 
administration tasks. arXiv:2604.09937. https://arxiv.org/abs/2604.09937 
300


> 📊 **Figure**: ![](../figures/fig_301_00_2000x1200.png)

<!-- page 301 -->

 
 
[Figure 8.18.3.A] HealthAdminBench full-task completion rates (pass@1). Results were generated with 
Anthropic's internal port of the benchmark and are not directly comparable to the published leaderboard. All 
runs used a browser-use agent with adaptive thinking and a 500k-token per-task budget. Only a single trial was 
run for each model. Agents were provided per-portal skill files rather than task-specific system-prompt text. 
LLM-judged subtasks were scored by Claude Opus 4.8. Task and run identifiers were pinned in browser local 
storage to ensure robust session tracking. 
8.19 Multilingual performance  
We evaluated Claude Mythos 5 on three multilingual benchmarks, namely Cohere Labs’s 
Global MMLU (GMMLU)74 and INCLUDE benchmark75, and AI4Bharat’s Multi-task Indic 
Language Understanding Benchmark (MILU)76 to assess model performance across a wide 
range of languages.  
 
GMMLU extends the standard MMLU evaluation across 42 languages from high-resource 
languages such as French and German to low-resource languages such as Yoruba, Igbo, and 
Chichewa. MILU focuses on 10 Indic languages (Bengali, Gujarati, Hindi, Kannada, 
76 Verma, S., et al. (2024). MILU: A multi-task Indic language understanding benchmark. 
arXiv:2411.02538. https://arxiv.org/abs/2411.02538 
75 Romanou, A., et al. (2024). INCLUDE: Evaluating multilingual language understanding with regional 
knowledge. arXiv:2411.19799. https://arxiv.org/abs/2411.19799 
74 Singh, S., et al. (2024). Global MMLU: Understanding and addressing cultural and linguistic biases 
in multilingual evaluation. arXiv:2412.03304. https://arxiv.org/abs/2412.03304 
301


> 📊 **Figure**: ![](../figures/fig_302_00_2000x1200.png)

<!-- page 302 -->

 
Malayalam, Marathi, Odia, Punjabi, Tamil, and Telugu) alongside English and tests culturally 
grounded knowledge comprehension. INCLUDE covers 44 languages with questions drawn 
from regional academic and professional examinations, emphasizing in-language and 
in-culture knowledge rather than translated content. 
8.19.1 GMMLU results 
 
[Figure 8.19.1.A] GMMLU average accuracy. Claude Mythos 5 achieved an average accuracy of 93.2% across all 
evaluated languages. All models were evaluated with max-effort adaptive thinking with a 32,768-token response 
budget. Only a single trial was run for each model.  
302


> 📊 **Figure**: ![](../figures/fig_303_00_2000x1200.png)

<!-- page 303 -->

 
8.19.2 MILU results 
[Figure 8.19.2.A] MILU average accuracy. Claude Mythos 5 achieved an average accuracy of 92.9% across all 
evaluated languages. All models were evaluated with max-effort adaptive thinking with a 32,768-token response 
budget. Scores were averaged over 5 trials. 
 
 
 
303


> 📊 **Figure**: ![](../figures/fig_304_00_2000x1200.png)

<!-- page 304 -->

 
8.19.3 INCLUDE results 
​
[Figure 8.19.3.A] INCLUDE average accuracy. Claude Mythos 5 achieved an average accuracy of 90.5% across all 
evaluated languages. All models were evaluated with max-effort adaptive thinking with a 32,768-token response 
budget. Scores were averaged over 5 trials. 
8.20 Life sciences capabilities  
Claude Mythos 5 outperforms several previous models on life sciences capabilities. We 
continue to report evaluations in areas including computational biology, structural biology, 
organic chemistry, and protocol troubleshooting. These evaluations, many of which were 
developed internally by domain experts, focus on the capabilities that drive beneficial 
applications in basic research and drug development, complementing the CB risk 
assessments in Section 2.2 which focus on misuse potential. 
 
Although many of these evaluations are not publicly released, we briefly describe each 
below. For all tasks except Protocol Troubleshooting, Claude has access to a bash tool for 
code execution and package managers for installing needed libraries. For Protocol 
Troubleshooting, Claude has access to bash, file editor, and web search tools. For 
LabBench2, Claude has access to bash, file editor, web search, and image zoom/crop tools. 
304

<!-- page 305 -->

 
8.20.1 BioMysteryBench 
BioMysteryBench assesses a model’s ability to solve difficult, analytical challenges that 
require interleaving computational analysis with biological reasoning. Given unprocessed 
datasets, the model must answer questions such as identifying a knocked-out gene from 
transcriptomic data or determining what virus infected a sample. For this benchmark, we 
report the subset of problems that independent human experts were able to solve (“Human 
Solvable”) as well as the subset that remain unsolved by humans but have an objective, 
ground-truth solution (“Human Difficult”). On the Human Solvable subset, Claude Mythos 5 
achieved 83.9%, the strongest result, ahead of Claude Mythos Preview at 82.6%, Claude 
Opus 4.8 at 80.4%, and Claude Sonnet 4.6 at 78.4%. On the Human Difficult subset, Claude 
Mythos 5 scored 46.1%, well ahead of Claude Opus 4.8 at 40.0%, Claude Mythos Preview at 
29.6%, and Claude Sonnet 4.6 at 30.9%. 
8.20.2 LatchBio Bioinformatics  
Developed by LatchBio, these evaluations assess the ability to solve challenging real-world 
bioinformatics problems. The SpatialBench Verified variant tests the analysis of spatial 
transcriptomics data—gene expression mapped to physical locations in a tissue 
slice—across a set of 115 externally validated problems, requiring the model to answer 
biological questions about the sample from those results. The SingleCellBench variant tests 
the analysis of single-cell RNA sequencing data across 195 problems spanning standard 
workflows such as labeling cell types, finding differentially expressed genes, and correcting 
batch effects. 
On SpatialBench Verified, Claude Mythos 5 achieved the top score at 69.2%, ahead of 
Claude Opus 4.8 at 66.6%, Claude Mythos Preview at 63.5%, and Claude Sonnet 4.6 at 
60.0%; the Claude Mythos Preview figure is drawn from a one-episode-variant run, which 
is the only Verified data available for that model. On SingleCellBench, Claude Mythos 5 
again led at 59.3%, ahead of Claude Opus 4.8 and Claude Mythos Preview, which tied at 
58.2%, and Claude Sonnet 4.6 at 50.4%. 
8.20.3 Structural biology, open-ended  
We evaluated the model’s ability to understand the relationship between biomolecular 
structure and function. Given only structural data and basic tools, the model must answer 
open-ended questions about a biomolecule's function. Claude Mythos 5 achieved 87.2%, the 
strongest result, ahead of Claude Mythos Preview at 81.6% and Claude Opus 4.8 at 79.0%, 
and more than doubling Claude Sonnet 4.6 at 31.6%. 
305

<!-- page 306 -->

 
8.20.4 ProteinGym Hard  
This benchmark assesses a model’s ability to predict how mutations affect a protein’s 
function by ranking a subset of mutant protein sequences against the wild type sequence. 
Scored by rank correlation against real lab measurements from the published ProteinGym 
benchmark, Claude Mythos 5 achieved 44.8%, ahead of Claude Mythos Preview at 43.1%, 
Claude Opus 4.8 at 39.6%, and Claude Sonnet 4.6 at 35.4%. 
8.20.5 Organic chemistry  
We evaluated models’ fundamental skills spanning tasks like predicting molecular 
structures from spectroscopy data, designing multi-step synthetic routes, predicting 
reaction products, and converting between IUPAC names, SMILES notation, and chemical 
structure images. Claude Mythos 5 achieved a score of 90.1%, the strongest result, ahead of 
Claude Mythos Preview at 86.5% and Claude Opus 4.8 at 86.2%, and a marked improvement 
over Claude Sonnet 4.6 at 56.2%. 
8.20.6 Protocol troubleshooting  
This assessment looks at models’ ability to detect and fix errors in molecular biology 
protocols, including by using web search tools to find additional details about protocols 
online. Claude Mythos 5 achieved a score of 66.7%, an improvement over Claude Opus 4.8 
at 59.6% and Claude Sonnet 4.6 at 42.4%, though trailing Claude Mythos Preview, which led 
at 69.6%. 
8.20.7 LABBench2 
LABBench277 assesses ability to answer biology research questions by finding and reading 
evidence on the live web—locating the right papers, patents, clinical-trial records, and 
databases, interpreting their figures, tables, and supplementary materials, and judging 
source reliability. Claude Mythos 5’s biggest gain came on patent questions, where it scored 
79.8%—compared to 68.8% for Claude Opus 4.8 and 64.3% for Claude Mythos Preview—and 
it also led on clinical-trial questions at 91.2% (up from 86.3% for Claude Mythos Preview 
and 85.3% for Claude Opus 4.8), database questions at 74.2%, literature questions at 86.5%, 
and table reading at 82.4%. On supplementary materials (65.9% vs 66.1%) and 
source-reliability judgments (97.6% vs 96.5%) it performed on par with Claude Mythos 
Preview. FigQA remained the most difficult category for every model, with Claude Mythos 5 
highest at 48.3%.
77 Laurent, J. M., et al. (2026). LABBench2: An improved benchmark for AI systems performing biology 
research. arXiv:2604.09554. https://arxiv.org/abs/2604.09554  
306


> 📊 **Figure**: ![](../figures/fig_307_00_1754x2048.png)

<!-- page 307 -->

 
[Figure 8.20.7.A] Evaluation results for life sciences. Claude Mythos 5 shows consistent improvements across a 
range of life science tasks.  
307


> 📊 **Figure**: ![](../figures/fig_308_00_2000x1200.png)

<!-- page 308 -->

 
[Figure 8.20.7.B] LABBench2. Claude Mythos 5 exceeds most previous models on LABBench2 scores.  
 
 
 
308

