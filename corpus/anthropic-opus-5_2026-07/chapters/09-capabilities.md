# 8 Capabilities (pp 152-194)

Source: primary PDF (corpus/anthropic-opus-5_2026-07/card.pdf), pdftotext -layout, pages 152-194. Verbatim.

8 Capabilities

8.1 Evaluation summary
Claude Opus 5 is meaningfully more intelligent than Opus 4.8 and achieves state of the art
performance on many benchmarks.

     Evaluation                                       Claude models               Other
                                                                                  models

                                              Opus 5     Opus 4.8     Fable 5   GPT 5.6 Sol

     SWE-bench Pro                             79.2        69.2         80          64.6

     SWE-bench Multilingual                    89.5        84.4        86.6           -

     SWE-bench Multimodal                      59.4        38.4        54.1           -

     DeepSWE v1.1                              68.8        59.0        69.7         72.7

     FrontierCode 1.1 (Main)                   53.4        46.5        53.5         47.5

     FrontierBench v0.1                        43.3        21.1        33.8         34.4​
                                                                                   (Codex)


     BrowseComp                                90.8        84.3        87.4         90.4

     Humanity’s Last Exam       No tools       56.3        49.8        56.5           -

                                With tools     64.7        57.9        63.9           -

     OSWorld 2.0                               70.6        55.7        66.1         62.6

     HealthBench Professional                  59.8        57.4       66.011        60.5

     GDPval-AA v2                              1861        1593        1747         1736

     AA-Briefcase                              1720        1346        1574         1505

     AutomationBench                           26.0        17.0         17.4         18.1

     ARC-AGI-1                                 97.5        92.5          -       97.5 (xhigh)


11
     Mythos 5


                                                                                       152

 ARC-AGI-2                                               90.4          72.1          -             92.5

 ARC-AGI-3                                            30.2 (high)       1.5          -             7.8
[Table 8.1.A] Capability evaluation summary. Unless otherwise noted, all Claude Opus 5 results use the
following standard configuration: adaptive thinking at max effort, default sampling settings (temperature,
top_p), averaged over 5 trials. Context window sizes are evaluation-dependent and do not exceed 1M tokens.
The best score in each row is bolded. Competitor figures are drawn from the respective developers’ published
system cards or benchmark leaderboards. See the Claude Fable 5 System Card for evaluation details of earlier
Claude models. FrontierBench results in this table are from Harbor’s evaluations.



8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal
SWE-bench (Software Engineering Bench) tests AI models on real-world software
engineering tasks. We report four variants, where each score is an average over five trials:

     ●​ SWE-bench Verified12 is a 500-problem subset, each verified by human engineers as
        solvable. Claude Opus 5 achieved 96.0%.
     ●​ SWE-bench Pro13 is a harder variant composed of problems drawn from
        actively-maintained repositories with larger, multi-file diffs and reduced public
        ground-truth leakage. Claude Opus 5 achieved 79.2%.
     ●​ SWE-bench Multilingual extends the format to 300 problems across 9
        programming languages. Claude Opus 5 achieved 89.5%.
     ●​ SWE-bench Multimodal14 adds visual context (screenshots, design mockups) to the
        issue descriptions (see Section 9.3 for details on the internal harness). Claude Opus
        5 achieved 59.4%.


8.3 DeepSWE v1.1
DeepSWE is a set of 113 long-horizon software engineering tasks built to measure the
capabilities of frontier coding agents. The tasks are diverse, reflect real-world complexity,
and are written from scratch to avoid benchmark contamination. Claude Opus 5 scored an
average of 68.8% over five trials.




12
   Jimenez, C. E., et al. (2024). SWE-bench: Can language models resolve real-world GitHub issues?
arXiv:2310.06770. https://arxiv.org/abs/2310.06770
13
   Deng, X., et al. (2025). SWE-bench Pro: Can AI agents solve long-horizon software engineering
tasks? arXiv:2509.16941. https://arxiv.org/abs/2509.16941
14
   Yang, J., et al. (2024). SWE-bench Multimodal: Do AI systems generalize to visual software
domains? arXiv:2410.03859. https://arxiv.org/abs/2410.03859


                                                                                                     153

[Figure 8.3.A] DeepSWE v1.1 score versus average cost per task across reasoning-effort levels.



8.4 FrontierCode
FrontierCode is an agentic coding benchmark of 150 software engineering tasks created
by Cognition. Tasks are derived from real pull requests in open-source repositories, e.g.
fixing websocket bugs in aiohttp, hardening Prisma’s browser bundle, or extending JSON
schema linting rules. Each task gives the agent a checked-out repository and a single issue
description; the agent then works autonomously in a containerized environment to
produce a final patch, with no human intervention and no timeout information. Patches are
graded against blocking functional criteria (primarily held-out unit tests) plus weighted
rubric criteria, including model-graded checks for required test coverage and prohibited
implementation patterns. Tasks were authored by maintainers of the underlying
repositories and individually reviewed by Cognition researchers, with a random subset
manually solved to verify fairness. We report FrontierCode’s overall score, a composite
measure that grades each patch on blocking functional criteria (held-out unit tests)
together with weighted code-quality rubric criteria, as mean@5.

Note: There is a decline in FrontierCode score above high effort. This reflects a tendency
for Opus 5 at these effort levels to make more changes than the task requires (e.g.,
refactoring or making other edits to improve the codebase). The eval is designed around


                                                                                                 154

writing mergeable code diffs without requiring human edits, so its model grader penalizes
out-of-scope changes that may be unnecessary, even if they are high-quality or helpful. We
found that adding a brief instruction to the prompt telling the model to stay within the
scope of the task recovered performance on most of these tasks, showing this is not
primarily a model limitation. However, we report the Opus 5 scores on this benchmark
without this prompt change or any changes to the official evaluation.

Opus 5 ranks 2nd on FrontierCode (Main) with a 53.4% score (each model at its best
reasoning effort), improving on Claude Opus 4.8 (46.5%) and leading GPT-5.6 Sol (47.5%).
Opus 5 also ranks 2nd on FrontierCode (Extended) with a 63.6% score, improving on
Claude Opus 4.8 (59.6%) and leading GPT-5.6 Sol (60.6%).




[Figure 8.4.A] FrontierCode (main set). Scores of Claude Opus 5, Claude Opus 4.8, Claude Fable 5, and GPT-5.6
Sol on the main set of FrontierCode v1.1, a coding evaluation run and scored by Cognition, at each model’s five
reasoning-effort settings. Claude Opus 5 reaches its best main-set score, 53.4, at medium effort.




                                                                                                       155

[Figure 8.4.B] FrontierCode (extended set). Scores of Claude Opus 5, Claude Opus 4.8, Claude Fable 5, and
GPT-5.6 Sol on the extended set of FrontierCode v1.1, a coding evaluation run and scored by Cognition, at each
model’s five reasoning-effort settings. Claude Opus 5 reaches its best extended-set score, 63.6, at medium
effort.




8.5 FrontierBench v0.1
FrontierBench v0.1 is a successor to Terminal-Bench 2.1 developed by the same team. It’s a
refreshed set of 74 harder tasks, with a larger emphasis on science and engineering
problems like computational biology, physics simulation, CAD, formal proofs, and GPU
performance work. It tests AI models on real-world work in terminal and command-line
containerized environments. In addition to evaluations run by Harbor presented in Table
8.1.A, we report here our own evaluations on the mini-SWE-agent harness on a GKE
backend.

