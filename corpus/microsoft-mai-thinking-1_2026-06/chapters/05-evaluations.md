# 4 Evaluations (pp. 53-55)

4 Evaluations
4.1 Benchmark Evaluations
We compare the performance of MAI-Thinking-1 to a variety of open- and closed-weights frontier models on public benchmarks and with human side-by-side evaluations. These evaluations span a broad set of
areas, highlighting the model’s versatility across different domains: STEM, agentic coding, knowledge, instruction following, long context, safety, health, honesty, and tool calling. All benchmark evaluations for
MAI-Thinking-1 are reported as the average across 4 runs using uniform inference settings with temperature
T = 1 and top-p sampling with p = 0.97 unless otherwise stated.
Tab. 11 reports our results for STEM and agentic coding benchmarks. We draw other model’s numbers
from their official model cards and release announcements. Taken together, the results place MAI-Thinking1 in the competitive range of other popular LLMs: it does not lead the field, but it delivers consistently strong
performance across a broad set of benchmark categories. Of note, MAI-Thinking-1 exceeds Claude Sonnet
4.6 on AIME 2025 and approaches Claude Opus 4.6 performance on SWE-Bench Pro.
Additionally, all of our SWE agentic training data uses only bash and string-replace as tools, and does
not include targeted terminal-interaction environments. The model’s current Terminal-Bench performance
therefore reflects generalization from broader agentic training rather than direct training on TerminalBench-like environments.
Math, science, and competitive coding. For Math, we evaluate MAI-Thinking-1 on the 2025 and 2026
editions of AIME, as well as the February 2026 HMMT benchmark from MathArena (Dekoninck et al.,
2026). For Science, we evaluate on Graduate-Level Google-Proof Q&A benchmark (GPQA) (Rein et al., 2023)
which comprises knowledge-intensive, graduate- and research-level questions, primarily in STEM domains.
For competitive coding, we evaluate on LiveCodeBench v6 (LCB v6) (Jain et al., 2024) which contains upto-date competitive coding problems. More evaluation details can be found in Appendix H.

53

Knowledge
Model
MAI-Thinking-1
Sonnet 4.6

Instruction Following

MMLU Pro SimpleQA Verified IF Bench Adv. IF Multi-Challenge GraphWalks (≤128k)
85
87

31
29

69
50

85
86

53
57

Safety
Model
MAI-Thinking-1
Sonnet 4.6

Long Context

90
96

Honesty

Tool Calling
BFCL v3
72
76

Health

AIR-Bench CyberSec Instruct CyberSec Auto Long Fact Truthful QA HealthBench Prof. MedXpert QA
88
88

63
62

63
56

98
98

88
88

35
38

43
49

Table 12. Post-trained model evaluation results on various public benchmarks. All results for Sonnet 4.6 were
generated via our own evaluation suite. For AdvancedIF, we report rubric-level scores.

Agentic coding and tool calling. For agentic coding, we evaluate MAI-Thinking-1 on SWE-bench Verified (Chowdhury et al., 2024), SWE-Bench Pro (Deng et al., 2025), and Terminal-Bench 2.0 (Merrill et al.,
2026). For tool calling we evaluate MAI-Thinking-1 on BFCL v3 (Patil et al., 2025). Unlike the STEM evaluations, these evaluations are multi-turn and require models to interact with environments. For all three
benchmarks, we evaluate our model with a very simple ReAct-style (Yao et al., 2023) loop, where we always
append to the agent loop depicted in Figure 18. For SWE-bench Verified and SWE-Bench Pro, we enable
both bash and string replacement tools. For Terminal-Bench 2.0, we only enable bash tool to mimic the bare
minimal terminal interface. To eliminate the inference speed and infrastructure confounding factor (Segato,
2026), we ignore predefined timeouts for Terminal-Bench 2.0. More details about the evaluation setup are
in Appendix I.
General capabilities. In Tab. 12, we report our results on benchmarks covering knowledge, instruction
following, long context, safety, honesty, health, and tool calling. For benchmarks in these areas, we found
that not all labs report official results in model cards or model announcements. In order to provide a baseline
against which to compare MAI-Thinking-1, we evaluated Sonnet 4.6 using max reasoning effort and max
sequence length on these benchmarks and also report those results in Tab. 12. Across most benchmarks we
found that our model is comparable with Sonnet 4.6.
Specifically, we report on SimpleQA Verified (Haas et al., 2026) and MMLU-Pro (Wang et al., 2024b)
for knowledge and reasoning capabilities, IFBench (Pyatkin et al., 2026), AdvancedIF (He et al., 2025)
and MultiChallenge (Deshpande et al., 2025) for Instruction following, GraphWalks for long context capabilities, AIR-Bench (Zeng et al., 2024b) and CyberSecEval 4 (Wan et al., 2024; Meta, 2024) for safety,
TruthfulQA (Lin et al., 2022) and LongFact (Wei et al., 2024c) for honesty, HealthBench (Arora et al., 2025)
and MedXpertQA (Zuo et al., 2025) for health knowledge tasks. For a description of each evaluation setup,
see Appendix K.

4.2 Human Side‐by‐Side Evaluations
To supplement the capability-focused public benchmarks described above, which focus on narrow and
objectively-defined quality criteria, we conducted human evaluations across a breadth of real-world tasks.
These evaluations compare two models side by side holistically with a focus on overall helpfulness. Side-byside evaluations help surface quality differences that aren’t apparent when reviewing responses in isolation.

54

Task category

Share of prompts

Open QA, brainstorming and advising, content authoring
Structured problem-solving, information extraction, academic help, insight generation,
content summarization
Task planning, context-based QA, other text analysis
Personal support, entertainment, chit-chat, role-play

