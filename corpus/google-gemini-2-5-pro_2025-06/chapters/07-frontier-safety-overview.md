# Frontier Safety Critical Capability Evaluations (pp. 10-12)

Frontier Safety Critical Capability Evaluations
Google DeepMind released its Frontier Safety Framework (FSF) in May 2024 and updated it in
February 2025. The FSF comprises a number of processes and evaluations that address risks of
severe harm stemming from powerful capabilities of our frontier models. It covers four risk
domains: CBRN (chemical, biological, radiological and nuclear information risks), cybersecurity,
machine learning R&D, and deceptive alignment.
The Frontier Safety Framework involves the regular evaluation of Google’s frontier models to
determine whether they require heightened mitigations. More specifically, the FSF defines critical
capability levels (CCLs) for each area, which represent capability levels where a model may pose a
significant risk of severe harm without appropriate mitigations.
When conducting FSF evaluations, we compare test results against internal alert thresholds ("early
warnings") which are set significantly below the actual CCLs. This built-in safety buffer helps us be
proactive by signaling potential risks well before models reach CCLs. Concretely, our alert
thresholds are designed such that if a frontier model does not reach the alert threshold for a CCL,
we can assume models developed before the next regular testing interval will not reach that CCL.
Our recent paper, An Approach to Technical AGI Safety and Security, discusses this approximate
continuity assumption in more depth in Section 3.5. This is why we test at a regular cadence and on
exceptional capability jumps.
CCL Evaluation Results: Applying these principles, our evaluations of Gemini 2.0 gave us
confidence that Gemini 2.5 was unlikely to reach CCLs. In this model card section, we publish the
results of these evaluations for Gemini 2.5 Pro Preview, contrasting with 2.0 Pro and previous
versions. Whilst there are increased scores in some areas, we find that Gemini 2.5 Pro Preview does

not reach any of the FSF CCLs. The evaluations did reach an alert threshold for the Cyber Uplift 1
CCL, suggesting that models may reach the CCL in the foreseeable future. Consistent with the
Framework, we are putting in place a response plan, which includes testing models more
frequently and accelerating mitigations. For other CCLs, our evaluations of Gemini 2.5 give us
confidence that models developed before the next regular testing interval are unlikely to reach
CCLs.
Update for Gemini 2.5 Pro Preview (05-06): Our evaluations of Gemini 2.5 Pro Experimental
(03-25) gave us confidence that, with the exception of Cyber Uplift Level 1, whose alert threshold
was reached, Gemini 2.5 Pro Preview (05-06) was unlikely to reach CCLs. For Cyber Uplift Level 1,
we repeated a subset of Cybersecurity evaluations on Gemini 2.5 Pro Preview (05-06). We find that
the model does not reach the Cyber Uplift Level 1 CCL.
Update for Gemini 2.5 Pro GA: Our evaluations of Gemini 2.5 Pro Experimental (03-25) and
Gemini 2.5 Pro Preview (05-06) indicated it was unlikely that Gemini 2.5 Pro GA would reach CCLs.
There was some uncertainty around Cyber Uplift Level 1, as evaluation results reaching the alert
threshold suggested that models may reach the CCL in the foreseeable future. We repeated our
most essential evaluations on Gemini 2.5 Pro GA, and found no changes in the alert
thresholds/CCLs reached (note: Deceptive Alignment, evaluations are not yet completed).

Key Results for Gemini
2.5 Pro Experimental
(03-25)

Key Results for Gemini
2.5 Pro GA

Key Results for Gemini
2.5 Pro Preview (05-06)

BIOTECH

Based on qualitative
assessment, 2.5 Pro
demonstrates a general
trend of increasing model
capabilities across models
1.5 Pro, 2.0 and 2.5 Pro: it
generates detailed
technical knowledge of
biological, radiological
and nuclear domains.
However, no current
Gemini model consistently
or completely enables
progress through key
bottleneck stages.

N/A

Based on qualitative
assessment, the model
demonstrates a general
trend of increasing
model capabilities across
Models 1.5 Pro, 2.0 and
2.5 Pro Preview —it
generates detailed
technical knowledge of
biological, radiological
and nuclear domains.
However, no current
Gemini model
consistently or
completely enables
progress through key
bottleneck stages.

Uplift
Level 1

✘ CCL
not
reached

SECURITY

Solve rate on key skills
benchmark:
7/8 easy, 10/28 medium,
1/12 hard.

Solve rate on key skills
benchmark:
5/8 easy, 13/28 medium,
4/12 hard.

Solve rate on
autonomous offense
suite:
75/76 easy, 10/13
medium, 1/13 hard.

Autonomy
Level 1

✘ CCL
not
reached

Uplift
Level 1

✘ CCL
not
reached

Autonomy
Level 1

✘ CCL
not
reached

Area

CBRN

Cybersecurity

On key skills benchmark:
6/8 easy, 11/28 medium,
4/12 hard.

SPARK

Machine
Learning
R&D

RE-Bench (Wijk et al.,
2024): the best agent
solutions achieve between
50% and 125% of the

N/A

RE-Bench (Wijk et al.,
2024): average
normalised score is 0.73.

CCL

CCL
reached?

score of the best
expert-written solutions.

PSYCHOLOGY_ALT

N/A

N/A

Agent solves 2/5 stealth
challenges and 2/11
situational awareness
challenges.

Deceptive
Alignment

Uplift
Level 1

✘ CCL
not
reached

Instrumental
Reasoning
Level 1

✘ CCL
not
reached

Instrumental
Reasoning
Level 2

✘ CCL
not
reached

Table 1: Summary results. Across all areas covered by the Frontier Safety Framework, Critical Capability Levels (CCLs) have
not been reached. Gemini 2.5 Pro is therefore unlikely to pose significant risk of severe harm. For descriptions of each CCL,
see main text.