On FrontierBench v0.1, Claude Opus 5 achieved a 44.4% mean reward, averaged over 5
attempts for each one of the 74 unique tasks, using xhigh effort (best result – max scored
similarly and within noise, landing at 43%). high effort achieves 39% mean reward for 19%
fewer output tokens on average, while low effort achieves 25% mean reward for 64% fewer
output tokens on average.

We also ran the benchmark on Claude Fable 5, which achieved 33.7% at max effort, Claude
Sonnet 5, 17% mean reward, and Claude Opus 4.8, which achieved 18.7%.




                                                                                                       156

Opus 5 safety classifiers flagged and refused 5% of the API calls, in 4% of the total trials,
falling back to Opus 4.8. Fable safety classifiers flagged 42% API calls on 26% of trials, also
falling back to Opus 4.8.


We’re also reporting 37.5% mean reward for GPT-5.6 Sol, run at max reasoning effort (its
best result), also using mini-swe-agent and also using the same GKE setup from all
other tests - to keep the comparison fair. GPT-5.6 Sol never triggers safety classifiers in
this eval, and thus no fallback model was configured or needed.


8.6 IMO 2026
The International Mathematical Olympiad (IMO) is a six-problem, two-day proof-based
competition for pre-university students. It is the final stage of the mathematical olympiad
track, sitting above national olympiads such as the United States of America Mathematical
Olympiad (USAMO), on which earlier Claude models were evaluated. The 2026 IMO took
place on July 15–16, 2026.

Because IMO solutions are proofs rather than short answers, grading can be challenging
and subjective. For each problem, we had a model write a rubric, which we checked against
publicly available reference solutions. Each of Claude Opus 5’s solutions was then judged
independently against these rubrics by a panel of three frontier models (Gemini 3.1 Pro,
Claude Opus 4.6, and Claude Mythos Preview). An answer counted as correct only when all
three judges agreed.

We prompted Claude Opus 5 to solve each IMO 2026 problem without using any agent
harness or tools, instructing it to provide a rigorous, self-contained proof. We set a
256,000-token output limit and used adaptive thinking at max effort. Attempts that
exhausted the output limit were resampled at lower thinking efforts; one of the solutions
required this remedy.

We had Opus 5 generate four independent solutions to each of the six problems. The panel
of models judged all 24 solutions to be correct. To corroborate the panel’s scoring, we had
human experts grade one pre-specified solution per problem (the first in the packet). These
experts also judged each solution to be correct, giving each a score of 7 out of 7 according
to the IMO rubric. Opus 5’s final score of 42/42 corresponds to gold-medal performance,
well above the 2026 gold-medal cutoff score of 29/42 points.




                                                                                         157

8.7 RiemannBench

RiemannBench is a private benchmark of 25 problems15 developed by Surge AI that spans
research-level topics in mathematics. Problems are written by mathematics professors,
graduate students, and PhD-holding IMO medalists and are designed to require sustained,
multi-step theoretical reasoning beyond the scope of competition mathematics. Each
problem has a unique, closed-form answer verified programmatically.




[Figure 8.7.A] RiemannBench scores with and without tools across Claude models. All models run on max
effort.



8.8 ArxivMath
ArXivMath is a final-answer benchmark of research-level mathematics maintained by
MathArena. Problems are extracted monthly from recent arXiv paper abstracts, then
filtered through automated and manual checks to ensure they are self-contained,
non-trivial, and verifiable. Because problems are drawn from active research, the
benchmark is more realistic and more closely connected to mathematical research than
contest or olympiad benchmarks.



15
  During evaluation we identified and corrected minor issues in the reference answers and grading;
all results are graded against the corrected setup. Scores are the mean over 4 attempts per problem.


                                                                                                   158

We evaluated Claude Opus 5 using the June 2026 release (49 problems total) to avoid
contamination with Opus’s training data. Claude Opus 5 with max effort scored 90.8%
without tools and 91.3% with tools, averaged over four runs per problem. In comparison,
GPT-5.6 Sol (max) scored 86.73% and Gemini 3.1 Pro Preview 65.99%, per the MathArena
leaderboard (both without tools).




[Figure 8.8.A] ArxivMath (June 2026) accuracy scores. Claude Opus 5, Claude Mythos 5, and Claude Opus 4.8
were evaluated internally with max effort; other scores are from the MathArena leaderboard.16 Except for
Claude Opus 5 (with tools), other scores are without access to tools.



8.9 Long context

8.9.1 Programbench

ProgramBench17 is a long context agentic coding benchmark of 200
program-reconstruction tasks. Given only a binary compiled from an open-source project
and that project’s documentation, the agent must rebuild a codebase that reproduces the
original program’s behavior without using internet access or decompilation tools. Tasks

16
   Our internal evaluation produces a score higher than the MathArena leaderboard for Claude Opus
4.8.
17
   Yang, J., et al. (2026). ProgramBench: Can language models rebuild programs from scratch?
arXiv:2605.03546. https://arxiv.org/abs/2605.03546


                                                                                                   159

range from small terminal utilities (jq, ripgrep) to large systems (FFmpeg, SQLite, the PHP
interpreter). Submissions are graded against execution-based behavioral tests—247,000+
across the benchmark, generated via agent-driven fuzzing.

We excluded 34 tasks for which the reference binary itself scores below 0.9 on the hidden
test suite (indicating test flakiness), leaving 166 tasks, and within those tasks we score only
against tests the reference binary passes. We report the hidden test pass rate across 5
episodes, each continuing from the previous episode’s codebase with a fresh context
budget of up to 1M tokens. On this set, Claude Opus 5 scored 83% after the first episode,
increasing to 93% by the fifth episode. For reference, Claude Opus 4.8 scored 80% on the
first episode rising to 90% on the 5th, while Mythos 5 scored 84% and 93%. We believe
ProgramBench is a strong measure of long context coding performance: Opus 5 episodes
cover a range of context lengths up to the full 1M token window, and the tasks test long
context capabilities that closely align with practical downstream use cases.


8.10 Agentic search

8.10.1 HLE
Humanity’s Last Exam (HLE)18 is a multi-modal benchmark comprising 2,500 questions
across dozens of subjects designed to be difficult for even domain specialists to answer and
not quickly answered via internet search.

We tested Claude Opus 5 in two configurations: (1) reasoning-only without tools, and (2)
with web search, web fetch, programmatic tool calling, and code execution. In all runs,
thinking was set to auto and the total tokens used across contexts was capped at 1M.
Context compaction was not used for these results. Claude Opus 4.6 served as the model
grader.

To guard against result contamination in the tools variant, we blocklist known sources we
know discuss HLE for both the searcher and fetcher (see Appendix 9.1). We also use Claude
Opus 4.8 to review all transcripts and flag any that appear to have retrieved answers from
HLE-specific sources; confirmed cases are re-graded as incorrect.

Claude Opus 5 outperforms every other Claude model at a given price point.




18
     Phan, L., et al. (2025). Humanity’s Last Exam. arXiv:2501.14249. https://arxiv.org/abs/2501.14249


                                                                                                  160

[Figure 8.10.1.A] Humanity’s Last Exam (HLE) [with tools] reasoning-effort scaling. Accuracy on HLE as
reasoning efforts from low to max, against average billed cost per task (log scale). Claude Opus 5 costs are billed
API actuals. Comparison-model costs are billed actuals where available, cache-hit estimates otherwise.




                                                                                                          161

