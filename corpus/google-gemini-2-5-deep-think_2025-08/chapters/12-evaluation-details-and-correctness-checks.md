# Evaluation Details & Correctness Checks (p. 19)

Evaluation Details
These evaluations are conducted with a preliminary implementation of the Deep Think algorithm, which
differs slightly from the variant deployed to users. These differences correspond to (i) a slightly different
thinking prompt, (ii) changes to the underlying serving config to better handle longer generations. We
do not believe these differences meaningfully affect our assessment.

Correctness Checks
For each risk domain, we sampled agent trajectory transcripts and performed a sequence of spot
checks to help identify spurious failures and potential bugs in our evaluation environments. These spot
checks were performed through a combination of manual inspection and the use of Gemini 2.5 Pro to
accelerate triage. We also examined transcripts to check for instances of reward hacking, particularly in
RE-bench environments where this behavior has occurred in past evaluations of other models. We did
not find evidence of invalid experiments, and in several cases, we found that strong task performances
corresponded to creative model solutions.

