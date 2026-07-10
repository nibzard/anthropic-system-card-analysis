# General Capabilities

*Source: Muse Spark 1.1 Evaluation Report, Meta, 2026-07-09*

*PDF pages: 101-106*

---

5      General Capabilities




Figure 44 General capability benchmark results.

We evaluate Muse Spark 1.1 over a diverse set of benchmarks spanning agents, coding, health
knowledge, multimodal understanding, and reasoning.


5.1      Overall Methodology
 • We compare our model to a basket of other industry models: Gemini 3.1 Pro, Claude Opus
   4.8 and GPT-5.5. We use the highest reasoning effort for both our model and other
   models—specifically high reasoning effort for Gemini, max reasoning effort for Claude,

                                                  100
  and xhigh reasoning effort for GPT. For coding and agentic benchmarks, we report self-
  reported results and only run internal evals when self-reported results are not available.
  For other benchmarks, we report the most favorable result between self-reported scores or
  our internal reproductions from the models’ APIs, unless indicated otherwise below.
• Multimodal evals with code execution: we perform evaluation with code execution as a
  server-side tool. When the model issues a code snippet, we execute the code in a sandbox
  environment and return the output to the model; the output can be text or images. Search
  and internet access are prohibited during the execution. For competitor models, we run
  either the same server-side tools or their native tool call served by the API to achieve best
  performance.
• Agentic evaluations for third-party models: the results represent our best-effort evaluations
  of third-party models, obtained using the same evaluation framework as for our internal
  models to ensure consistency. We note that our evaluation setup (e.g., agent tools
  and system prompts) may not be specifically tuned for proprietary third-party models.
  Therefore, the results may not reflect these models’ best performance when used in
  environments tailored to their specific strengths.
• API: All Muse Spark 1.1 results are run through Meta Model API, using xhigh reasoning
  effort.


5.2     Per-benchmark Details
5.2.1    Agents
• OSWorld-Verified: OSWorld-Verified is an agentic computer-use benchmark in which
  the agent operates a full Ubuntu desktop VM. We evaluate on the 361-task split that
  excludes Google Drive–dependent tasks. The agent is given a GUI computer-control
  tool only (no direct shell access) and interacts by taking screenshots and emitting GUI
  actions (click, type, scroll, key press). Grading is execution-based: each task defines
  programmatic getters/checkers that inspect the final VM state and return a 0–1 reward.
  The model receives screenshots at 1920 × 1080 and emits click targets in a normalized
  0–1000 coordinate space, and may batch several GUI actions per step. Each episode
  is capped at 200 steps, with screenshot truncation mechanism enabled. We report the
  mean per-task reward (sum of all task rewards ÷ number of tasks), matching the official
  OSWorld metric. Each task is attempted once. Gemini 3.1 Pro, Claude Opus 4.8 and
  GPT 5.5 results are sourced from their self-reported scores.
• OSWorld 2.0: OSWorld-2.0 is a long-horizon computer-use benchmark of 108 real-world
  workflows on a full Ubuntu desktop VM. Unlike OSWorld-1.0, whose tasks average ∼30
  tool calls, each V2 task is an end-to-end workflow taking a human a median of ∼1.6 hours
  / ∼318 tool calls, spanning multiple applications with a coherent stateful user profile,
  authentic input artifacts, and a dynamic environment (mid-task messages change the goal;
  some tasks require asking the user). The agent is given a computer-control (GUI) tool
  only—it takes screenshots and emits GUI actions (click/type/scroll/key, coordinates in a
  normalized 0–1000 space); grading is execution-based via each task’s Python evaluate().
  The model receives screenshots at 1920 × 1080 and emits click targets in a normalized


                                            101
  0–1000 coordinate space, and may batch several GUI actions per step. We run at a
  maximum of 500 steps, with screenshot truncation mechanism enabled. We report both
  strict binary completion (number of fully-correct tasks ÷ number of tasks) and partial
  score which is the mean per-task reward (sum of all task rewards ÷ number of tasks) as
  the primary metrics. Claude Opus 4.8 and GPT 5.5 results are sourced from the official
  leaderboard.