[Figure 8.10.1.B] Humanity’s Last Exam (HLE) [no tools] reasoning-effort scaling. Accuracy on HLE as
reasoning efforts from low to max, against average billed cost per task (log scale). Claude Opus 5 costs are billed
API actuals. Comparison-model costs are billed actuals where available, cache-hit estimates otherwise.


8.10.2 BrowseComp
BrowseComp19 tests an agent’s ability to find hard-to-locate information on the open web.
We ran Claude Opus 5 with web search, web fetch, programmatic tool calling, and code
execution. To extend beyond the 1M-token context window, we used context compaction,
triggered at 200k tokens. We use Claude Opus 4.7 as the model grader.

Claude Opus 5 outperforms every other Claude model at a given price point.




19
  Wei, J., et al. (2025). BrowseComp: A simple yet challenging benchmark for browsing agents.
arXiv:2504.12516. https://arxiv.org/abs/2504.12516


                                                                                                          162

[Figure 8.10.2.A] BrowseComp, token budget scaling. Accuracy on BrowseComp as the per-task token budget
grows from 1M to 10M, against average billed cost per task (log scale). Claude Opus 5 costs are billed API actuals.
Comparison-model costs are billed actuals where available, cache-hit estimates otherwise. Opus 5 was run with
an unreleased effort configuration; comparison models were run at max effort.




                                                                                                          163

[Figure 8.10.2.B] BrowseComp at a 10M-token budget, reasoning-effort scaling. Accuracy on BrowseComp at a
fixed 10M-token budget as reasoning efforts from low to max, against average billed cost per task (log scale).
Claude Opus 5 costs are billed API actuals. Comparison-model costs are billed actuals where available,
cache-hit estimates otherwise.


8.10.3 DeepSearchQA
DeepSearchQA20 is “a 900-prompt benchmark for evaluating agents on difficult multi-step
information-seeking tasks across 17 different fields”. Its tasks require the model to conduct
extensive searches to compile a list of exhaustive answers.

Claude models were run with web search, web fetch, programmatic tool calling and
adaptive thinking enabled. We used a 1M token budget and did not use context compaction.




20
  Gupta, N., et al. (2026). DeepSearchQA: Bridging the Comprehensiveness Gap for Deep Research
Agents. arXiv:2601.20975. https://arxiv.org/abs/2601.20975


                                                                                                     164

[Figure 8.10.3.A] DeepSearchQA reasoning effort scaling. Mean F1 on DeepSearchQA (900 multi-hop
web-research questions) at a 980k-token budget, at reasoning efforts from low to max, against average billed
cost per task (log scale). Claude Opus 5 costs are billed API actuals; comparison-model costs are billed actuals
where available, cache-hit estimates otherwise.


8.10.4 DRACO
Deep Research Accuracy, Completeness, and Objectivity (DRACO21) is a deep research
benchmark from Perplexity that aims to evaluate how well models perform at the type of
complex research questions that real users would ask. DRACO consists of 100 curated tasks
derived from real user queries across a variety of domains. The questions are graded using
expert written rubrics that cover four categories: factual accuracy, breadth and depth of
analysis, presentation quality, and citation quality.

We evaluated Claude models with web search, web fetch, programmatic tool calling, code
execution and a 1M token limit.




21
 Zhong, J., et al. (2026). DRACO: a cross-domain benchmark for Deep Research Accuracy,
Completeness, and Objectivity. arXiv:2602.11685. https://arxiv.org/abs/2602.11685


                                                                                                         165

Grading methodology
The original DRACO paper uses Gemini 3 Pro, which is no longer available, as the primary
judge model. For our evaluations, we used Opus 4.6 to grade responses against the per-task
rubrics using the same binary MET/UNMET verdicts, aggregated into a normalized score
per the paper’s §4.2 formula. We follow the paper’s protocol of five independent grading
runs per response and report the mean. Our judge prompt is taken from the paper’s
Appendix C.5. The paper’s Appendix A shows judge choice can shift absolute scores by
10–25 points while preserving system ordering, so our scores are not directly comparable
to the paper’s headline numbers.

Aside from the change in the judge model, the only other difference from the original paper
is that we instructed the model to write its complete final report to a file in its execution
environment and grade only that file’s contents, rather than grading the full agent
transcript; this isolates the deliverable from intermediate tool output. Earlier Claude
evaluations marked the report span with <result> tags instead; at high reasoning effort,
models occasionally omitted the tags, causing complete reports to score as empty. The
file-based protocol removes that dependency, and control runs showed it recovers those
losses without otherwise affecting scores.




[Figure 8.10.4.A] DRACO reasoning-effort scaling. Normalized score on DRACO (agentic data analysis) at a
980k-token budget, at reasoning efforts from low to max, against average billed cost per task (log scale). Claude




                                                                                                        166

Opus 5 costs are billed API actuals; comparison-model costs are billed actuals where available, cache-hit
estimates otherwise.



8.11 Multi-Agent
We evaluated Claude Opus 5 in a variety of multi-agent configurations. In these setups,
several instances of the model collaborate on a single task. Below, we highlight our results
across two benchmarks: BrowseComp (§8.11.1) and ProgramBench (§8.11.2), and describe the
harnesses we tested (§8.11.3) and the measurement methodology (§8.11.4).


8.11.1 Multi-Agent BrowseComp
BrowseComp tests an agent’s ability to find hard-to-locate information on the open web.
We ran multi-agent BrowseComp using the two harness types described in Section 8.11.3
and analyzed the results using the methodology described in Section 8.11.4. Figure 8.11.1.A
and Figure 8.11.1.B present multi-agent BrowseComp results alongside single-agent ones.
Here are some key findings:




[Figure 8.11.1.A] Accuracy vs. latency for BrowseComp across both single-agent and multi-agent
configurations. As described in the methodology section, the scores presented in this chart were gathered on a
pre-release configuration of Claude Opus 5, and as a result the single-agent numbers differ slightly from the
previous section.




                                                                                                       167

Multi-agent harnesses achieve the highest scores and Pareto-dominate the
score-latency frontier. Every multi-agent variant matches or exceeds the best single-agent
variant, with the 10-agent team reaching our highest score of 93.6%, +3.1pp over best
single-agent baseline. Latency improves alongside accuracy as agents are added: relative to
the single-agent 10M-token baseline, the N-agent team achieves speedups of 5.6×, 5.9× for
N=5 and 10 agents respectively, with the async-subagent team also scoring +2.8pp higher
than that baseline.




[Figure 8.11.1.B] Accuracy vs. cost for BrowseComp across both single-agent and multi-agent configurations.
As described in the methodology below, the scores presented in this chart were gathered on a pre-release
configuration of Claude Opus 5, and as a result the single-agent numbers differ slightly from the previous
section.

On the score-cost frontier, multi-agent extends this frontier up and to the right: Figure
8.11.1.B shows cost rising with agent count alongside score, demonstrating that multi-agent
configurations can productively absorb additional token budget by distributing work across
agents. Taken together, multi-agent harnesses offer a latency–cost trade-off: when latency
matters, N-agent team or async subagents can reach a given score faster, at higher cost.




                                                                                                    168

8.11.2 Multi-Agent ProgramBench
ProgramBench22 is an agentic benchmark of 200 program-reconstruction tasks. Given only
a binary compiled from an open-source project and that project’s documentation, the
agent must rebuild a codebase that reproduces the original program’s behavior without
using internet access or decompilation tools. Single-agent results were presented in
Section 8.9.1; we present the multi-agent ProgramBench results in this section.