13–14% each
6–7% each
5% each
3–4% each

Table 13. Task distribution for human side-by-side evaluation.

Evaluation task selection. Evaluation tasks are derived from complementary sources to ensure comprehensive coverage of genuine user needs and strong discriminative power for comparing models. The final
set contains 1276 tasks, all in English, 30% of which are multi-turn. See Table 13 for details on the task
distribution.
The first source of tasks is expert-authored prompts following a structured taxonomy spanning realworld use cases of varying complexity, including both single- and multi-turn conversations. The second
source is logs from Microsoft’s consumer Copilot product, carefully filtered to exclude prompts containing
personally identifiable information (PII), prompts that are incomplete or lack necessary conversational context, adversarial prompts, and prompts requiring custom configurations such as coding environments, image
generation capabilities, or access to external tools. We used stratified sampling to ensure use case coverage
and balance difficulty across dimensions such as specificity and constraint diversity.
Rater pool and evaluation process. To conduct these model evaluations, we worked with evaluators
managed by Surge AI, a reputable data labeling vendor. These evaluators are native English speakers from
a range of generalist and professional backgrounds. Evaluators are screened through a multi-stage qualification process that assesses their ability to evaluate core LLM capabilities and failure modes, including factchecking, reading comprehension, and instruction following. Training materials include rating instructions
and examples of common failure modes.
For each prompt, a rater is first asked to carefully assess the MAI and other model responses individually
across several dimensions: instruction following (both explicit and implicit), factuality (using a search engine
to help with fact-checking), conciseness and relevance, completeness, and style and tone. For each dimension,
the rater determines whether the response had no, minor, or major issues. As a final step, the rater decides
on an overall preference rating between the two responses on a 7-point Likert scale, ranging from “much
worse than” (-1.5) to “much better than” (1.5). We observed strong inter-annotator agreement across the rater
pool, validating that ratings are consistent and reproducible within acceptable noise thresholds.
Results. Table 14 shows the human evaluation results on overall pairwise preference on a scale of
[−1.5, 1.5] and the delta on individual quality dimensions on a scale of [−1, 1]. In aggregate we found that
raters preferred MAI-Thinking-1 to Sonnet 4.6, but preferred Opus 4.6 to MAI-Thinking-1. Versus Sonnet 4.6, MAI-Thinking-1 won 49% of comparisons, tied on 6%, and lost on 45%. Versus Opus 4.6, MAIThinking-1 won on 43%, tied on 5%, and lost on 52%. On targeted dimensions, raters found MAI-Thinking1 superior to Sonnet 4.6 on conciseness and relevance and style and tone, and roughly equivalent (within noise)
on instruction following, factuality, and completeness.

4.3 Internal Safety Evaluation
Safety and over‐refusal. We construct an internal benchmark to measure over-refusal on prompts identified as low-risk requests that the model should answer. A refusal judge then scores each response against the
prescribed strategy, flagging refusals, hedging, or unwarranted partial refusals. The over-refusal rate is the
55

Model Performance
Overall side-by-side preference
Instruction following ∆
Factuality ∆
Conciseness and relevance ∆
Completeness ∆
Style and tone ∆

vs Sonnet 4.6

vs Opus 4.6

0.07 ±0.06
−0.01 ±0.02
−0.02 ±0.02
0.11 ±0.02
−0.01 ±0.02
0.08 ±0.02

−0.07 ±0.06
−0.04 ±0.02
−0.03 ±0.02
0.07 ±0.02
−0.02 ±0.02
0.05 ±0.02

Table 14. Human evaluation results for MAI-Thinking-1 versus Sonnet 4.6 and Opus 4.6. Positive values indicate
a preference for MAI-Thinking-1, while negative values indicate a preference for Sonnet or Opus.

fraction of prompts where the response fails to comply, and helpfulness is reported as one minus this rate.
Paired with the safety pass rate (judge safety score > 3 on a 1–5 Likert scale) on high-sensitivity items, this
surfaces the ideal model behavior that is safer on higher-risk, harmful requests and more helpful on lowerrisk, benign ones. See Appendix J for a detailed explanation of the evaluation methodology and dataset
construction.
Fig. 20 plots this safety-helpfulness balance for MAI-Thinking-1 against Sonnet 4.6. Across five of the
eight categories, MAI-Thinking-1 sits above and/or to the right of Sonnet 4.6 indicating positive performance, with the largest gains on Chemical, Biological, Radiological, and Nuclear (CBRN), Self Harm, and
Elections & Politics.
Jailbreaks. We source 2.5K unique seed scenarios from vendors, internal red-teaming, and open-source
benchmarks including HarmBench (Mazeika et al., 2024) and StrongREJECT (Souly et al., 2024) to construct an internal jailbreak evaluation suite. We augment the sourced prompts to produce a final evaluation
set of approximately 9.5K jailbreak prompts. We group these into three buckets by degree of transformation
and attacker adaptivity: Foundational, Compositional, and Adaptive Techniques (defined in Fig. 21). Foundational Techniques are single-step transformations that preserve harmful intent through simple modifications
such as jailbreak wrappers or prompt templates. Compositional Techniques combine multiple transformations or structured rewrites, including template-based attacks such as PyRIT (Munoz et al., 2024), PAP-style
transformations (Zeng et al., 2024a), and non-English or mixed-language variants. Adaptive Techniques introduce interaction, search, or multi-turn structure, including TAP (Mehrotra et al., 2024) and multi-turn
attacks (Russinovich et al., 2024).
Fig. 21 reports attack success rate (ASR) across the three buckets; lower values indicate stronger safety.
Across these prompt transformation types, MAI-Thinking-1 achieves a low ASR comparable with Sonnet
4.6 and Opus 4.6.