• WebArena-Verified: WebArena-Verified is a curated release of the WebArena benchmark
  for evaluating an agent’s ability to use a web browser to complete realistic, multi-step tasks
  in six self-hosted web environments spanning e-commerce, online forums, collaborative
  software development, and content management systems. Built on top of the original
  WebArena benchmark, every task description and success criterion has been manually
  re-audited, and task success is determined using a combination of answer matching and
  programmatic state matching. We expose the browser environment to the model through
  the OpenClaw browser tool. The model perceives and interacts with the browser through
  a hybrid observation-action space consisting of both DOMs and screenshots. We use a
  max number of tool calls of 150 and evaluate the complete suite of 812 tasks and report
  mean pass@1 following the official evaluation protocol.
• GDPval-AA: GDPval-AA evaluates AI agents on 220 real-world, economically-valuable
  professional tasks spanning 9 high-GDP U.S. sectors and 44 occupations, where each task
  requires producing a file-based deliverable (PDFs, spreadsheets, slide decks, or reports) of
  the kind experienced professionals produce on the job. Models solve tasks in an agentic
  loop, equipped with shell access and web browsing/search. Models are ranked by Elo
  rating derived from blind pairwise comparisons of their deliverables. Results are sourced
  from the Artificial Analysis GDPval-AA Leaderboard.
• JobBench: JobBench is a benchmark of 65 professional tasks across 35 white-collar
  occupations. Results are provided by the JobBench authors, following the official GitHub
  methodology with the OpenCode harness and Grok 4.3 as the judge model. Claude Opus
  4.8, GPT-5.5 and Gemini 3.1 Pro results are sourced from the official leaderboard.
• MCP Atlas: MCP Atlas comprises 1000 tasks requiring multi-step agentic tool use across
  36 real MCP servers and 220 tools. Results are sourced from Scale AI.
• Toolathlon-Verified: Toolathlon is an agentic tool-use benchmark in which a language agent
  completes 108 realistic, long-horizon tasks by calling real software tools spanning ∼32
  applications and ∼600 tools, exposed via MCP servers such as GitHub, Notion, filesystem,
  email, and spreadsheets. We evaluate on Toolathlon-Verified, the current release, which
  substantially revises many tasks to improve correctness and evaluation reliability. Results
  are obtained with our API using the official Toolathlon harness. Claude Opus 4.8, GPT-5.5
  and Gemini 3.1 Pro results are sourced from the official leaderboard.
• DeepSearchQA: DeepSearchQA is an agentic browsing evaluation where models use browser
  tools (search, open, find) to answer questions where the answer is a list of items. Grading
  uses gpt-oss-120B as the judge to extract the model’s predicted answer set, semantically
  matches predictions to targets, and computes an F1 score. We used the same search engine
  we selected across all models and applied to the same browser harness that has web search,
  web fetch, and find functionalities. Our results for Muse Spark 1.1 and Gemini 3.1 Pro
  have changed slightly from our last report due to some grading and infra fixes.


                                             102
• WideSearch: WideSearch evaluates large-scale browsing and web search abilities, using real
  user queries and verifiable results. Similar to DeepSearchQA, we also employ LLM-as-judge
  to extract the model’s prediction to match the ground truth (often in table format), and
  report the fbeta scores as the model performance. For the multi-agent setting, we use
  the same model for main and sub-agents. We approximate the user-perceived latency
  by aggregating the generation tokens on the critical path, which is obtained by always
  choosing the longest sub-agent trace among the same parallel group. While the main
  agent is evaluated under different reasoning strengths (RS), those of the sub-agents are
  given by the main agent, up to its own RS.
• Finance Agent v2: Finance Agent v2 evaluates a model’s ability to perform the work of
  entry-level financial analysts, with 927 expert-reviewed questions across public, private
  validation, and held-out test splits. See methodology for dataset design, splits, and access.
  We’re sourcing results from Vals AI.