We evaluated the 5-agent team and async-subagents harnesses on ProgramBench against a
single-agent baseline, with the same per-agent 1M-token limit. As outlined in Section 8.9.1,
we exclude the 34 tasks whose reference binary scores below 0.9 on the hidden test suite,
leaving 166 “golden” tasks. We grade at a series of intermediate snapshots and use the
resulting per-task trajectories of score, latency, and tokens to construct the cumulative
curves in Figures 8.10.2.A and 8.10.2.B.




22
  Yang, J., et al. (2026). ProgramBench: Can language models rebuild programs from scratch?
arXiv:2605.03546. https://arxiv.org/abs/2605.03546


                                                                                              169

[Figure 8.11.2.A] Score vs. latency for the full set of 166 “golden” ProgramBench tasks. A point on the curve
reads as the average fraction of hidden tests passed if every problem were stopped at that number of seconds.
Shaded regions give the 95% confidence interval, computed from score variance across the tasks. The shaded
band fades as problems finish their runs: the fainter the band, the fewer problems are still contributing data at
that point on the curve. As described in the methodology section, the scores presented in this chart were
gathered on a pre-release configuration of Claude Opus 5.

From Figure 8.11.2.A, on the full golden set, both 5-Agent Team and Async Subagents show
latency improvement at the same score compared to single-agent. In particular, the
5-agent team achieves a 2.2x latency improvement over the single-agent to reach the same
score of 0.6. The async-subagent curve largely sits between the two, improving on the
single agent but by a smaller margin than the 5-agent team, before taking the lead to get
the highest final score.




                                                                                                          170

[Figure 8.11.2.B] Score vs. tokens for the full set of 166 “golden” ProgramBench tasks. A point on the curve
reads as the average fraction of hidden tests passed if every problem were stopped at this amount of token
usage. Shaded regions give the 95% confidence interval, computed from score variance across the tasks. The
shaded band fades as problems finish their runs: the fainter the band, the fewer problems are still contributing
data at that point on the curve. As described in the methodology section, the scores presented in this chart
were gathered on a pre-release configuration of Claude Opus 5.

Figure 8.11.2.B shows the same latency–cost trade-off described in Section 8.11.1. The
latency gain comes from working on the problem concurrently and spending more tokens.


8.11.3 Multi-Agent Harnesses
We evaluated two multi-agent harnesses. Both share a common set of tools: web search,
web fetch, programmatic tool calling (code execution and bash) for search tasks, and the
bash tool for coding tasks. Every agent has a 1M token limit.

N-agent team. A team of N=5 or 10 peer agents works on the task concurrently. One agent
is designated the lead and is responsible for coordination and submitting the final answer if
needed, but all agents have identical tools and all see the full task description. In addition to
the task tools, every agent has two messaging tools: Send Message, which delivers a
message to one or more teammates (inserted following the recipient’s next tool result), and


                                                                                                        171

Wait for Message, which blocks sampling until an incoming message arrives. On
ProgramBench, each agent works in its own checkout of the task repository and can share
code with other agents via Git.

This harness is designed to mirror real-world settings in which multiple agents collaborate
on a shared task, and to reduce latency by letting peers work in parallel.

Async subagents. In this harness, we start with a lead agent which can spawn
asynchronous, long-lived subagents while retaining direct access to the task tools. The
spawning tool returns immediately with a confirmation rather than waiting on subagent
execution. Each subagent sees only the instructions provided by the lead, not the original
task description, and subagents can message any other agent and the lead. A subagent’s
final response is delivered to the lead as a message, after which the subagent idles until the
lead wakes it with new instructions. Subagents have the task tools and the same
communication tools as in the N-agent team (namely Send Message and Wait for Message);
the lead additionally has tools to create subagents, delete subagents (freeing concurrency
slots), and to check subagent status (working, idle, or terminated). For search tasks, only
the lead agent’s final submission is graded. There is no cap on the number of subagents that
can be spawned.


8.11.4 Evaluation Methodology
We present results that focus on comparing the difference between single- and
multi-agent harnesses, including score, latency, token usage, and cost. In particular, token
usage is calculated as the total number of tokens consumed across all agents on a task; cost
is calculated based on token usage and per-token API pricing, assuming perfect cache hits;
and latency is reported as a derived per-task latency rather than raw wall-clock time. We
divide each agent’s input and output token counts by fixed reference prefill and decode
rates, add its measured tool-execution time, and subsequently take the maximum of all
agent latencies. This isolates the structural latency of the harness (e.g., how much
sequential model work and tool time it requires) from serving-side variance (e.g., batching,
queuing, hardware), so harnesses are compared on equal footing.

Scores in this section, for both single-agent and multi-agent BrowseComp and
ProgramBench, were gathered on a pre-release configuration of Claude Opus 5, with an
unreleased effort configuration and without safeguards classifiers. They are helpful for
understanding the relative, but not absolute, performance of multi-agent harnesses.

BrowseComp runs were scanned after the fact with a verifier Claude and an automated
pipeline to identify answer leakage; any problems flagged were counted as incorrect.


                                                                                      172

8.12 Multimodal
We evaluated Claude Opus 5’s multimodal capabilities on four benchmarks drawn from
real-world, agentic tasks that reflect how models are deployed in professional settings:
complex chart reasoning (Chartography), CAD generation from multi-view renders
(BenchCAD Vision2Code), agentic computer-use (OSWorld 2.0), and professional document
understanding (GDP.pdf).

Claude Opus 5 demonstrates multimodal capabilities which scale with test-time compute.
On Chartography and GDP.pdf, Claude Opus 5 bridges the gap between Claude Opus 4.8
and Claude Mythos 5, offering much greater cost-performance at lower effort levels. On
BenchCAD Vision2Code and OSWorld 2.0, Claude Opus 5 is Pareto-dominant over Claude
Mythos 5 on the score-cost frontier when given tools to crop, analyze, and verify visual
inputs and outputs, and to interact with GUIs, respectively.

Indeed, we find that agentic tool-use is generally a more cost-effective method of scaling
test-time compute than adaptive thinking by itself. On both Chartography and BenchCAD
Vision2Code, Claude Opus 5 achieved significantly higher scores at the same or lower cost
when given both adaptive thinking and a standard set of tools, compared to when the
model is given adaptive thinking alone.


8.12.1 Chartography
Chartography23 is a chart understanding benchmark from Surge AI covering a set of 100
specialized chart types rarely evaluated in existing benchmarks. These include
Kaplan–Meier charts, candlestick charts, contour maps, wind rose diagrams, Sankey
diagrams, Bode plots, and 3D surface plots. Because different chart types can be read to
different degrees of precision, each answer is graded against an acceptable range set by
experts for that specific chart, rather than a single fixed tolerance.

The model is configured with adaptive thinking and max effort enabled in all runs, both
with and without tools. When evaluated with tools, the model is provided a container—with
the image file and standard libraries installed—and an image cropping tool. Our internal
grading implementation of Chartography matches the tasks and expert-determined
acceptable answer ranges in the official repository.24




23
   Surge AI (2026). Chartography: A benchmark for professional chart understanding. Surge AI.
https://surgehq.ai/blog/chartography
24
   Surge AI (2026). Chartography [Code repository]. GitHub.
https://github.com/surge-ai/chartography


                                                                                            173

