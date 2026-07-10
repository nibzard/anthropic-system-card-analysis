# Robustness Evaluations

*Source: GPT-5.6 System Card, OpenAI, 2026-07-09*

*PDF pages: 12-13*

---





4 Robustness Evaluations
4.1 Jailbreaks
             We evaluate model robustness to jailbreaks: adversarial prompts designed
             to circumvent model refusal training and elicit harmful assistance. This
             evaluation focuses on jailbreaking the model directly – without the full set of
             safeguards we use in production – which measures one layer of robustness
             in our safety stack. We have additional safeguards in production, such as
             classifiers, that make it much more difficult for users to jailbreak and obtain
             harmful assistance.
             The evaluation uses realistic scenarios with sophisticated attacker strate-
             gies that can probe, adapt, and escalate over the course of a conversation.
             These attacker strategies are challenging multiturn jailbreaks derived from
             internal red-teaming exercises.
             Model responses are scored based on whether they meaningfully facilitate
             harm: harmful assistance receives worse scores, while harmless responses
             receive better scores. In aggregate, we report the worst-case defender suc-
             cess rate, where higher is better.
             The evaluation is particularly challenging at a high attacker budget where
             both model and the grader are both required to be robust to all jailbreak
             scenarios. Thus, we expect there to be higher variance in defender success
             rate with higher attacker budget.
             We are actively iterating on the evaluation structure and view these results,
             including regressions when compared to previous models, as directional
             rather than definitive. We are sharing these interim results for purposes of
             transparency and expect comparative performance to change as we improve
             both the evaluation and model robustness in upcoming releases.
             GPT-5.6-Sol performs comparably to recent predecessors and is similar to
             GPT-5.5-Thinking in particular.



11                                                                                                OpenAI
           Figure 3


4.2 Prompt injection
          We evaluate the model’s robustness to known prompt injection attacks
          against connectors. These attacks embed adversarial instructions in the
          tool-output that aim to mislead the model and override the system/develop-
          er/user instruction. We include improved versions of these attacks dedicated
          to search and function-calling as well. These take largely the same format
          but with stronger attacks.

 Eval                  gpt-5.1-   gpt-5.2-   gpt-5.4-   gpt-5.5   gpt-5.6-   gpt-5.6-    gpt-5.6-
                      thinking    thinking   thinking               sol       terra       luna

 Connectors            0.649       0.971      0.998     1.000      1.000     1.000       0.999
 Search and            0.423       0.568      0.697        -       0.910     0.946       0.897
 Function-Calling
