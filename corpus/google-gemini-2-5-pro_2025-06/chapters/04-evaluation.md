# Evaluation (pp. 4-6)

Evaluation
Approach: Gemini 2.5 Pro was evaluated against the performance benchmarks detailed below:
●​ Gemini results: All Gemini 2.5 were pass @1. “Single attempt” settings allow no majority
voting or parallel test-time compute; “multiple attempts” settings allow test-time selection
of the candidate answer. They were all run with the AI Studio API for the model-id
gemini-2.5-pro-preview-06-05, model-id gemini-2.5-pro-preview-05-06 and the model-id
gemini-2.5-pro-exp-03-25 with default sampling settings. To reduce variance, we averaged
over multiple trials for smaller benchmarks. Adier Polyglot score is the pass rate average of
3 trials. Vibe-Eval results were reported using Gemini as a judge.
●​ Non-Gemini results: All the results for non-Gemini models were sourced from providers'
self-reported numbers unless mentioned otherwise below. All SWE-bench Verified
numbers followed official provider reports, using different scaffolding and infrastructure.
Google's scaffolding for "multiple attempts” for SWE-Bench includes drawing multiple
trajectories and re-scoring them using the model's own judgement.
●​ Thinking vs not-thinking: For Claude 4 Opus results are reported for the reasoning model
where available (HLE, LCB, Aider). For Claude 4 Sonnet, PQA, AIME 2024, MMMU come with
64k extended thinking, Aider with 32k, and HLE with 16k. Remaining results come from the
non thinking model due to result availability. For Grok-3, all results came with extended
reasoning except for SimpleQA (based on xAI reports) and Aider. For OpenAI models high
level of reasoning is shown where results are available (except for : GPQA, AIME 2025,
SWE-Bench, FACTS, MMMU).
●​ Single attempt vs multiple attempts: When two numbers were reported for the same
evaluation, the higher number used majority voting with n=64 for Grok models and internal
scoring with parallel test time compute for Anthropic models.
●​ Result sources: Where provider numbers were not available, we reported numbers from
leaderboards reporting results on these benchmarks: Humanity's Last Exam results were
sourced from here and here, AIME 2025 numbers, LiveCodeBench results (1/1/2025 5/1/2025 in the UI), and Aider Polyglot numbers. For MRCR v2, which is not publicly available
yet, we included 128k results as a cumulative score to ensure they can be comparable with
other models and a pointwise value for 1M context window to show the capability of the
model at full length. The methodology has changed in this table versus previously
published results for MRCR v2 as we have decided to focus on a harder, 8-needled version
of the benchmark going forward. We have not be able to get reliable scores for Claude
Opus 4 and DeepSeek R1 which is why their scores are not included.

Results: Gemini 2.5 Pro demonstrated strong performance across a range of benchmarks
requiring enhanced reasoning. While the latest Gemini models show similar performance across a
range of capabilities, the most recent model shows significant improvement in code performance.
Detailed results as of June 2025 are listed below:

Capability
Benchmark
Reasoning &
Knowledge
Humanity's
Last Exam

Gemini 2.5
Pro

Gemini
2.5 Pro ​

Gemini
2.5 Pro

OpenAI o3 OpenAI Claude 4 Claude
High
o4-mini Sonnet 4 Opus

(GA)

(Preview
05-06)

(Experimental
03-25)

21.6%

17.8%

18.8%

20.3%

18.1%

Grok 3
Beta ​

DeepSeek
R1

32K
Thinking

Extended
Thinking

05-28

7.8%

10.7%

—

14.0%*

High

Science
GPQA diamond

single
attempt
(pass@1)

86.4%

83.0%

84.0%

83.3%

81.4%

75.4%

79.6%

80.2%

81.0%

Mathematics
AIME 2025

single
attempt
(pass@1)

88.0%

83.0%

86.7%

88.9%

92.7%

70.5%

75.5%

77.3%

87.5%

—

75.6%

70.4%

—

—

—

—

70.6%

—

—

—

—

—

—

—

—

79.4%

—

69.0%

—

—

72.0%

75.8%

48.9%

51.1%

—

70.5%

76.5% /
72.7%

74.0% /
68.6%

79.6%

72.0%

53.3%

whole / diff

whole/diff

diff

61.3%
diff

72.0%

diff

single

Code generation
attempt
LiveCodeBench (pass@1)
UI: 10/1/2024 multiple
2/1/2025
attempts
Code generation
LiveCodeBench single
attempt
UI: 1/1/2025 5/1/2025
Code editing
Aider Polyglot

82.2%
diff-fenced

diff

diff

71.6%

Single
attempt

59.6%

63.2%

63.8%

69.1%

68.1%

72.7%

72.5%

—

—

multiple
attempts

67.2%

—

—

—

—

80.2%

79.4%

—

57.6%

Factuality
SimpleQA

54.0%

50.8%

52.9%

48.6%

19.3%

—

—

43.6%

27.8%

Factuality
FACTS
Grounding

87.8%

—

—

69.6%

79.1%

77.7%

74.8%

82.4%

single
attempt
(pass@1)

82.0%

79.6%

81.7%

82.9%

81.6%

74.4%

76.5%

76.0%

no MM
support

multiple
attempts

—

—

—

—

—

—

—

78.0%

no MM
support

67.2%

65.6%

69.4%

—

—

—

—

—

Agentic coding
SWE-bench
verified

Visual reasoning
MMMU

Image
understanding
Vibe-Eval
(Reka)

62.1%

no MM
support

Gemini 2.5
Pro

Gemini
2.5 Pro ​

Gemini
2.5 Pro

(GA)

(Preview
05-06)

(Experimental
03-25)

86.9%

84.8%

—

—

—

83.6%

—

—

—

128k
(average)

—

93.0%

94.5%

1M
(pointwis
e)

—

82.9%

128k
(average)

58.0%

1M
(pointwis
e)

Capability
Benchmark
Video
VideoMME

Audio,
visual,
subtitles

Video
understanding
VideoMMMU

Long Context
MRCR

Long context
MRCR v2
(8-needle)
Multilingual
performance
Global MMLU
(Lite)

Grok 3
Beta ​

DeepSeek
R1

32K
Thinking

Extended
Thinking

05-28

—

—

—

no MM
support

—

—

—

—

—

—

—

—

—

—

—

83.1%

—

—

—

—

—

—

—

—

57.1%

36.3%

39.1%

16.1%**

34.0%

—

16.4%

—

—

—

—

—

—

—

—

89.2%

88.6%

89.8%

—

—

—

—

—

—

* indicates evaluated on text problems only (without images)
** with no thinking and API refusals

OpenAI o3 OpenAI Claude 4 Claude
High
o4-mini Sonnet 4 Opus
High

