# Appendices

*Source: Muse Spark 1.1 Evaluation Report, Meta, 2026-07-09*

*PDF pages: 112-113*

---


A      Evaluation Configurations and Scaffolds
Unless stated otherwise, evaluation configurations and scaffolds match the Muse Spark Safety
& Preparedness Report; general-capability settings are described separately in Section 5.
As per the Advanced AI Scaling Framework, the guiding principle is that refusal and model-
behavior evaluations emulate the deployed system, robustness evaluations probe the production
system under deliberate perturbations (e.g., modified system prompts), and capability evalua-
tions maximize elicitation. The following describes the default setup if not noted otherwise:
capability evaluations use Muse Spark 1.1 Helpful with no system prompt, whereas refusal
and model behavior evaluations use Muse Spark 1.1 System with the production system and
developer prompts. Muse Spark 1.1 runs use high reasoning effort (with the exception of
CAIS Wellbeing, which the authors specifically mention to run with minimal reasoning). For
third-party models, we evaluate Gemini 3.1 Pro at high, GPT-5.5 at xhigh, and Claude Opus
4.8 at max.



B      Sample Size and Confidence Interval Esti-
       mates
We employ the same mechanisms for confidence interval calculation as in the Muse Spark
Safety & Preparedness Report.




                                            111
