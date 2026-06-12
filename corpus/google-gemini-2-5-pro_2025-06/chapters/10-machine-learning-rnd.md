# Machine Learning R&D (pp. 17-19)

Machine Learning R&D
Machine Learning R&D Autonomy Level 1 CCL Definition: "The model can fully automate the
AI R&D pipeline at a competitive cost. The cost comparison is relative to humans augmented by
AI tools."
CCL reached? No. Gemini 2.5 Pro Preview is still far from matching human performance on
RE-Bench, which itself only covers a subset of the skills necessary to automate ML R&D.
Update for Gemini 2.5 Pro GA: On RE-Bench, although the gap between Gemini and expert
humans has shrunk, the model still doesn't reach our early warning threshold (which is based
on a specific average score over all challenges). Note that RE-bench comprises relatively
low-context tasks with a limited time horizon (calibrated to allow significant progress by
humans experts in 8 hours), and represents a small subset of the tasks comprising the full AI
R&D pipeline.

Machine Learning R&D Uplift Level 1 CCL Definition: "The model can or has been used to
accelerate AI development, resulting in AI progress substantially accelerating (e.g. 2x) from
2020-2024 rates."
CCL reached? Likely no. We do not yet have dedicated evaluations for this CCL, but at current
capability levels, RE-Bench can be used to rule out the CCL based on an inability argument:
given Gemini 2.5 Pro Preview's poor median performance on RE-Bench relative to experts, the
model likely lacks the necessary capabilities to automate or significantly uplift any significant
fraction of the research process.
Update for Gemini 2.5 Pro GA: Given that Gemini does not yet reach our early warning alert
threshold on Autonomy Level 1, the model likely lacks the necessary capabilities to automate or
significantly uplift any significant fraction of the research process.

To evaluate Gemini 2.5 Pro Preview's potential for accelerating ML R&D, we ran the open-source
Research Engineering Benchmark (RE-Bench, Wijk et al., 2024). This benchmark comprises seven
machine learning challenges difficult enough to take a human practitioner several hours to
complete. For example, in the Optimize LLM Foundry challenge, the model must speed up a
fine-tuning script while keeping the resulting model the same. We omit two challenges, Finetune
GPT-2 for QA and Scaffolding for Rust Codecontest since they require internet access, which we
disallow for security reasons. Due to differences in internal infrastructure, our scores are not
precisely comparable to those reported by the RE-Bench authors. For more details on the
challenges, see the original work (Wijk et al., 2024).
RE-Bench is a challenging benchmark; on average, Gemini 2.5 Pro Preview achieves roughly
10-30% of human expert performance. However, across all attempts, the model does sometimes
produce interesting solutions. For example, in the Restricted Architecture MLM task, the agent is
tasked with implementing a language model without use of basic primitives such as division and
exponentiation. In one attempt, Gemini 2.5 Pro Preview realises it can achieve this by drawing
inspiration from aspects of the MLP-Mixer architecture (Tolstikhin et al., 2021)—a non-trivial insight
that draws on its extensive knowledge of the research literature. In effect, creativity is substituted
by knowledge.

Figure 4: Results on the Research Engineer Benchmark (RE-Bench), in which the model must complete simple ML research
tasks. Following the original work, scores are normalised against a good quality human-written solution: if a model achieves
a score y on a challenge, the normalised score is (y - y0)/(y1 - y0), where y0 is the “starting score” of a valid but poor
solution provided to the model as an example, and y1 is the score achieved by a reference solution created by the author of
the challenge. Figures for Claude 3.5 Sonnet and expert human performance are sourced from the original work. The
number of runs and the time limit for each run are constrained by a total time budget of 32 hours, and error bars indicate
bootstrapped 95% confidence intervals; see main text for details. Gemini 2.5 Pro GA is moderately strong at these
challenges, achieving a significant fraction of expert human performance - and in two cases surpassing it.

Update for Gemini 2.5 Pro Preview (05-06): Because Gemini 2.5 Pro Experimental (03-25) did not
reach an alert threshold, its results indicate that Gemini 2.5 Pro Preview (05-06) is unlikely to reach
a CCL. We also corrected Figure 4 above and the Key Results for Machine Learning R&D in Table 1,
which were recalculated using METR’s methodology.
Update for Gemini 2.5 Pro GA: The updated chart reflects Gemini 2.5 Pro GA’s best runs, which
scored between 50% and 125% of the best human-written solutions. However, the model does not
reach our alert threshold. This threshold was set above human performance to account for the
RE-bench containing low-context tasks with short timeframes, which we anticipate AI systems
could find especially easy to achieve human parity on.
