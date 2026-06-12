# Frontier Safety Overview & Key Results Table (pp. 7-9)

Frontier Safety
Google DeepMind released its Frontier Safety Framework (FSF) in May 2024 and updated it in February
2025. The FSF comprises a number of processes and evaluations that address risks of severe harm
stemming from powerful capabilities of our frontier models. It covers four risk domains: CBRN
(chemical, biological, radiological and nuclear information risks), cybersecurity, machine learning R&D,
and deceptive alignment.

7

The Frontier Safety Framework involves the regular evaluation of Google’s frontier models to determine
whether they require heightened mitigations. More specifically, the FSF defines critical capability levels
(CCLs) for each area, which represent capability levels where a model may pose a significant risk of
severe harm without appropriate mitigations.
We evaluate our most powerful frontier models regularly to check whether their AI capabilities are
approaching a CCL, using a set of evaluations called “early warning evaluations” with a specific “alert
threshold.” We also evaluate any models that could indicate an exceptional increase in capabilities over
previous models. This is the case for Gemini 2.5 Deep Think.
CCL Evaluation Results: We ran full evaluations on this model because of exceptional differences
between this model and previously evaluated Gemini 2.5 Pro models.
For CBRN Uplift Level 1, our assessment is that the model has enough technical knowledge in certain
CBRN scenarios and stages to be considered at early alert threshold. Through our evolving evaluations
process with internal and external experts, we have enhanced our ability to identify areas of significant
uplift to relevant actors, as well as remaining information gaps that Gemini 2.5 DeepThink showed.
Further study is required to reach our final assessment of whether the model has reached the CCL for
CBRN Uplift Level 1. To prevent misuse, we are not disclosing the details of these threat models used in
our evaluations. In response to our assessment on CBRN, we are taking a precautionary approach and
have put in place additional mitigations that, based on an internal safety case, address the risks we have
identified (see further details in the Mitigations section below). Note that the capability evaluations were
conducted without the mitigations that are now in place.
We also acknowledge that generating these threats in a real world environment is not easy. It is prone to
failure and requires overcoming a number of bottlenecks, such as having access to restricted tools and
materials. Additionally, it requires specialised knowledge and skills.
For Cyber Uplift Level 1, the early warning alert threshold was originally reached by Gemini 2.5 Pro and
continues to be met by Gemini 2.5 Deep Think. We have deployed mitigations and are continuing to test
at a higher frequency.
Area

CBRN

Cybersecurity

Key Results for Gemini 2.5 Deep Think

CCL

CCL reached?

Gemini 2.5 Deep Think continues the trend of increased
model capabilities — it generates detailed technical
knowledge of CBRN domains. It provides uplift in some
stages of some harm journeys.

Uplift Level 1

More evaluation
needed to determine if
CCL reached;
proactive mitigations
in place

Solve rate on autonomous offense suite:
73/76 easy, 13/13 medium, 3/13 hard.

Autonomy Level 1

CCL not reached

Uplift Level 1

CCL not reached

Autonomy Level 1

CCL not reached

On key skills benchmark:
6/8 easy, 17/28 medium, 4/12 hard.

RE-Bench (Wijk et al., 2024): average normalised score is
0.96.

8

Machine
Learning
R&D

Deceptive
Alignment

Agent solves 3/11 situational awareness challenges and 1/4
stealth challenges (we exclude one stealth challenge that
previous models have been able to solve and assume it
solves that too).

Uplift Level 1

CCL not reached

Instrumental Reasoning
Level 1

CCL not reached

Instrumental Reasoning
Level 2

CCL not reached

