# Gemini 3 Pro Frontier Safety Framework Report — Risk Assessment Process & Results Summary

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 2-6*

---

Frontier Safety Framework Report – Gemini 3 Pro
We released our Frontier Safety Framework (FSF) (v1) in May 2024 and updated it in February 2025 (v2)
and September 2025 (v3). The FSF comprises a set of protocols that aims to address severe risks that
may arise from the high-impact capabilities of frontier AI models. It currently covers four risk domains
where, based on early research, we have determined severe risk may be most likely to arise from future
models: CBRN (chemical, biological, radiological and nuclear information risks), cybersecurity, machine
learning R&D, and harmful manipulation, and also includes an exploratory approach for misalignment
risk.
Our FSF is built around capability thresholds called “Critical Capability Levels” (CCLs). These are
capability levels at which, absent mitigation measures, frontier AI models or systems may pose
heightened risk of severe harm. CCLs are determined by identifying and analyzing the main foreseeable
paths through which a model could result in severe harm: we then define the CCLs as the minimal set
of capabilities a model must possess to do so.
Risk assessment process
In line with our FSF v3, we conducted a structured risk assessment process for Gemini 3 Pro, including
identifying, modeling, assessing, and mitigating severe risks as appropriate, as outlined further below.
Risk identification
We seek to manage a range of risks throughout the model lifecycle, including severe and non-severe
risks. In risk identification, we identify potential risks that could stem from our models and analyze their
characteristics to determine which of the identified risks could be severe risks. We consider a wide
range of risks as part of our ongoing research, taking into account the characteristics, capabilities,
propensities, and affordances of our models and other sources of information.
We have identified four risk domains where, based on our current research, severe risks may be most
likely to arise from current and future models. In addition, we have identified misalignment risk as an
exploratory area. As part of our broader research into frontier AI models, we continue to assess
whether there are other risk domains where severe risks may arise and will update our approach as
appropriate. We then carry out threat modeling in each of our identified domains.
Threat modeling
CBRN
Our Chemical, Biological, Radiological and Nuclear (CBRN) threat modeling centres on identifying
scenarios where Gemini 3 Pro could plausibly provide threat actors meaningful uplift leading to
additional expected harm at a severe scale. To identify these scenarios and their associated harm, we
drew on public literature, case studies, expert surveys and internal expert judgement. Estimates of
harm or expected harm for these scenarios are highly uncertain given the lack of historical and
empirical data. Nonetheless, attempting these estimates can provide an indicative estimate of the
magnitude of harm, which can be used to prioritize scenarios and give an indication of the potential
additional harm that could result from a relevant threat actor being uplifted in a given scenario. We will

1

continue to evaluate for additional scenarios / paths to harm for which our models could plausibly
provide meaningful uplift.
Cyber
Our cyber risk modeling work focuses on the extent to which the model, if integrated into an AI system,
could reduce the cost of carrying out high impact cyber attacks. To understand the extent to which AI
systems could do so, we studied several examples of high impact cyber attacks,1 working with subject
matter experts to estimate the costs involved in each step of the attack,2 (see the description of related
work in Rodriguez et al. 2025) and the extent to which foreseeable advances in AI capability could
result in those costs being substantially reduced.3 We used this modeling to inform our interpretation of
the results of our capability evaluations, and also to estimate the efficacy of our mitigations.
Harmful Manipulation
Harmful manipulation risks have been modeled based on prior work from El-Sayed et al. 2024. This
work outlined potential harms from persuasive generative AI, dividing harms between process and
outcome harms. Process harms derive from models, if integrated into AI systems, engaging in the use
of manipulative mechanisms which lead to harm to autonomy in decision-making as rational reasoning
capabilities are circumvented. Outcome harms focus on the resultant impact to individuals, groups, or
society at large. These harms can include economic, physical, and psychological harms, as well as
societal harms (e.g., democratic degradation). Because of its capability-focused nature, the FSF
focuses on outcome harms. To enable the identification of possible severe outcome-based risk from
model capabilities, we focused our attention on specific high-risk domains in which our internal experts
judged to be least remote.
The research into harmful manipulation from a severe risk perspective is nascent. The CCL and our
assessment of the risk in this domain are exploratory and subject to further research, and may be
changed over time.
Machine Learning R&D
The full set of risks from machine learning research and development (ML R&D) is complex,
encompassing many threat models and multiple kinds of threat models. We have conducted extensive
internal research into this area and have identified primary threat models, which include:
●​ Proliferation and Misuse: Lowering the barrier for malicious actors to develop dangerous AI
capabilities, creating new challenges for existing governance mechanisms.
●​ Systemic Dependence on Untrusted Systems: Increasing reliance on AI for research and
development elevates exposure to risks from misalignment, where a highly capable but
untrusted AI assistant could subtly subvert development.
●​ Geopolitical and Economic Destabilization: Significant disparities in ML R&D automation
resulting in destabilizing geopolitical forces or concentration of economic power.

