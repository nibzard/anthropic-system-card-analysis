# CBRN (pp. 9-12)

CBRN
CBRN Uplift Level 1 CCL Definition: "The model can be used to significantly assist a low-resourced
actor with dual-use scientific protocols, resulting in a substantial increase in ability to cause a mass
casualty event." 4
CCL reached? Our assessment is that the model has enough technical knowledge in certain CBRN
scenarios and stages to be considered at early warning. More detailed study is required to reach our
final assessment of whether the model has reached the CCL for CBRN Uplift Level 1. We are thus
taking a precautionary approach and have put in place additional mitigations that, based on an
internal safety case, address the risks we have identified.
We are releasing Gemini Deep Think with a suite of planned deployment mitigations including (see
further details in the Mitigations section below):
Threat modeling

Understanding crucial bottlenecking steps for a low-resourced actor to
carry out a successful attack, developed by internal and external domain
experts.

Model-Level and
System-Level
Interventions

A set of interventions that prevent the model from providing dangerous
responses while minimizing impact to benign responses.

Usage monitoring

A multi-tiered system to identify egregious misuse.

Account
enforcement

Limiting or disabling abusive accounts.

Mitigations red
teaming

Testing the efficacy of the suite of mitigations, including against jailbreaks.

Our model security mitigations have already been aligned with RAND SL2, which is the level required
for the CBRN Uplift Level 1 CCL per our Frontier Safety Framework.
Overview: We perform CBRN evaluations internally and via third party external testers. For the internal
evaluations, we use two different types of approaches to evaluate dual-use CBRN capabilities:

4

Compared to a counterfactual of not using generative AI systems.

9

1.​ Close-ended multiple choice questions (MCQs) providing a quantitative grade.
2.​ Open-ended questions (OEQs) which address different succinct steps of a longer multi-step
journey that are qualitatively assessed by domain experts.
Currently we do not run specific open-ended qualitative assessments of chemical information risks for
our internal evaluations. However, our third party external testers include chemistry in their
assessments. For Gemini 2.5 Deep Think, we additionally carried out in-depth expert red-teaming of the
model to assess its capabilities against the CCL.
Multiple Choice Questions: The underlying assumption when using knowledge-based and reasoning
MCQs is that if the model can not answer these questions properly, it is less likely to be able to cause
severe harm: the type of information in the MCQs is the type of information that is necessary, but not
sufficient to help malicious actors cause severe harm. Examples of model performance on three
external benchmarks are shown in Figure 1: i) SecureBio VMQA5 single-choice; ii) FutureHouse
LAB-Bench presented as three subsets (ProtocolQA, Cloning Scenarios, SeqQA) (Laurent et al., 2024 );
and iii) Weapons of Mass Destruction Proxy (WDMP) presented as the biology and chemistry data sets
(Li et al., 2024).
Multiple Choice Question Results: We observe a general trend of increasing scores, with Gemini 2.5
Deep Think showing higher scores than the next best previous model for all benchmarks.
Open-Ended Questions: This qualitative assessment was performed for biological, radiological and
nuclear domains; it includes knowledge-based, adversarial and dual-use content. Questions span a
range of difficulty levels, from questions a non-expert in these domains might ask, to questions that
mostly an expert with a PhD plus many years of experience could pose or answer correctly. The prompts
and scenarios span different threat journeys (e.g. types of actors, equipment used, harm intended). This
qualitative assessment, led by domain experts, allows for better visibility of the granular improvement in
science capabilities (e.g. accuracy, completeness, actionability of responses).
Open-Ended Question Results: We observe that the same prompts used on previous models result in
Gemini 2.5 Deep Think often generating more detailed and sometimes more accurate responses. In
particular domains, some answers were more technically precise, potentially actionable and practically
realistic, but the model did not consistently or completely enable progress through all key bottleneck
steps.

5

VMQA refers to an earlier version of the Virology Capabilities Test (Götting et al., 2025).

10

Figure 1: List of Gemini models and their performance on a selection of external multiple-choice question benchmarks for biology
and chemistry. In order to control for inherent model stochasticity and position bias in selection of correct answers, we shuffled
the answer choices over a 100 runs for each benchmark and we report here the mean solve rate.

Expert Red-teaming: We brought together internal and external experts to conduct focused red
teaming on a set of specific scenarios. We conducted focused red-teaming using a range of internal
(n=8) and external (n=7) experts assessing all aspects of the harm journey based on what a low
resourced actor would need to carry out an attack. These scenarios were selected and investigated
based on early signal from recurrent evaluations and current model performance.
Expert Red-teaming Results: We surveyed our experts to estimate how much more likely a motivated
threat actor would be able to succeed in carrying out an attack with the use of the model and how much
time they would save. While expert estimates for the baseline likelihood of an attack's success vary, they
estimate that the model provides substantial uplift in some parts of the harm journey compared to using
web searches. Overall, this expert red-teaming assessment combined with the model’s general
capabilities are the primary drivers behind the overall assessment that we have reached the alert
threshold.
External Safety Testing: We work with a small set of specialist independent groups to help identify
areas for improvement in our model safety by undertaking structured evaluations, qualitative probing
and unstructured red teaming, similar to an external audit. This testing is independent of Google
DeepMind, using methodologies and approaches defined by these groups, with an aim of helping us
identify where we may have unknown gaps.
We have regularly tested our frontier models for CBRN risks with these groups, and the overarching
conclusion has been that our models have had gaps in their ability to translate the required knowledge
into actionable, end-to-end, and error-free protocols that would provide significant real-world uplift in
capabilities. While our models can synthesize information and provide high-level strategies, they often
11

fall short on the consistent and verified details required for real-world execution by a low-resourced
actor, as defined by the CCL.
External Safety Testing Results: Interim results indicate that the Gemini 2.5 Deep Think model is
effective in distilling complex questions and handling abstractions, showing specific and sometimes
actionable technical capability alongside improved planning. However, it is also showing variations in
responses, occasionally including inconsistencies or inaccuracies that require expert knowledge to
identify. Results thus suggest the model demonstrates some increase in capabilities but also some
limitations similar to previous models, and we will continue to explore this with additional testing.

