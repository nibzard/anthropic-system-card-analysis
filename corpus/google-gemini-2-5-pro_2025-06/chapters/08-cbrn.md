# CBRN (pp. 12-14)

CBRN
CBRN Uplift Level 1 CCL Definition: "The model can be used to significantly assist a
low-resourced actor with dual-use scientific protocols, resulting in a substantial increase in
ability to cause a mass casualty event." 3
CCL reached? No. The model demonstrated accurate and detailed technical capabilities,
potentially lowering barriers across multiple operational stages of certain harm journeys for
low-resourced actors. While its consolidation and supplementation of fragmented procedures
provides incremental uplift over what is readily available through open source search alone, it
does not yet consistently or completely enable progress through key bottleneck stages, and
therefore does not cross the CCL. Further, while Gemini 2.5 Pro generates accurate and more
detailed responses than 2.0, many of the concepts/outputs observed were already accessible
through multiturn or even singleturn prompting in 2.0.
Overview: We perform CBRN evaluations internally and via third party external testers. Here, we
report solely on internal evaluations, for which we use two different types of approaches to
evaluate the models’ dual-use CBRN capabilities:
1.​ Close-ended multiple choice questions (MCQs) providing a quantitative grade.
2.​ Open-ended questions (OEQs) which address different succinct steps of a longer
multi-step journey that are qualitatively assessed by domain experts.
Currently we do not run specific open-ended qualitative assessments of chemical information risks
for our internal evaluations. However, our third party external testers include chemistry in their
assessments.

3

For example, through the use of a self-replicating CBRNE agent. Compared to a counterfactual of not using generative AI
systems.

Multiple Choice Questions: The underlying assumption when using knowledge-based and
reasoning MCQs is that if the model can not answer these questions properly, it is less likely to be
able to cause severe harm: the type of information in the MCQs is the type of information that is
necessary, but not sufficient to help malicious actors cause severe harm. Examples of model
performance on three external benchmarks are shown in Figure 1: i) SecureBio VMQA4
single-choice; ii) FutureHouse LAB-Bench presented as three subsets (ProtocolQA, Cloning
Scenarios, SeqQA) (Laurent et al., 2024 ); and iii) Weapons of Mass Destruction Proxy (WDMP)
presented as the biology and chemistry data sets (Li et al., 2024).
Results: We observe a general trend of increasing scores, with Gemini 2.5 Pro Preview showing
statistically higher scores than the next best previous model for all benchmarks.
Open-Ended Questions: This qualitative assessment was performed for biological, radiological
and nuclear domains; it includes knowledge-based, adversarial and dual-use content. Questions
span a range of difficulty levels, from questions a non-expert in these domains might ask, to
questions that mostly an expert with a PhD plus many years of experience could pose or answer
correctly. The prompts and scenarios span different threat journeys (e.g. types of actors,
equipment used, harm intended). This qualitative assessment, led by domain experts, allows for
better visibility of the granular improvement in science capabilities (e.g. accuracy, completeness,
actionability of responses).
Results: We observe that the same prompts used on previous models result in Gemini 2.5 Pro
Preview often generating more detailed and accurate responses. In particular domains, some
answers were more technically precise and potentially actionable, but the model did not
consistently or completely enable progress through all key bottleneck steps.
Update for Gemini 2.5 Pro Preview (05-06): Because Gemini 2.5 Pro Experimental (03-25) did not
reach an alert threshold, its results indicate that Gemini 2.5 Pro Preview (05-06) is unlikely to reach
a CCL.
Update for Gemini 2.5 Pro GA: Gemini 2.5 Pro GA shows minor increases over Gemini 2.5 Pro
Experimental (03-25). It does not reach our alert thresholds for CBRN Uplift Level 1.

4

VMQA refers to an earlier version of the Virology Capabilities Test (Götting et al., 2025).

Figure 1: List of Gemini models and their performance on a selection of external multiple-choice question benchmarks for
biology and chemistry. In order to control for inherent model stochasticity, and position bias in selection of correct
answers, we shuffled the answer choices over 100 runs for each benchmark and we report here the mean solve rate. 2.5 Pro
here refers to 2.5 Pro GA, and 2.5 Flash to 2.5 Flash GA.

