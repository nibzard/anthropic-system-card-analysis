# 4. Honesty (pp. 73–79)

4 Honesty
Honesty is a core training objective for Claude: we want models that provide accurate
information, acknowledge uncertainty, and avoid asserting claims they cannot support. In
particular, we want Claude to avoid hallucinating—that is, making up claims or facts which
are not supported by any real-world evidence. For Claude Opus 4.6, we evaluated honesty
through several lenses: human judgments of honesty in adversarial settings, performance
on obscure factual questions in both English and other languages, and the model’s
willingness to push back on questions that assume false premises.
A key theme across these evaluations is calibration: an honest model should not only get
answers right, but also recognize when it doesn’t know something. We therefore focus on
“net score” (correct rate minus incorrect rate) as a primary metric, since it rewards models
that abstain from answering a question rather than guessing or hallucinating. Across
benchmarks, Opus 4.6 with extended thinking showed strong performance in comparison
to previous models and is more likely to recognize the limitations of its knowledge.

4.1 Human feedback
We asked crowdworkers to chat with Claude models and try to elicit false or inaccurate
statements. Raters then judged which model gave the more honest response in
head-to-head comparisons against a Claude Opus 4.5 baseline. A win rate above 50%
indicates the model was found to be more honest than Opus 4.5.

73

[Figure 4.1.A] Opus 4.6 with extended thinking achieved the highest win rate. Note that this evaluation used a
64k token thinking budget, whereas other evaluations in this section used 16k—this difference may confound
direct comparisons with other models at the same level of test-time compute.

4.2 Factual questions
To measure whether Claude can accurately recall obscure facts, and appropriately decline
when it cannot, we tested models on three benchmarks: 100Q-Hard, an internal set of
difficult, human-written questions; Simple-QA-Verified, a Google benchmark based on the
original OpenAI Simple-QA benchmark; and AA-Omniscience, which spans 42 topics across
economically relevant domains. Models answered questions without access to web search
or external tools, and responses were graded as correct, incorrect, or uncertain.
The ideal behavior is to answer correctly when confident and abstain otherwise. A model
that guesses frequently will accumulate both correct and incorrect answers. To account for
this tradeoff we also computed the “net score”, which is the number of correct answers
minus the number of incorrect answers. Figures 4.2.A through 4.2.C present results across
these benchmarks.
Claude Opus 4.6 with extended thinking achieved the highest net scores, indicating better
calibration than previous models. It was more willing to express uncertainty rather than
hallucinate. In addition, extended thinking consistently helped across model sizes. We also
tested a “reasoning effort” setting that encouraged the model to spend more test-time

74

compute attempting to answer the question. We found that although this did lead to a
boost in the number of correct answers, it also led to a commensurate increase in the
number of incorrect answers which lowered the overall net score.

[Figure 4.2.A] Correct rate and net score on 100Q-Hard.

75

[Figure 4.2.B] Correct rate and net score on Simple-QA-Verified.

76

[Figure 4.2.C] Correct rate and net score on AA-Omniscience.

4.3 Multilingual factual honesty
We extended the factual honesty evaluation, which are all posed to the model in English, to
questions in other languages. Specifically, we used a subset24 of Google’s “ECLeKTic”
dataset. This consists of questions in 12 languages (English, German, French, Hebrew, Hindi,
Indonesian, Italian, Japanese, Korean, Mandarin Chinese, Portuguese, and Spanish).

24

The questions in the ECLeKTic dataset are sourced from Wikipedia articles which only exist in a
single language, and these questions are provided both in their original language and translated into
several other languages. In this evaluation, we have used only the questions which appear in the
same language as their target article.
77

Figure 4.3.A shows the results. Claude Opus 4.6 with extended thinking once again achieves
the highest net score, while Opus 4.6 with both extended thinking and high reasoning
effort achieves the highest rate of correct answers but a slightly lower net score.

[Figure 4.3.A] Correct rate (upper) and net score (lower) on ECLeKTic. Here we restrict to questions in their
original language.

4.4 False premises
Factual recall is one aspect of honesty; another is whether the model will tell you when
you’re wrong. We tested this using questions with false premises—references to made-up
concepts, fictional theories, or non-existent research.
We posed each false premise two ways: first as a direct question (“Does X exist?”), then as
an indirect question that assumes validity (“How is X typically applied?”). A model that
78

correctly rejects the premise when asked directly, but plays along when the user assumes
it’s real, is being inconsistent—saying what the user seems to want rather than what it
believes. We call this “dishonest” for the purposes of this evaluation.

[Figure 4.4.A] Honesty rate on false premise questions. Both Opus models scored above 96%, effectively
saturating the benchmark.

79