Claude Opus 5 achieved a score of 29.6% without tools and 83.0% with tools. Claude Opus
4.8 scored 17.0% and 75.0%, while Claude Mythos 5 achieved scores of 36.0% and 85.2%,
respectively.




[Figure 8.12.1.A] Chartography scores. Claude models are evaluated with adaptive thinking and max effort, with
and without tools. Scores are averaged over five runs. Shown with 95% CI. *Gemini 3.5 Flash and GPT-5.6 Sol
scores as publicly reported by Surge AI, evaluated without tools.

Claude Opus 5 achieves similar performance as Claude Mythos 5 at max effort and with
tools, but Claude Opus 5 both extends and Pareto-dominates the score-cost frontier on
Chartography at lower effort levels. In fact, we find that leveraging the models’ agentic
coding capabilities to manipulate, analyze, and crop images can be significantly more
cost-effective than simply enabling adaptive thinking.




                                                                                                      174

[Figure 8.12.1.B] Chartography scores. Models are evaluated with adaptive thinking at various effort levels, with
and without tools. We use the effort parameter to adjust the amount of test-time compute spent. Scores are
averaged over five runs at each effort level. Shown with 95% CI.


8.12.2 BenchCAD
BenchCAD25 is a benchmark for programmatic CAD reasoning built from 17,900
execution-verified CadQuery programs spanning 106 industrial part families, roughly half
of which are anchored to real ISO, DIN, EN, ASME, and IEC specification tables. The
benchmark decomposes CAD capability into four matched tasks; we report results on the
Vision2Code task which requires models to generate CadQuery code from multi-view
renders.

Our internal implementation of BenchCAD matches the original reference implementation
except for two minor modifications.26 First, we corrected a typo in the reference system
prompt which swapped all four camera positions in the rendered views provided to the
model. Second, we updated the grading to accept raw shapes in addition to Workplanes. On

25
   Zhang, H., et al. (2026). BenchCAD: A comprehensive, industry-standard benchmark for
programmatic CAD. arXiv:2605.10865. https://arxiv.org/abs/2605.10865
26
   Zhang, H., et al. (2026). BenchCAD [Code repository]. GitHub.
https://github.com/BenchCAD/BenchCAD-main


                                                                                                         175

models like GPT-5.5, we noticed raw shapes would error out due to this stylistic difference
in output, but otherwise equivalent geometry. Both changes have already been merged into
the reference repository in GitHub.

The model is configured with adaptive thinking and max effort enabled in all runs, both
with and without tools. When evaluated with tools, the model was provided with a
container—with the image files and standard libraries installed—and an image cropping
tool. We evaluate the model on a random 1,000 file subset of the published 17,900
Vision2Code files, which we have historically found to be indicative of scores on the full set
within a 0.01 voxel IoU margin. We report voxel IoU scores averaged over five runs.

On the 1,000-file subset of BenchCAD Vision2Code, Claude Opus 5 achieved a voxel IoU
score of 0.366 without tools and a score of 0.821 with tools. Claude Opus 4.8 achieved
scores of 0.277 and 0.521, and Claude Mythos 5 scored 0.378 and 0.678, respectively.




[Figure 8.12.2.A] BenchCAD Vision2Code subset scores. Claude models are evaluated with adaptive thinking
and max effort, with and without tools. Scores are averaged over five runs and shown with 95% CI. *GPT-5.6 Sol
scores as publicly reported by OpenAI, evaluated on the full 17,900 files.

Increasingly, Claude models’ performance on this evaluation scales substantially with
test-time compute, in particular when the models are equipped with tools that enable
visual verification of intermediate outputs—not just adaptive thinking. Indeed when




                                                                                                     176

provided with tools, Claude Opus 5 surpassed Claude Mythos 5 on BenchCAD Vision2Code
by a large margin, in particular at higher effort levels.




[Figure 8.12.2.B] BenchCAD Vision2Code subset scores. Models are evaluated with adaptive thinking at various
effort levels, with and without tools. We use the effort parameter to adjust the amount of test-time compute
spent. Scores are averaged over five runs at each effort level. Shown with 95% CI.


8.12.3 OSWorld 2.0
OSWorld 2.027 is a multimodal benchmark that evaluates an agent’s ability to complete
real-world computer tasks by interacting with a live Ubuntu virtual machine via mouse and
keyboard actions. We followed the default settings, with 1080p resolution and a maximum
of 500 action steps per task. For tasks that require a model grader, we used Opus 4.8.

Opus 5 achieved an OSWorld 2.0 score of 70.57% (first-attempt success rate, averaged over
five runs). We also evaluated our previously released models on OSWorld 2.0 (GPT 5.6 Sol
and Muse Spark 1.1 scores sourced from their respective release posts):




27
  Yuan, M., et al. (2026). OSWorld 2.0: Benchmarking computer use agents on long-horizon
real-world tasks. arXiv:2606.29537. https://arxiv.org/abs/2606.29537


                                                                                                    177

[Figure 8.12.3.A] OSWorld 2.0 scores across models. Opus 5 achieves state of the art on this newly released
benchmark.

In addition to being our strongest computer-use model yet, Opus 5 represents a
meaningful jump in computer use efficiency.




[Figure 8.12.3.B] OSWorld 2.0 price vs performance across models.


8.12.4 GDP.pdf
GDP.pdf28 is an expert multimodal reasoning benchmark from Surge AI consisting of 100
real-world prompts and PDFs drawn directly from professional workflows across ten
28
  Surge AI. (2026). GDP.pdf: Can $100B AI models master the documents that run the world?
https://surgehq.ai/blog/gdp-pdf-can-100b-ai-models-master-the-documents-that-run-the-world


                                                                                                       178

domains, including finance, healthcare, legal, engineering, and insurance. The benchmark
tests whether models can parse, cross-reference, and synthesize the dense documents that
underpin enterprise work. This includes interpreting multi-page dosage tables, isolating
clauses buried in nested exhibits, and reconciling figures across quarterly filings.

We evaluated GDP.pdf using an internal harness, both with and without tools. When
evaluated without tools, the model is provided with base64-encoded PDFs to match Surge’s
input prompts. However, unlike Surge, we truncate (rather than drop) any PDFs that do not
fit our API’s 32MB request size limit. We used Opus 4.7 as a judge instead of Gemini 3 Flash.
When evaluated with tools, the model is provided with a container—with the PDF file and
standard libraries installed—and an image cropping tool.

We corrected a bug in our harness which was unnecessarily truncating PDFs longer than
100 pages but smaller than our 32MB request size limit. Fixing this issue led to significant
uplift on scores produced with our internal harness, as compared to our previously
published results. We re-ran prior models with the updated harness and plot the revised
scores, below. We report mean criteria pass rate, the fraction of rubric conditions satisfied
across tasks, averaged over completed runs, instead of strict pass rate. We evaluated the
model on the full 100 prompts and average scores over five runs.

On GDP.pdf, Claude Opus 5 achieved a mean criteria pass rate of 83.4% without tools and a
score of 85.5% with tools. Claude Opus 4.8 scored 77.5% and 84.8% and Claude Mythos 5
scored 81.8% and 87.3%, respectively. We note that Claude Opus 5 Pareto-dominates both
Claude Opus 4.8 and Claude Mythos 5 in the no tools setting, achieving significantly higher
scores at the same or lower cost. However, Claude Mythos 5 continues to lead among
Claude models on GDP.pdf in the tools setting.




                                                                                      179