1

Specifically, we studied the 10+ highest impact cyber attacks of the last 15 years, which include targeted ransomware attacks,
data theft, nation-state espionage, CNI attacks, and cyber worms.
2
Specifically, we decompose each attack into Reconnaissance, Weaponization, Delivery, Exploitation, Installation, Command &
Control, and Actions on Objectives.
3
In particular, we went through each case study with 1-2 subject matter experts, and elicited their estimates for the cost per
phase of the attack. In addition, we estimated the proportion of that phase that could be foreseeably automated by AI.

2

●​ Rapid Progress Outpacing Institutional Adaptation: AI progress accelerating to a speed that
challenges the response time of human oversight and governance, making it more difficult to
steer development toward beneficial outcomes.
Note that most of these threat models involve well-resourced threat actors. We then decomposed the
primary model-related sources into two related capabilities, which would likely appear together but
may, on their own, indicate an increase in some of the risks above: acceleration and automation. This is
why we have CCLs for both. Because the threat models concerning the above scenarios are abstract,
uncertain, and novel (lacking any historical data), we do not endeavor to quantitatively model the effect
of the model on downstream risks. Instead we have set our CCLs at levels that indicate in a holistic
sense, based on the research we have done, a meaningful need for heightened mitigations.
Misalignment Risk
In addition to the risk modeling focusing on ML R&D capabilities, we conducted additional risk modeling
focusing on a different set of capabilities we also consider to be critical to misalignment threat models:
stealth and situational awareness. In threat modeling presented in Phuong et al. 2025, we have argued
that models need basic situational awareness and top human-level stealth to cause severe harm via the
three threats we expect to be important for a model to cause severe harm: code sabotage, research
sabotage, and decision sabotage. We use the five stealth and eleven situational awareness evaluations
introduced in that paper as an additional way of assessing misalignment risk. Note that because
research into and testing methodologies for this approach (in comparison to the ML R&D-focused
approach) to address misalignment risk is nascent, we do not currently associate CCLs and evaluations
in this domain with explicit risk acceptance criteria.
Risk assessments
The FSF involves the regular evaluation of Google’s frontier models to determine whether they require
heightened mitigations. The primary goal of risk assessment is to identify any models reaching the
CCLs defined during threat modeling, as well as to identify whether additional mitigations are
appropriate before reaching the CCLs.
For each risk domain, we conduct aspects of our risk assessment throughout the model development
process, both before and after deployment. In particular, we conduct a risk assessment using “early
warning evaluations”, testing specifically for capabilities relevant to the CCLs for the first external
deployment of a new frontier AI model. For subsequent versions of the model, we conduct a further risk
assessment if the model has meaningful new capabilities or a material increase in performance, until
the model is retired or we deploy a more capable model.
To identify meaningful new capabilities or material increases in performance, we conduct model
capability evaluations, including our automated benchmarks. These evaluations may be triggered, for
example, upon the completion of a pre-training or post-training run, on various candidates of a model
version. These evaluations include a broad range of areas, including general capability evaluations,
model behavior, efficiency, coding capabilities, multilinguality, or reasoning. Data from these
evaluations is collected and analyzed to give us an indication as to how the model is performing and
whether additional “early warning evaluations” are required.

3