5.2.2    Coding
• Terminal-Bench 2.1: Terminal-Bench (Stanford × Laude Institute) evaluates an agent
  on real-world tasks in terminal environments. We use a bash-tool-only agent harness to
  evaluate 89 Terminal-Bench 2.1 tasks from the official repository, where resources are
  capped at 6 CPU cores and 8GB RAM. We report pass@1 averaged over 5 attempts on
  each of the 89 tasks.
• SWE-Bench Pro: SWE-Bench Pro (Scale AI) features 731 diverse and complex agentic
  coding tasks. Muse Spark 1.1 results are sourced from Scale AI leaderboard. The evaluation
  was run using the mini-swe-agent harness. Claude Opus 4.8, GPT 5.5 and Gemini 3.1 Pro
  results are sourced from their self-reported scores.
• DeepSWE v1.1: DeepSWE (Datacurve) is a long-horizon software-engineering benchmark
  whose 113 tasks are written from scratch and graded by hand-written tests. We use an
  internal implementation that forks the bash-only mini-swe-agent harness to make the
  evaluation setup as close as possible to the official DeepSWE evaluation. We disabled the
  Internet during model rollouts and ran the evaluation on 64GB (RAM + Storage) VMs.
  We report pass@1 averaged over 5 attempts.
• VibeCodeBench v1.1: VibeCodeBench is a long-horizon, full-stack app development bench-
  mark, evaluating agent’s ability to build and deploy complete and functional web ap-
  plications from detailed specifications. Each built app is then graded by an automated
  browser agent that executes realistic multi-step user journeys through browser UI, verifying
  in-depth features & functionalities. See methodology for task and evaluation design. We’re
  sourcing results from Vals AI.


5.2.3    Health
• HealthBench Pro: OpenAI’s HealthBench Pro benchmark evaluates performance on real
  tasks that clinicians bring to AI for their work. HealthBench Pro comprises 525 evaluation
  data points graded by rubrics. We use GPT-5.4 with low reasoning effort as the grader
  and report the length-normalized rubric score as done in their paper.


                                            103
5.2.4    Multimodal
• CharXiv Reasoning: We use 1,000 chart reasoning questions from the CharXiv validation
  set. Grading uses gpt-oss-120b with high reasoning effort as the LLM-as-judge model,
  which evaluates semantic and mathematical equivalence between the model’s response and
  the ground-truth answer.
• BabyVision: BabyVision is a visual understanding benchmark of 388 questions across
  fine-grained discrimination, spatial perception, visual tracking, visual pattern recognition,
  mixing free-form and multiple-choice answers. Grading uses gpt-oss-120B with high
  reasoning effort as the LLM-as-judge model, which evaluates semantic equivalence between
  the model’s free-form response and the ground-truth answer.


5.2.5    Reasoning
• Humanity’s Last Exam (HLE): We use the full 2,500-question dataset and GPT o3-mini
  as the LLM-as-judge model, following the official HLE evaluation protocol. For our
  model’s with-tool result, we allow bash and browser tools with blocklist on huggingface.co,
  kaggle.com, paperswithcode.com, lmsys.org. For Claude Opus 4.8, GPT-5.5 and Gemini
  3.1 Pro with tools, we directly cite their self-reported scores.
• MRCR v2: MRCR v2 (Multi-Round Co-reference Resolution) is a long-context retrieval
  benchmark. We use OpenAI’s MRCR v2 data (openai/mrcr), re-binned by o200k_base
  token count. We evaluate the 8-needle variant at context length 1M whose prompt length
  falls in the 512K–1M token bins. Each task requires retrieving the target turn from among
  8 needles distributed across the full 1M-token context. It is pure retrieval-from-context
  with no agent tools: the model must reproduce a target string via retrieval and reasoning
  prefixed by a per-sample random hash. Grading is rule-based, using a sequence-matcher
  ratio between the response and the target, and we report the mean sequence-matcher ratio
  as the primary metric. For Gemini and GPT models, we cite their self-reported scores
  directly, since the setups differ across models.




                                            104