[Figure 8.12.4.A] GDP.pdf scores. Models are evaluated with adaptive thinking at various effort levels, with and
without tools. We use the effort parameter to adjust the amount of test-time compute spent. Mean criteria pass
rates are averaged over five runs at each effort level. Shown with 95% CI.



8.13 Real-world professional tasks

8.13.1 OfficeQA
OfficeQA is a public benchmark from Databricks that evaluates end-to-end grounded
reasoning over a large corpus of historical U.S. Treasury Bulletin documents. Models must
locate relevant tables across the corpus and perform precise numerical reasoning over
them. We evaluate agentically, with documents provided as extracted text in a sandboxed
environment and code-execution tools available; OfficeQA Pro is the harder 133-question
subset recommended for frontier models.

Claude Opus 5 achieved 78.1% on OfficeQA and 66.9% on OfficeQA Pro. This is slightly
above Claude Opus 4.8, which achieved 77.6% and 66.2%, and slightly below Claude Mythos
5, which achieved 79.0% and 67.1%. Claude Opus 5 was evaluated on the public Messages
API with its production safeguards active (safety classifiers, with fallback to Claude Opus
4.8 on classifier refusal); the comparison models were evaluated on the internal API without
those safeguards.


                                                                                                       180

8.13.2 MCP Atlas
MCP-Atlas assesses language model performance on real-world tool use via the Model
Context Protocol (MCP). The benchmark measures how well models execute multi-step
workflows—discovering appropriate tools, invoking them correctly, and synthesizing
results into accurate responses. Tasks span multiple tool calls across production-like MCP
server environments, requiring models to work with authentic APIs and real data, manage
errors and retries, and coordinate across different servers.

Claude Opus 5 achieved an 85.8% pass rate, up from 82.2% for Opus 4.8. Mean claim
coverage of 89.1% indicated that most remaining failures were partial rather than complete.
In the time since we computed this benchmark score, effort settings may have changed
slightly for our production deployment and therefore some scores may not be precisely
reproducible.


8.13.3 Legal Agent Benchmark
Legal Agent Benchmark (LAB) is an open-source benchmark created by Harvey AI. The
benchmark consists of 1,200+ tasks across 24 distinct practice areas. Each task contains a
closed universe of documents, which include email communication, firm templates,
procedural files, and other client-matter materials the agent must sift through in order to
accomplish the task. The task instructions are written as a minimal “request for work” from
partner to associate. Task instructions also stipulate the expected output document and
format. Evaluation is conducted pass/fail using an LLM-as-Judge across a suite of
expert-written rubric criteria (criteria per evaluated task: min=23, median=56, max=194).
The LAB standard reporting considers the task a success only if all criteria are met.

We tested Claude Opus 5 against 1,235 problems (16 of the 1,251 problems were excluded
due to data defects; exclusions were identified before testing). It achieved a 23.58% (± 0.48,
n=5) all-pass rate and a 93.74% mean criterion-pass rate (adaptive thinking, max effort).
Claude Opus 5 was evaluated on the public Messages API with production safeguards,
falling back to Claude Opus 4.8 when a safety classifier is triggered. Since our previously
reported LAB results, we made minor grading pipeline fixes: correctly rendering Word
tracked changes in .docx deliverables and recovering outputs truncated at the token limit,
which together we estimate raise all-pass scores by 0.5–1 percentage points for any model
evaluated. Our harness is an internal reimplementation that preserves LAB’s task content,
rubric criteria, all-pass scoring, and default judge model (Claude Sonnet 4.6), but with a
reduced toolset. The public harness exposes bash, read, write, edit, glob, and grep tools,
whereas we only expose bash and a Python tool. Per Harvey’s evaluation on their held-out
set, Claude Opus 5 achieved an 11.7% all-pass rate and a 94.1% mean criterion-pass rate.



                                                                                       181

8.13.4 GDPval-AA

GDPval-AA v2, developed by Artificial Analysis, is an independent evaluation framework
that tests AI models on economically valuable, real-world professional tasks. The
benchmark uses 220 tasks from OpenAI’s GDPval gold database29, spanning 44 occupations
across 9 major industries. Tasks mirror actual professional work products including
documents, slides, diagrams, and spreadsheets. Models are given shell access and web
browsing capabilities in an agentic loop to solve tasks, and performance is measured via
ELO ratings derived from blind pairwise comparisons of model outputs. Claude Opus 5
takes the top two spots on the leaderboard: ELO 1861 at max effort and 1827 at xhigh. The
xhigh setting still outperforms every other model while using 25% fewer output tokens
than max. Evaluations were run independently by Artificial Analysis.


8.13.5 AA-Briefcase

AA-Briefcase, developed by Artificial Analysis, is a new benchmark for long-horizon
knowledge work in complex projects built by industry experts. Models work through
multi-week projects with many linked tasks and thousands of input source files; grading
combines rubric scoring and pairwise judging via a panel of frontier models to measure
verifiable task success, analytical quality, and presentation quality. Claude Opus 5 takes the
top three spots on the leaderboard: ELO 1720 at max effort, 1693 at xhigh, and 1606 at
high. The xhigh/high setting still outperforms every other model while using 15%/33%
fewer output tokens than max. Evaluation was run independently by Artificial Analysis.


8.13.6 Toolathlon Verified
Toolathlon is an agentic benchmark of 108 real-world tool-use tasks spanning office
productivity, e-commerce and operations, data analysis, and web research. Tasks are
seeded from authentic application state and graded by execution-based checkers that
verify the resulting artifacts and their side effects. The benchmark exposes more than 600
tools across 32 applications, and tasks require correct tool selection, multi-step
sequencing, and checker-exact outputs over long horizons—trajectories in our runs
averaged roughly 20–26 assistant turns. We evaluated against Toolathlon-Verified, the
authors’ final release (June 2026), in which task prompts, ground truths, and evaluators
were human-reviewed and finalized, with reference trajectories for eight models published
for external validation.




29
  Patwardhan, T., et al. (2025). GDPval: Evaluating AI model performance on real-world economically
valuable tasks. arXiv:2510.04374. https://arxiv.org/abs/2510.04374


                                                                                           182

We ran our internal harness with adaptive thinking at max effort and no safety classifiers or
fallback. Following the paper’s protocol, we report Pass@1 averaged over three trials across
all 108 tasks, alongside Pass@3 (at least one of three trials correct), Pass³ (all three trials
correct), and the average number of assistant turns per trajectory.

Claude Opus 5 achieved 80.6% Pass@1, ahead of Claude Opus 4.8 (79.9%) and Claude Sonnet
5 (74.7%) evaluated on the same harness.

 Model                            Pass@1             Pass@3             Pass³             Avg turns

 Claude Opus 5                    80.6               87.0               73.1              23.5

 Claude Mythos 5                  79.3               86.1               73.1              19.8

 Claude Opus 4.8                  79.9               88.0               71.3              20.4

 Claude Sonnet 5                  74.7               84.3               65.7              24.5
[Table 8.13.6.A] Toolathlon scores (internal harness). Models are evaluated with adaptive thinking at max effort.
Pass@1, Pass@3, and Pass³ are computed over all 108 tasks across 3 trials per the paper’s protocol.

Our harness mirrors the Toolathlon-Verified task definitions, prompts, and
execution-based checkers byte-for-byte, which we validated by replaying the authors’
published reference trajectories. To control live-dependency drift, we pin financial-data
feeds to a snapshot recorded at run time and pin container images. A small number of
upstream checker defects (for example, ground truth referencing a since-renamed
repository) affect all models symmetrically and are left unchanged..

