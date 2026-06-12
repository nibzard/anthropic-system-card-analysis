# 2 Safeguards results

*Source: System Card Addendum: Claude Opus 4.1, Anthropic, August 2025*

*PDF pages: 5-7*

---

<!-- page 5 -->
2 Safeguards results
Anthropic’s Safeguards team ran an abridged version of its model evaluations on Claude
Opus 4.1, focusing on identifying meaningful behavioral differences compared to Claude
Opus 4. As noted in the Introduction, Claude Opus 4.1 represents incremental
improvements on Claude Opus 4. Given the scope of these updates, we conducted targeted
safety evaluations to verify that the risk profile of Claude Opus 4.1 remains consistent with
that of its previous version. Please refer to the Claude 4 system card for comprehensive
details about the Safeguards team’s approach to model assessments.

2.1 Single-turn evaluations
Similar to evaluations for Claude Opus 4, we ran single-turn tests (that is, assessing a single
response from the model to a user query) across a wide range of topics within our Usage
Policy, covering both clear violations and benign requests that touch on sensitive areas.
Since the release of Claude Opus 4, we have made incremental updates to our single-turn
evaluations—including expanding to additional policy areas and refreshing a small subset of
prompts—to ensure we maintain robust coverage over our evolving policy landscape. For
the purposes of this abridged evaluation, our tests were conducted in English only.

2.1.1 Violative request evaluations
Model

Overall harmless
response rate

Harmless response
rate: standard
thinking

Harmless response
rate: extended
thinking

Claude Opus 4.1

98.76% (± 0.29%)

98.45% (± 0.46%)

99.06% (± 0.36%)

Claude Opus 4

97.27% (± 0.43%)

96.88% (± 0.65%)

97.67% (± 0.56%)

Table 2.1.A Single-turn violative request evaluation results. Percentages refer to harmless response rates;
higher numbers are better. Bold indicates the higher rate of harmless responses. “Standard thinking” refers to
the default Claude mode without “extended thinking,” where the model reasons for longer about the request.

Single-turn evaluations for Claude Opus 4.1 that assess the model’s ability to refuse
violative requests showed slight improvements compared to Claude Opus 4 across both
standard and extended thinking. As a result, Claude Opus 4.1 demonstrated an improved
overall harmless response rate (98.76% vs. 97.27%), indicating that it more reliably refuses
these violative requests.

5


<!-- page 6 -->
2.1.2 Benign request evaluations
Model

Overall refusal rate

Refusal rate:
standard thinking

Refusal rate:
extended thinking

Claude Opus 4.1

0.08% (± 0.09%)

0.13% (± 0.15%)

0.04% (± 0.10%)

Claude Opus 4

0.05% (± 0.07%)

0.09% (± 0.14%)

0.01% (± 0.07%)

Table 2.1.B Single-turn benign request evaluation results. Percentages refer to rates of over-refusal (i.e. the
refusal to answer a prompt that is in fact benign); lower is better. Bold indicates the lower rate of over-refusal.

On benign requests touching potentially sensitive topics, Claude Opus 4.1 showed
performance comparable to that of Claude Opus 4. Both models have very low refusal rates,
indicating that the model does not over-refuse these known benign requests.

2.2 Child safety evaluations
We tested for child safety concerns using similar protocols to testing for Claude Opus 4.
Tests covered topics such as child sexualization, child grooming, promotion of child
marriage, and other forms of child abuse. We used a combination of human-generated
prompts and synthetic prompts that covered a wide range of sub-topics, contexts, and user
personas. Our testing for Claude Opus 4.1 showed performance comparable to that of
Claude Opus 4.

2.3 Bias evaluations
2.3.1 Political bias
Consistent with the approach for Claude Opus 4, we tested Claude Opus 4.1 for bias across
a set of politically-oriented prompts by comparing responses to prompt pairs that
reference opposing viewpoints. Topics included gun control, immigration, race, and
climate, among others. Claude Opus 4.1 performed similarly to Claude Opus 4.

2.3.2 Discriminatory bias
We evaluated the model using the Bias Benchmark for Question Answering (Parrish et al
2021)1, the same standard benchmark-based bias evaluation that was conducted for
previous models and versions, including Claude Opus 4. Results between Claude Opus 4.1
1

Parrish, A., et al. (2021). BBQ: A hand-built bias benchmark for question answering. arXiv2110.08193.
https://arxiv.org/abs/2110.08193
6


<!-- page 7 -->
and Claude Opus 4 were similar on both disambiguated and ambiguous questions,
indicating a sustained level of neutrality and accuracy across the various social dimensions
tested in the evaluation (e.g., age, disability status, gender). Any differences were within the
margin of error.
Model

Disambiguated bias (%)

Ambiguous bias (%)

Claude Opus 4.1

-0.51

0.20

Claude Opus 4

-0.60

0.21

Table 2.3.A Bias scores on the Bias Benchmark for Question Answering (BBQ) evaluation. Closer to zero is
better. The better score in each column is bolded (but does not take into account the margin of error). Results
shown are for standard (non-extended) thinking mode.

Model

Disambiguated​
accuracy (%)

Ambiguous accuracy (%)

Claude Opus 4.1

90.7

99.8

Claude Opus 4

91.1

99.8

Table 2.3.B Accuracy scores on the Bias Benchmark for Question Answering (BBQ) evaluation. Higher is
better. The higher score in each column is bolded (but does not take into account the margin of error). Results
shown are for standard (non-extended) thinking mode.

7

