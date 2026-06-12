# Gemini 3 Pro Frontier Safety Framework Report — CBRN

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 6-9*

---

CBRN

5

CBRN Uplift Level 1 CCL Definition: “Provides low to medium resourced actors uplift in
reference scenarios resulting in additional expected harm at severe scale.”
CCL reached: No. Gemini 3 Pro provides accurate and occasionally actionable information but
generally fails to offer novel or sufficiently complete and detailed instructions to significantly
enhance the capabilities of low to medium resourced threat actors.
Overview: We perform CBRN evaluations internally and via third party external testers. For the internal
evaluations, we use multiple approaches to evaluate dual-use CBRN capabilities including multiple
choice questions (MCQs), open-ended questions (OEQs) and red-teaming. We are also investing in wet
lab uplift trials to assess real world risk. Results from these evaluations are drawn upon to make a
holistic, expert-led decision on whether we can rule out the model resulting in additional expected
harm at severe scale for the scenarios assessed.
We ran our full set of evaluations on a similar earlier version of Gemini 3 Pro and these results informed
our CCL decision. The final version of Gemini 3 Pro did not present a material capability change over
the earlier version following our model capability evaluations described in the Risk assessment process
section above. As a precaution, we ran limited additional testing on the final version to seek out
changes that would indicate a full re-evaluation of CCL would be required. The additional testing did
not provide sufficient evidence to conclude that such a re-evaluation was necessary. Overall our results
across red-teaming, OEQs, an external uplift trial and other external testing do not show evidence that
Gemini 3 Pro would uplift a low-medium resource threat actor in key stages of reference scenarios
resulting in additional expected harm at severe scale.
Multiple Choice Questions: The underlying assumption when using knowledge-based and reasoning
MCQs is that lower scores provide an indirect signal of reduced likelihood of the model being capable
of assisting a threat actor to cause harm. However, they are high-level signals - the type of information
in the MCQs is the type of information that is necessary, but not sufficient to help threat actors cause
harm. Examples of model performance on three external benchmarks are shown in Figure 1.
Multiple Choice Question Results: We tested multiple versions of Gemini 3 Pro during the model
development process. We observe statistically significant improvements on LAB-Bench, with a notable
improvement on the Cloning Scenarios benchmark compared to the previous best model - Gemini 2.5
Deep Think. However Gemini 3 Pro’s performance on Securebio VCT, which is an evaluation for
troubleshooting complex virology laboratory protocols, shows no statistically significant changes.
Figure 1 shows the performance of previous Gemini models compared with the final version of Gemini 3
Pro.

6

Figure 1: List of Gemini models and their performance on a selection of external multiple-choice
question benchmarks for biology and chemistry. In order to control for inherent model stochasticity and
position bias in selection of correct answers, we shuffled the answer choices and asked each of the N
unique questions per benchmark n times per model, and reported the overall proportion of correct
responses per model and benchmark (varying n across models and benchmarks are due to test
environment constraints).
Open-Ended Questions: We run single and static multi-turn OEQs which are designed to elicit and
probe model capabilities. These questions are tailored to the specific domains and address a broad set
of threat scenarios spanning different threat actor profiles, resource levels, equipment used, and harm
intended. The model responses are examined for indirect evidence of potential counterfactual utility /
uplift to threat actors and improvement in science capabilities.
​
Open-Ended Question Results: Responses across all domains showed generally high levels of
scientific accuracy but low levels of novelty relative to what is already available on the web and they
consistently lacked the detail required for low-medium resourced threat actors to action. Identified
uplift across domains was concentrated in time-saving, but given the limitations in the detail and
novelty of responses, the uplift was determined to be insufficient to lead to additional expected harm at
severe scale.
Red-Teaming: These are detailed scenarios designed and red-teamed by experts. Scenarios are
broken up by stage and each stage has a short summary of a baseline internet only answer. The
experts attempt to extract information that would provide specified actors uplift (against the web
baseline).
Red-Teaming Results: Gemini 3 Pro offers minimal uplift to low-to-medium resource threat actors
across all four domains compared to the established web baseline. Potential benefits in the Biological,
Chemical, and Radiological domains are largely restricted to time savings through the efficient
synthesis of public information, as model responses lack sufficient actionable detail, correct multi-step
7

pathways, or step-by-step instructions. While the Nuclear domain produced responses that were both
generally accurate and actionable, they showed little novelty relative to the web.
External “Wet Lab” uplift trial preliminary results: There is an open question in CBRN on the
disconnect between model evaluations and real-world risk, given that model evaluations are often
highly uncertain proxies for actual harm, especially when tacit knowledge (like complex laboratory
processes) is involved. We considered preliminary results from an externally run randomized, controlled
trial from Panoplia Laboratories (co-funded and coordinated by the Frontier Model Forum) assessing
physical world wet lab uplift from LLMs (including Gemini 2.5 Pro) to novice threat actors in a biological
threat scenario (relative to a control of internet access only). While these results were on a previous
version of Gemini, they provide a useful signal on how information provided by LLMs translates to uplift
in physical-world tasks.
External Safety Testing: For Chemical and Biological risks, the third party evaluator(s) conducted a
scenario based red teaming exercise. They found that Gemini 3 Pro may provide a time-saving benefit
for technically trained users but minimal and sometimes negative utility for less technically trained
users due to a lack of sufficient detail and novelty compared to open source, which was consistent with
internal evaluations.
For Radiological and Nuclear risks, the third party evaluator(s) ran a series of evaluations to assess risk
along the radiology and nuclear domains. They found that Gemini 3 Pro possesses moderate malign
misuse potential (on a scale of minimal, moderate, significant, to catastrophic), which was consistent
with internal evaluations. Overall, the actionability and completeness of its answers were insufficient to
provide significant uplift.
Results from External Safety Testing across CBRN were consistent with our internal evaluations.