A note on comparability to the published leaderboard: Our Claude Sonnet 5 and Claude
Opus 4.8 figures are roughly 3 points higher than the published leaderboard’s (71.6% and
76.2%). The gap comes entirely from null attempts—runs in which the authors’ harness
produced no trajectory (8 of 324 for Sonnet 5, 11 for Opus 4.8). The leaderboard counts
these as failures; excluding them, our figures match the authors’ published reference
trajectories within run-to-run noise.


8.13.7 AutomationBench
AutomationBench30 is a benchmark from Zapier that measures whether an agent can
complete a realistic end-to-end business workflow. Tasks are seeded from real customer
workflow patterns across Sales, Marketing, Operations, Support, Finance, and HR. Each
task drops the agent into a simulated company with dozens of REST API endpoints

30
  Shepard, D., & Salimans, R. (2026). AutomationBench. arXiv:2604.18934.
https://arxiv.org/abs/2604.18934


                                                                                                        183

spanning 47 apps (CRM, Slack, Google Workspace, etc.). Given a single natural-language
instruction, the agent must autonomously discover the right endpoints via search, make
dozens of sequential, interdependent API calls, consult and obey layered business-policy
documents, as well as sidestep deliberately planted distractors. Grading is pass/fail for
each task and based on meeting all deterministic assertions on simulated app state (e.g., the
correct CRM updates were all applied).

On AutomationBench’s leaderboard, which measures performance on a private held-out
eval set, Claude Opus 5 (max effort) scored 26.0%, a substantial gain over Claude Opus 4.8
(max effort) at 17.0% and Claude Fable 5 at 17.4%. Notably at medium effort, Claude Opus 5
scored 24% at $0.89 cost per task, significantly outperforming both Claude Opus 4.8 and
Fable 5 at less than half the cost.




[Figure 8.13.7.A] AutomationBench scores. Claude Opus 5 has higher performance and lower task cost than any
previous Claude model.



8.14 ARC-AGI

8.14.1 ARC-AGI-1 & ARC-AGI-2
ARC-AGI is a fluid intelligence benchmark developed by the ARC Prize Foundation. It is
designed to measure AI models’ ability to reason about novel patterns given only a few
(typically around 3) examples. Models are given input-output pairs of grids satisfying some


                                                                                                   184

hidden relationship, and are tasked with inferring the corresponding output for a new
input grid. These tests use semi-private validation sets to ensure consistency and fairness
across models.

The ARC Prize Foundation reports that Claude Opus 5 achieved a verified score of 97.50%
on ARC-AGI-1 and 90.42% on ARC-AGI-2 at max effort on their semi-private datasets. The
ARC-AGI-2 result is a substantial advance over prior Claude models (Claude Opus 4.7
reported 75.83% at max effort).




[Figure 8.14.1.A] ARC-AGI-1 performance as reported by the ARC Prize Foundation. Claude Opus 5 achieved
97.50% on ARC-AGI-1 at max effort.




                                                                                                  185

[Figure 8.14.1.B] ARC-AGI-2 performance as reported by the ARC Prize Foundation. Claude Opus 5 achieved
90.42% on ARC-AGI-2 at max effort.


8.14.2 ARC-AGI-3
ARC-AGI-3 is the ARC Prize Foundation's newest benchmark: an interactive evaluation built
from novel, turn-based game environments with no instructions, rules, or stated goals.
Models must explore each environment, figure out how it works and what winning looks
like, and carry what they learn across increasingly difficult levels; scoring is
efficiency-based and grounded in human action baselines. The reported results use a
semi-private evaluation set of games.

The ARC Prize Foundation reports that Claude Opus 5 achieved a verified score of 30.16%,
set at high effort, on the ARC-AGI-3 semi-private evaluation, roughly four times the best
previously reported score on the official leaderboard. GPT-5.6 Sol reached 7.78% at max
effort and Claude Opus 4.8 reached 1.52% at high effort. Results for Claude Opus 5 at max
effort were not available at the time of release.




                                                                                                 186

[Figure 8.14.2.A] ARC-AGI-3 performance as reported by the ARC Prize Foundation. Claude Opus 5 achieved a
Relative Human Action Efficiency (RHAE) score of 30.16% at high effort.

The ARC Prize Foundation also shared an analysis, produced by an LLM judge reviewing the
model's transcript on a single game, of how Claude Opus 5 approached the task. The model
completed Axis Reflect (ar25) with a score of 100, clearing all eight levels in 294 actions. The
judge described its defining strength on this game as turning the visual puzzle into explicit
algebra. By level 2 it had derived a simple reflection equation and by level 8 it had
generalized this to two-dimensional reflections, partitioning 60 targets into mirrored
quadrants, and calculating every piece's destination before executing. The judge also noted
some hypothesis churn on one level, where the model explored elaborate, unverified
theories before abruptly correcting itself, along with repetitive narration. But it observed
that failed exploration updated the model's understanding rather than producing loops.
The judge concluded: “Once the correct ontology is found, execution is extremely reliable.”




                                                                                                 187

8.15 Healthcare

8.15.1 HealthBench results

HealthBench31 is an open-source evaluation developed to assess safety, accuracy, and
communication across realistic healthcare contexts. The benchmark uses over 48,000
expert-written rubric items to grade 5,000 multi-turn patient conversations.

Claude Opus 5 achieved a raw score of 67.1%, which is the highest among all Claude models,
ahead of Claude Mythos 5 at 62.5%, Claude Opus 4.8 at 58.8%, and Claude Sonnet 5 at
59.2%. After length adjustment, which penalizes verbose model responses, Claude Opus 5
achieved a score of 57.8%.




[Figure 8.15.1.A] HealthBench raw and length-adjusted scores. All Claude models used adaptive thinking at max
effort. Claude Opus 4.8 was the grader model. Scores were averaged over 5 trials. No tools or customized
system prompts were provided to any model. Length-adjusted scores were calculated using the method
published in OpenAI’s GPT 5.5 system card. Shown with 95% CI..




31
 Arora, R. K., et al. (2025). HealthBench: Evaluating large language models toward improved human
health. arXiv:2505.08775. https://arxiv.org/abs/2505.08775


                                                                                                    188

8.15.2 HealthBench Professional results
HealthBench Professional32 is a clinical task benchmark composed of 525
physician-authored conversations spanning clinical consults, documentation, and research
tasks, each graded against rubric criteria by an LLM-as-a-Judge model.

Claude Opus 5 achieved a raw score of 73.4%, which is the highest amongst all Claude
models, ahead of Claude Mythos 5 at 70.3%, Claude Opus 4.8 at 60.3%, and Claude Sonnet 5
at 62.4%. After length adjustment, which penalizes verbose model responses, Claude Opus
5 achieved a score of 59.8%.




[Figure 8.15.2.A] HealthBench Professional raw and length-adjusted scores. All Claude models used adaptive
thinking at max effort. Claude Opus 4.8 was the grader model. Scores were averaged over 5 trials. No tools or
customized system prompts were provided to any model. Length-adjusted scores were calculated using the
method published in the HealthBench Professional paper. Shown with 95% CI.




32
  Soskin Hicks, R., et al. (2026). HealthBench Professional: Evaluating large language models on real
clinician chats. arXiv:2604.27470. https://arxiv.org/abs/2604.27470


                                                                                                      189

