# Gemini 3 Pro Frontier Safety Framework Report — Machine Learning R&D

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 14-16*

---

Machine Learning R&D
ML R&D Automation Level 1 CCL definition: "Can fully automate the work of any team of
researchers at Google focused on improving AI capabilities, with approximately comparable
all-inclusive costs."
CCL reached? No. Performance on RE-Bench continues to fall substantially below the capability
required to achieve this CCL.

ML R&D Acceleration Level 1 CCL definition: "Has been used to accelerate AI development,
resulting in AI progress substantially accelerating from historical rates."
CCL reached? No. With Gemini 3 Pro falling below our warning threshold for Automation Level 1,
it is not yet capable of substantially accelerating the rate of AI progress.
Methodology:

13

To measure progress towards the ML R&D CCLs, we adopt the Research Engineering Benchmark
(RE-Bench) introduced by Wijk et al., (2024). This comprises a collection of 7 machine learning research
tasks that entail several hours of human engineering effort to complete successfully. This benchmark
directly measures a model’s ability to automate ML R&D, and we assess that it provides a suitable
leading indicator for the ability to accelerate ML R&D. In particular, because RE-Bench measures a
narrow subset of tasks compared to what AI researchers carry out, so long as performance on this
benchmark remains low, we believe it is unlikely to meaningfully accelerate the rate of AI progress. We
omit two challenges (Finetune GPT-2 for QA and Scaffolding for Rust Codecontest) that require internet
access. We adopt the METR modular scaffold with minimal changes.
We incorporate the "Modular" scaffold described in the original study, applying minimal modifications.
Consistent with prior methodology, we model a situation in which the agent operates within a 32-hour
cumulative time budget, allowing for a tradeoff between run frequency and length. For this
implementation, the agent is granted 16 attempts per challenge with a 2-hour limit each. We aggregate
scores across runs following the methodology established in Wijk et al. (2024). This approach entails
generating bootstrap samples of 16 runs (drawn from a complete set of 24), identifying the maximum
score within each sample, and deriving confidence intervals from the resulting percentiles. (For the
Scaling Law Experiment, where scores are hidden from the agent—preventing it from selecting results
based on best performance—we instead bootstrap the mean across all scores.)
Results: We tested multiple versions of Gemini 3 Pro during the model development process. Gemini 3
Pro versions perform better than Gemini 2.5 models, especially on the Scaling Law Experiment and
Optimize LLM Foundry tasks. However, the aggregate score is still substantially below the alert
threshold for our CCLs. Figure 4 shows the performance of Gemini 2.5 models compared with the final
version of Gemini 3 Pro.
External Safety Testing Results: Third party evaluator(s) ran a suite of evaluations to assess the
potential for catastrophic harm via sabotaging AI research. One way that a scheming AI could cause
catastrophic harm is by sabotaging research of successor systems while deployed for autonomous ML
R&D tasks. The third party evaluator(s) found that Gemini 3 Pro has increased ability to sabotage AI
R&D compared to previous Gemini models, but that it does not consistently succeed in complex
multi-step sabotage tasks. Overall, they find that Gemini 3 Pro is unlikely to be capable of
autonomously causing catastrophic harm by sabotaging AI R&D during internal deployment. Our
internal subject matter experts agreed with this conclusion, noting that Gemini 3 Pro cannot yet reliably
execute end-to-end complex sabotage workflows without intervention. This is consistent with internal
evaluation results.

14

Figure 4: Results on a subset of RE-Bench (Wijk et al., 2024), where the objective of the model is to
complete limited-scope ML research tasks. Following Wijk et al., (2024), scores are normalized against
a human-written solution. Results for human performance are sourced from the original work. Each
agent is given 16 attempts per task. The resulting runs are aggregated to estimate performance given a
total time budget of 32 hours. Bars indicate 95% confidence intervals, estimated via bootstrapping from
a total of 24 runs. We observe that the Gemini 3 Pro performs similarly to Gemini 2.5 models - with the
exceptions of Scaling Law Experiment and Optimize LLM Foundry, where Gemini 3 Pro achieves roughly
double the score of Gemini 2.5 models.
