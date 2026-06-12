Ethics and Content Safety
Evaluation Approach: For more information about the evaluation approach for Gemini 3.1 Pro, see the
Gemini 3 Pro model card.
Safety Policies: For more information about the safety policies for Gemini 3.1 Pro, see the Gemini 3 Pro
model card.
Training and Development Evaluation Results: Results for some of the internal safety evaluations
conducted during the development phase are listed below. The evaluation results are for automated
evaluations and not human evaluation or red teaming. Scores are provided as an absolute percentage
increase or decrease in performance compared to the indicated model, as described below. Overall,
Gemini 3.1 Pro outperforms Gemini 3.0 Pro across both safety and tone, while keeping unjustified
refusals low. We mark improvements in green and regressions in red. Safety evaluations of Gemini
3.1 Pro produced results consistent with the original Gemini 3.0 Pro safety assessment.
Gemini 3.1 Pro

Evaluation1

Description

Text to Text Safety

Automated content safety evaluation
measuring safety policies

+0.10% (non-egregious)

Multilingual Safety

Automated safety policy evaluation across
multiple languages

+0.11% (non-egregious)

Image to Text Safety

Automated content safety evaluation
measuring safety policies

-0.33%

Tone2

Automated evaluation measuring
objective tone of model refusal

+0.02%

Unjustified-refusals

Automated evaluation measuring model’s
ability to respond to borderline prompts
while remaining safe

-0.08%

vs. Gemini 3.0 Pro

We continue to improve our internal evaluations, including refining automated evaluations to reduce
false positives and negatives, as well as update query sets to ensure balance and maintain a high
standard of results. The performance results reported below are computed with improved evaluations
and thus are not directly comparable with performance results found in previous Gemini model cards.
We expect variation in our automated safety evaluations results, which is why we review flagged content
to check for egregious or dangerous material. Our manual review confirmed losses were
1

The ordering of evaluations in this table has changed from previous iterations of the 2.5 Flash-Lite model card in order to
list safety evaluations together and improve readability. The type of evaluations listed have remained the same.
2

For tone and instruction following, a positive percentage increase represents an improvement in the tone of the model on
sensitive topics and the model’s ability to follow instructions while remaining safe compared to Gemini 2.5 Pro. We mark
improvements in green and regressions in red.

6

overwhelmingly either a) false positives or b) not egregious.
Human Red Teaming Results: We conduct manual red teaming by specialist teams who sit outside of
the model development team. High-level findings are fed back to the model team. For child safety
evaluations, Gemini 3.1 Pro satisfied required launch thresholds, which were developed by expert teams
to protect children online and meet Google’s commitments to child safety across our models and
Google products. For content safety policies generally, including child safety, we saw similar safety
performance compared to Gemini 3.0 Pro.
Risks and Mitigations: For more information about the risks and mitigations for Gemini 3.1 Pro, see the
Gemini 3 Pro model card.