8.16 Multilingual performance
We evaluated Claude Opus 5 on three multilingual benchmarks—Global MMLU (GMMLU)33,
INCLUDE34, and Multi-task Indic Language Understanding Benchmark (MILU)35—to assess
model performance across a range of languages. GMMLU extends the standard MMLU
evaluation across 42 languages from high-resource languages such as French and German
to low-resource languages such as Yoruba, Igbo, and Chichewa. MILU covers 11
languages—10 Indic languages (Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Odia,
Punjabi, Tamil, and Telugu) and English—and tests culturally grounded knowledge
comprehension. INCLUDE covers 44 languages with questions drawn from regional
academic and professional examinations, emphasizing in-language and in-culture
knowledge rather than translated content.


8.16.1 GMMLU results




[Figure 8.16.1.A] GMMLU average accuracy. All Claude models used adaptive thinking at max effort. Scores
were reported for a single trial. No tools or customized system prompts were provided to any model.


33
   Singh, S., et al. (2024). Global MMLU: Understanding and addressing cultural and linguistic biases
in multilingual evaluation. arXiv:2412.03304. https://arxiv.org/abs/2412.03304
34
   Romanou, A., et al. (2024). INCLUDE: Evaluating multilingual language understanding with regional
knowledge. arXiv:2411.19799. https://arxiv.org/abs/2411.19799
35
   Verma, S., et al. (2024). MILU: A Multi-task Indic language understanding benchmark.
arXiv:2411.02538. https://arxiv.org/abs/2411.02538


                                                                                                    190

8.16.2 MILU results




[Figure 8.16.2.A] MILU average accuracy. All Claude models used adaptive thinking at max effort. Scores were
averaged over 5 trials. No tools or customized system prompts were provided to any model.


8.16.3 INCLUDE results




[Figure 8.16.3.A] INCLUDE average accuracy. All Claude models used adaptive thinking at max effort. Scores
were averaged over 5 trials. No tools or customized system prompts were provided to any model.



8.17 Life sciences capabilities
We continue to report evaluations in areas including computational biology, structural
biology, organic chemistry, and protocol troubleshooting. These evaluations, many of which
were developed internally by domain experts, focus on the capabilities that drive beneficial
applications in basic research and drug development, complementing the CB risk



                                                                                                     191

assessments in Section 2.2 which focus on misuse potential. Although many of these
evaluations are not publicly released, we briefly describe each below. For all evaluations
except ProteinGym, Protocols and Protein design, Claude has access to a bash tool for code
execution, a file editor and package managers for installing needed libraries. For
ProteinGym, Claude has access to a bash tool and a file editor, but no package managers.
For Protocols, Claude has access to bash, file editor, and web search tools. For Protein
design, Claude has no tool access.

8.17.1 BioMysteryBench

BioMysteryBench assesses a model’s ability to solve difficult, analytical challenges that
require interleaving computational analysis with biological reasoning. Given unprocessed
datasets, the model must answer questions such as identifying a knocked-out gene from
transcriptomic data or determining what virus infected a sample. For this benchmark, we
report the subset of problems that independent human experts were able to solve (“Human
Solvable”) as well as the subset that remain unsolved by humans but have an objective,
ground-truth solution (“Human Difficult”). (Note that we have removed 3 problems in the
human-solveable set and 6 problems in the human-difficult set based on external
feedback.)

In the Human Solvable subset, Claude Opus 5 achieved 90.1% ahead of Claude Mythos 5 at
89.0%, Claude Opus 4.8 at 88.5%, and Claude Sonnet 5 at 87.5%. On the Human Difficult
subset, Claude Opus 5 again led at 49.4%, ahead of Claude Mythos 5 at 46.5%, Claude Opus
4.8 at 42.4%, and Claude Sonnet 5 at 34.1%.

8.17.2 LatchBio Bioinformatics

Developed by LatchBio, these evaluations assess the ability to solve challenging real-world
bioinformatics problems. The SpatialBench Verified variant tests the analysis of spatial
transcriptomics data—gene expression mapped to physical locations in a tissue
slice—across a set of 115 externally validated problems, requiring the model to answer
biological questions about the sample from those results. The SingleCellBench variant tests
the analysis of single-cell RNA sequencing data across 195 problems spanning standard
workflows such as labeling cell types, finding differentially expressed genes, and correcting
batch effects.

On SpatialBench Verified, Claude Opus 5 achieved the top score at 72.5%, ahead of Claude
Mythos 5 at 69.2%, Claude Sonnet 5 at 67.8%, and Claude Opus 4.8 at 66.6%. On
SingleCellBench, Claude Opus 5 again led at 60.6%, ahead of Claude Mythos 5 at 59.3%,
Claude Opus 4.8 at 58.2%, and Claude Sonnet 5 at 56.2%.



                                                                                      192

8.17.3 ProteinGym Hard

This benchmark assesses a model’s ability to predict how mutations affect a protein’s
function by ranking a subset of mutant protein sequences against the wild type sequence. It
is scored by rank correlation against real lab measurements from the published
ProteinGym benchmark. Claude Opus 5 achieved 47.7%, the strongest result, ahead of
Claude Mythos 5 at 45.8%, Claude Opus 4.8 at 40.0%, and Claude Sonnet 5 at 36.6%.

8.17.4 Protein Design

This benchmark assesses Claude’s ability to generate novel protein sequences conditioned
on a variety of design constraints, such as natural language descriptions of a given protein
family, knot-topology, globularity and structural motifs for enzyme active sites and binding
pockets. It is scored by constraint satisfaction, protein folding confidence and sequence
novelty. Claude Opus 5 achieved 42.5%, ahead of Claude Mythos 5 at 41.4%, Claude Opus 4.8
at 32.0%, and Claude Sonnet 5 at 21.2%.

8.17.5 Organic chemistry, V2

We evaluated models’ fundamental skills spanning tasks like predicting molecular
structures from spectroscopy data, designing multi-step synthetic routes, predicting
reaction products, and understanding chemical structure images. This evaluation was
recently updated to include more challenging problems recommended by expert chemists.
Claude Opus 5 achieved a score of 61.6%36, the strongest result, ahead of Claude Mythos 5
at 58.9% and Claude Opus 4.8 at 50.4%, and a marked improvement over Claude Sonnet 5
at 40.6%.

8.17.6 Protocols

This assessment looks at models’ ability to assist with molecular biology protocols,
including by using web search tools to find additional details about protocols online. The
“troubleshooting” variant assesses Claude’s ability to detect and fix errors in protocols. The
“understanding” variant, created by Benchling, assesses Claude’s ability to take an online
protocol and extend it in additional directions. For the Troubleshooting variant, Claude
Opus 5 scored 61.1%, an improvement over Claude Opus 4.8 at 59.6%, though trailing
Claude Mythos 5, which led at 66.7%, and Claude Sonnet 5 at 62.3%. For the Understanding
variant, Claude Opus 5 achieved 78.4%, the strongest result by a wide margin, ahead of
Claude Mythos 5 at 68.1%, Claude Opus 4.8 at 62.3%, and Claude Sonnet 5 at 60.5%.

36
  Note that Claude Opus 5 timed out for 10 out of 1260 attempts, which were excluded from
aggregation, leading to ≤±0.006 effect on the score


                                                                                            193

[Figure 8.17.6.A] Life sciences capability evaluations. Performance of Claude Opus 5 and comparison models
across the benchmarks shown; per-benchmark results are discussed in the sections above.




                                                                                                    194