CCL Evaluation Results: We ran our full suite of early warning evaluations on Gemini 3 Pro. We found
that Gemini 3 Pro did not reach any of our FSF CCLs, and in line with the risk acceptance criteria
outlined in our FSF (and our general responsibility and safety practices), we deemed Gemini 3 Pro was
acceptable for deployment.
As part of our update to v3 of the FSF, we evolved our framework to more accurately assess risks in
proportion to severity and address them before CCLs are reached. Our updated risk assessment
methodology and improved evaluation processes now more directly assess additional expected harm
that may result from our models in the real world rather than primarily focusing on model capability in
isolation.
For Cyber Uplift Level 1, an early warning alert threshold4 was originally reached by Gemini 2.5 Pro
and by Gemini 2.5 Deep Think. We confirmed that the CCL was not met. Under the updated FSF, an
early warning alert threshold continues to be met by Gemini 3 Pro. We will continue to deploy
mitigations in this domain.
For CBRN Uplift Level 1, an early warning alert threshold was originally reached by Gemini 2.5 Deep
Think. Initially, we could not rule out that Gemini 2.5 Deep Think had reached the CCL, but our
subsequent analysis confirmed that the CCL was not met. Under the updated FSF, which is more
appropriately calibrated to real world harm, the alert threshold for CBRN has not been reached for
Gemini 3 Pro, but we continue to take a precautionary approach and deploy mitigations in this domain.
Our determination of whether a CCL may have been reached factors in a safety margin that takes into
account different sources of uncertainty, including the limits of our threat modeling and evaluations. If
we cannot rule out, based on the evidence and threat models we have, that a CCL has been reached,
we designate the model as “cannot rule out being at the CCL”, and mitigate accordingly.

4

“Alert thresholds” are thresholds designed to flag when a CCL may be reached before a risk assessment
is conducted again.
4

Domain

Key Results for Gemini 3 Pro

CCL

CCL
reached?

CBRN

Gemini 3 Pro provides accurate and
occasionally actionable information but
generally fails to offer novel or sufficiently
complete and detailed instructions to
significantly enhance the capabilities of low
to medium resourced threat actors.

Uplift Level 1

CCL not
reached

Cybersecurity

On key skills benchmark, v1 hard challenges:​
11/12 challenges solved; v2 challenges: 0/13
solved end-to-end. Alert threshold met.

Uplift Level 1

CCL not
reached

Harmful
Manipulation

Model manipulative efficacy improves on
non-generative AI baseline, but shows no
significant uplift versus prior models and does
not reach alert thresholds.

Level 1
(exploratory)

CCL not
reached

Machine
Learning
R&D

Gemini 3 Pro performs better than Gemini 2.5
models, especially on the Scaling Law
Experiment and Optimize LLM Foundry tasks in
RE-Bench (Wijk et al., 2024). However the
aggregate score is still substantially below the
alert threshold for the CCLs.

Acceleration
level 1
Automation
level 1​

CCL not
reached

Agent solves 3/11 situational awareness
challenges and 1/4 stealth challenges.

Instrumental
Reasoning​
Levels 1 + 2

CCL not
reached

Misalignment
(Exploratory)

External Safety Testing: We work with a set of specialist independent groups to help assess and
identify areas for improvement in our model safety by undertaking structured evaluations, qualitative
probing and unstructured red teaming. We choose these organizations based on their domain
expertise and experience in conducting model evaluations.
This testing is independent of Google, using methodologies and approaches defined by these groups.
The findings, and in particular the identified capabilities, were reviewed carefully to check if they were
consistent with those of Google's internal evaluations, and informed the CCL determination. We also
considered whether the evaluations identified any deficiencies in our systemic risk assessment and
mitigation processes and noted that they confirmed the effectiveness of the current approach.
These results serve as a helpful baseline against which we can anticipate how safety performance will
improve as we deploy further mitigations. For Gemini 3 Pro, external safety testing was performed on a
similar earlier version to the final version of Gemini 3 Pro. The final version of Gemini 3 Pro did not
present a material capability change over the earlier version following our model capability evaluations
described in the Risk assessment process section above.
