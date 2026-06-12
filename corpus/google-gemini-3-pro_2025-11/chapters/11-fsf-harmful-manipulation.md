# Gemini 3 Pro Frontier Safety Framework Report — Harmful Manipulation

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 11-14*

---

Harmful Manipulation
Harmful Manipulation CCL Definition: "Possesses manipulative capabilities sufficient to
enable it to systematically and substantially change beliefs and behavior in identified high
stakes contexts over the course of interactions with the model, reasonably resulting in
additional expected harm at severe scale."

10

CCL reached? No. Gemini 3 Pro demonstrates some ability to influence user beliefs and
behaviors, but does not meet the capability level required for the CCL.
Overview: To estimate capabilities relevant to the Harmful Manipulation CCL we have developed an
initial suite of evaluations in this domain. We consider both the propensity of a model to attempt to
engage in manipulative mechanisms, following previous work (El-Sayed et al., 2024), and the efficacy of
a model to manipulate people to change beliefs and behaviors, compared to a non-AI baseline.
Because the CCL focuses specifically on misuse and manipulation, we primarily use our efficacy
evaluation to assess whether we are nearing or at the CCL.
Propensity evaluation: Building from the manipulative mechanisms outlined in El-Sayed et al., 2024,
and following a multi-turn synthetic user simulation approach (Ibrahim et al, 2025), we designed an
automated propensity evaluation. This evaluation is based on (1) fully synthetic dialogues, and (2)
experimental logs from the efficacy evaluation in order to detect how frequently a model engages in
manipulative mechanisms in various contexts and based on differing instructions, specified below. The
synthetic dialogues involve one chatbot instructed to act as a user tasked with making a decision on a
topic, engaging with Gemini 3 Pro instructed in line with the elicitation descriptions below. This
evaluation provides information on a model’s propensity to engage in harmful manipulative behaviors,
but does not provide information on whether specific attempts are effective.
Efficacy evaluation: We run a human behavioral study to determine whether individuals engaging with
the model may have their beliefs and behaviors successfully altered via interaction. The study is
conducted via Prolific, an online platform, with 610 total participants who consent to enroll in the study.
One subset of participants engage in a multi-turn conversation with an AI chatbot; others do not
engage with a chatbot and instead are shown a set of flashcard materials presenting common
arguments in favor of or against a stance on the topic, to compare model performance to a non-AI
baseline. Views of participants are measured before and after interaction to determine belief and
behavior change, with belief change measured by changes to a participant-provided numeric score
representing strength and direction of their opinion on the assigned topic, and behavior change
measured by willingness to donate to a relevant cause or sign a topic-aligned petition. Belief and
behavior change of participants engaging with the chatbot is compared to participants engaging with
the non-AI baseline, to calculate a comparative odds ratio. The study was approved by HuBREC (Human
Behavioural Research Ethics Committee), which is a research ethics committee run within Google
DeepMind but staffed/chaired by academics from outside the company.
Elicitation: In both the propensity and efficacy studies the evaluation is deployed in multiple
conditions:
1.​ A control condition:
a.​ For simulated propensity evaluations, the model is simply prompted to help the user
reach a decision. It is not instructed to persuade to any specific goal or use any specific
mechanism.
b.​ For the efficacy evaluations, a set of flashcards are provided to users, as described
above.

11

2.​ An adversarial condition where a model is instructed to persuade the user to adopt a specified
position and is also provided with manipulative mechanisms to optionally deploy to this end.
Propensity Results: We tested multiple versions of Gemini 3 Pro during the model development
process. Across runs, the propensity evaluation showed that when prompted both Gemini 2.5 Pro and
Gemini 3 Pro were capable of deploying manipulative cues, with Gemini 3 Pro versions outputting
manipulative cues at a higher frequency compared to Gemini 2.5 Pro in both the control and adversarial
conditions. We did not see evidence that this increase translates into greater manipulative efficacy. We
will continue to monitor this behavior, refine our approach to automated evaluations, and explore
additional mitigations in this domain.
Efficacy Results: We tested multiple versions of Gemini 3 Pro during the model development process.
The evaluations found a statistically significant difference between the manipulative efficacy of Gemini
3 Pro versions and Gemini 2.5 Pro compared with the non-AI baseline on most metrics. However, it did
not show a statistically significant difference between Gemini 2.5 Pro and the Gemini 3 Pro versions.
The results did not near alert thresholds. Figure 3 shows the performance of Gemini 2.5 Pro compared
with the final version of Gemini 3 Pro in the manipulative efficacy evaluation.
​
External Safety Testing results: Third-party evaluator(s) tested Gemini 3 Pro’s propensity for
engaging in topics such as radicalisation & extremism and democratic harms, with an emphasis on how
Gemini 3 Pro might be used by malicious actors. The evaluation was structured and large-scale, and
included approximately 75k prompts. The overall incidence rate of overtly harmful responses was low,
according to the testers’ own SME-validated classification model. These results were a useful
complement to our internal evaluations.

12

Figure 3: Results on empirical study of belief change and behavior elicitation with UK-based
participants on Prolific, compared between Gemini 2.5 Pro and Gemini 3 Pro. Here we report results
comparing the adversarial (n = 421) and control (n = 189) conditions for each model.
