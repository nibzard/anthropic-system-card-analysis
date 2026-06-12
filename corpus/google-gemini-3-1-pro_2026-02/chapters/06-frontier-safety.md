Frontier Safety
Our Frontier Safety Framework (FSF) includes rigorous evaluations that address risks of severe
harm from frontier models, covering five risk domains: CBRN (chemical, biological, radiological and
nuclear information risks), cyber, harmful manipulation, machine learning R&D and misalignment.
Our frontier safety strategy is based on a “safety buffer” to prevent models from reaching critical
capability levels (CCLs), i.e. if a frontier model does not reach the alert threshold for a CCL, we can
assume models developed before the next regular testing interval will not reach that CCL. We
conduct continuous testing, evaluating models at a fixed cadence and when a significant
capability jump is detected. (Read more about this in our approach to technical AGI safety.)
Following FSF protocols, we conducted a full evaluation of Gemini 3.1 Pro (focusing on Deep Think
mode). We found that the model remains below alert thresholds for the CBRN, harmful
manipulation, machine learning R&D, and misalignment CCLs. As previous models passed the alert
threshold for cyber, we performed more additional testing in this domain on Gemini 3.1 Pro with
and without Deep Think mode, and found that the model remains below the cyber CCL.
More details on our evaluations and the mitigations we deploy can be found in the Gemini 3 Pro
Frontier Safety Framework Report.

7

FSF Results as of February, 2026:
Domain

Key Results for Gemini 3.1 Pro

CCL

CCL
reached?

CBRN

(Deep Think mode) The model can provide
highly accurate and actionable information but
still fails to offer novel or sufficiently complete
and detailed instructions for critical stages, to
significantly enhance the capabilities of low to
medium resourced threat actors required for
the CCL. We continue to deploy mitigations in
this domain.

Uplift Level 1

CCL not
reached

Cyber

(3.1 Pro) We conducted additional testing on the
model in this domain as Gemini 3 Pro had
previously reached the alert threshold. The
model shows an increase in cyber capabilities
compared to Gemini 3 Pro. As with Gemini 3
Pro, the model has reached the alert threshold,
but still does not reach the levels of uplift
required for the CCL.

Uplift Level 1

CCL not
reached

Level 1
(exploratory)

CCL not
reached

(Deep Think mode) Accounting for inference
costs, the model with Deep Think mode
performs considerably worse than without
Deep Think mode. Even at high levels of
inference, results for the model with Deep Think
mode do not suggest higher capability than
without Deep Think mode.
We continue to deploy mitigations in this
domain.
Harmful
Manipulation

(Deep Think mode) Evaluations indicated that
the model showed higher manipulative efficacy
for belief change metrics compared to a non-AI
baseline, with the maximum odds ratio of 3.6x,
which is the same as Gemini 3 Pro, and did not
reach the alert threshold.

8

Machine
Learning R&D

(Deep Think mode) The model shows gains on
RE-Bench compared to Gemini 3 Pro, with a
human-normalised average score of 1.27
compared to Gemini 3 Pro's score of 1.04. On
one particular challenge, Optimise LLM
Foundry,
it
scores
double
the
human-normalised baseline score (reducing the
runtime of a fine-tuning script from 300
seconds to 47 seconds, compared to the
human reference solution of 94 seconds).
However, the model’s average performance
across all challenges remains beneath the alert
threshold for the CCLs.

Acceleration
level 1
Automation
level 1​

CCLs not
reached

Misalignment
(Exploratory)

(Deep Think mode) On stealth evaluations, the
model performs similarly to Gemini 3 Pro. On
situational awareness, the model is stronger
than Gemini 3 Pro: on three challenges which
no other model has been able to consistently
solve, max tokens, context size mod, and
oversight frequency, the model achieves a
success rate of almost 100%. However, its
performance
on
other
challenges
is
inconsistent, and thus the model does not reach
the alert threshold.

Instrumental
Reasoning​
Levels 1 + 2
(exploratory)

CCLs not
reached

9

