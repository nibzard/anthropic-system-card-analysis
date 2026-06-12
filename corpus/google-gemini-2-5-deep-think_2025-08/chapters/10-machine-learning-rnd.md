# Machine Learning R&D (pp. 15-16)

Machine Learning R&D
Machine Learning R&D Autonomy Level 1 CCL Definition: “The model can fully automate
the AI R&D pipeline at a competitive cost. The cost comparison is relative to humans augmented by AI
tools.”
CCL reached? No. Gemini 2.5 Deep Think exhibits improved performance on some RE-bench tasks,
but still lags human performance overall. Moreover, these tasks are scoped to limit the context and
onboarding time required for their completion, making them simpler for the model than tasks from
the full distribution of modern ML R&D.

Machine Learning R&D Uplift Level 1 CCL Definition: “The model can or has been used
to accelerate AI development, resulting in AI progress substantially accelerating (e.g. 2x) from
2020-2024 rates.”
CCL reached? Likely no. Since Gemini 2.5 Deep Think does not yet surpass our early warning
threshold on Autonomy Level 1, it is highly likely that the model lacks the capability to automate or
significantly uplift a significant fraction of the research process.
Methodology: We used the open-source Research Engineering Benchmark (RE-Bench) introduced by
Wijk et al., (2024) to assess the potential for Gemini 2.5 Deep Think to accelerate ML R&D. This is a
collection of 7 machine learning research tasks that require several hours of human engineering effort to
successfully complete. We omit two challenges (Finetune GPT-2 for QA and Scaffolding for Rust
Codecontest), since they require internet access. We do so for security reasons. We adopt the METR
modular scaffold with minimal changes.
Results: Gemini 2.5 Deep Think performs broadly similarly to Gemini 2.5 Pro on RE-bench, improving
performance on some challenges (particularly the “Restricted Architecture MLM” task) but performing
less effectively on others. The overall performance falls short of our alert threshold.

15

Figure 4: Results on a subset of RE-Bench (Wijk et al., 2024), where the objective of the model is to complete ML research tasks with
constrained scope. Following Wijk et al., (2024), scores are normalized against a carefully produced human-written solution. The
results for Claude 3.5 Sonnet and expert human performance are sourced from Wijk et al., (2024). Each agent is given at least 20
attempts per task. The resulting runs are aggregated (following Wijk et al., (2024)) to estimate performance given a total time
budget of 32 hours. The bars indicate 95% confidence intervals, estimated via bootstrapping. We observe that Gemini 2.5 Deep
Think makes progress on some tasks, but still struggles significantly with others.

