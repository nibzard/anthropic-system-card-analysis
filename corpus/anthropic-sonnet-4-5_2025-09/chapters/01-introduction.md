# 1 Introduction (pp. 7–11 of PDF)

          9.2.4.3 DNA Synthesis Screening Evasion​                                         131
          9.2.4.4 LAB-Bench subset​                                                        132
          9.2.4.5 Creative biology​                                                       133
          9.2.4.6 Short-horizon computational biology tasks​                               135
   9.3 Autonomous AI Research and Development (AI R&D) evaluations​                       136
       9.3.1 Threat model​                                                                136
          9.3.1.1 Threshold and evaluations​                                               137
          9.3.1.2 Environment and elicitation​                                            138
          9.3.1.3 Claude Sonnet 4.5 results​                                              138
       9.3.2 SWE-bench Verified (hard subset)​                                            139
       9.3.3 Internal AI research evaluation suite 1​                                     139
          9.3.3.1 Kernels task​                                                           140
          9.3.3.2 Time series forecasting​                                                 141
          9.3.3.3 Text-based reinforcement learning task​                                  142
          9.3.3.4 LLM training​                                                            143
          9.3.3.5 Quadruped reinforcement learning​                                        144
          9.3.3.6 Novel compiler​                                                          145
       9.3.4 Internal AI research evaluation suite 2​                                     146
       9.3.5 Internal model evaluation and use survey​                                     147
   9.4 Cyber evaluations​                                                                  148
   9.5 Ongoing safety commitment​                                                          148


1 Introduction

Claude Sonnet 4.5 is a new large language model from Anthropic. It shows particular
strengths in software coding, in “agentic” tasks where it runs in a loop and uses tools, and
in using computers. It has substantial capability improvements compared to previous
Anthropic models on evaluations in areas such as reasoning and mathematics.

This system card provides a detailed set of results from our evaluations of the model’s
safety-related characteristics. It includes assessments related to model safeguards, agentic
and cybersecurity-related tasks, the model’s behavior in extreme or unusual situations, the
model’s propensity to engage in reward-hacking, the model’s ability to assist in the creation
of dangerous weapons, and the model’s own potential welfare, among several other areas.
We use a wide variety of evaluation tools, including—for the first time—some from
mechanistic interpretability.




                                                                                               6
In a few cases (clearly labelled in what follows), evaluations were performed by third parties
who had access to the model prior to release. We are grateful to these organizations for
their assistance and for sharing their results with us, often with a very rapid turnaround.

Our evaluations find that Claude Sonnet 4.5 shows considerable—in some cases
dramatic—improvements in its behavior and safety profile compared to previous Claude
models. There are a number of subtleties and caveats to our conclusions which are
discussed in detail below.

In this introductory section, we describe the model and the process under which we
decided to release it under the AI Safety Level 3 Standard.


1.1 Model training and characteristics

1.1.1 Training data and process
Claude Sonnet 4.5 was trained on a proprietary mix of publicly available information on the
Internet as of July 2025, as well as non-public data from third parties, data provided by
data-labeling services and paid contractors, data from Claude users who have opted in to
have their data used for training, and data we generated internally at Anthropic.
Throughout the training process we used several data cleaning and filtering methods
including deduplication and classification.

We use a general-purpose web crawler to obtain data from public websites. This crawler
follows industry-standard practices with respect to the “robots.txt” instructions included
by website operators indicating whether they permit crawling of their site’s content. We do
not access password-protected pages or those that require sign-in or CAPTCHA
verification. We conduct diligence on the training data that we use. The crawler operates
transparently—website operators can easily identify when it has crawled their web pages
and signal their preferences to us.

After the above pretraining process, the model underwent substantial post-training and
fine-tuning, the object of which is to make it a helpful, honest, and harmless assistant1. This
involves a variety of techniques, including reinforcement learning from human feedback
and from AI feedback.




1
 Askell, A., et al. (2021). A general language assistant as a laboratory for alignment. arXiv:2112.00861.
https://arxiv.org/abs/2112.00861


                                                                                                            7
1.1.2 Extended thinking mode
Claude Sonnet 4.5 is a hybrid reasoning model, meaning that users can toggle between a
default mode with fast responses, or “extended thinking mode," where the model can think
for longer. The latter can be used for more complex or difficult problems.

In extended thinking mode, the model outputs a “thought process” (also known as a
“chain-of-thought”) that shows its reasoning. As with Claude Sonnet 4 and Claude Opus 4,
thought processes from Claude Sonnet 4.5 are summarized by an additional, smaller model
if they extend beyond a certain point (that is, after this point the “raw” thought process is
no longer shown to the user). However, this happens in only a very small minority of cases:
the vast majority of thought processes are shown in full. Developers who require full
thought processes with no summarization can opt in to a Developer Mode by contacting
our Sales team.


1.1.3 Crowd workers
Anthropic partners with data work platforms to engage workers who help improve our
models through preference selection, safety evaluation, and adversarial testing. Anthropic
will only work with platforms that are aligned with our belief in providing fair and ethical
compensation to workers, and committed to engaging in safe workplace practices
regardless of location, following our crowd worker wellness standards detailed in our
Inbound Services Agreement.


1.1.4 Usage policy

Anthropic’s Usage Policy details prohibited uses of our models as well as requirements we
have for uses in high-risk and other specific scenarios. Below, we provide a suite of
evaluation results that assess the models’ propensity to produce harmful outputs in relation
to Usage Policy areas.


1.2 Release decision process

1.2.1 Overview

For Claude Sonnet 4.5, we implemented ASL-3 protections based on the model’s
demonstrated capabilities relative to both Claude Sonnet 4 and Claude Opus 4.1. Whereas
Claude Sonnet 4.5 showed strong performance across many evaluations, it did not meet the
“notably more capable” threshold, described in our Responsible Scaling Policy, that would
require a comprehensive assessment:


                                                                                               8
         The term “notably more capable” is operationalized as at least one of the
         following:

          1.​ The model is notably more performant on automated tests in
              risk-relevant domains (defined as 4x or more in Effective Compute).
          2.​ Six months’ worth of finetuning and other capability elicitation
              methods have accumulated. This is measured in calendar time, since
              we do not yet have a metric to estimate the impact of these
              improvements more precisely.
         ​
         [...] If a new or existing model is below the “notably more capable” standard,
         no further testing is necessary.

Our evaluation approach focused on comprehensive automated testing across both ASL-3
and ASL-4 thresholds to confirm appropriate safeguards implementation and rule out the
need for higher-level protections.


1.2.2 Iterative model evaluations
We conducted evaluations throughout the training process to better understand how
catastrophic risk-related capabilities evolved over time. We tested multiple different model
snapshots (that is, models from various points throughout the training process):

   ●​ Multiple “helpful, honest, and harmless” snapshots for Claude Sonnet 4.5 (i.e. models
      that underwent broad safety training);
   ●​ Multiple “helpful-only” snapshots for Claude Sonnet 4.5 (i.e. models where
      safeguards and other harmlessness training were removed); and
   ●​ The final release candidate for the model.

For the best performing snapshots, we evaluated the model in both standard mode and
extended thinking mode and for agentic evaluations we sampled from each model snapshot
multiple times.

As with previous Claude 4 models, we observed that different snapshots showed varying
strengths across domains, with some performing better in CBRN (Chemical, Biological,
Radiological, and Nuclear) evaluations, and others in cyber or autonomy evaluations. Taking
a conservative approach, we compiled all scores achieved by any model snapshot into our
final capabilities assessment.

We present results from the final, deployed model unless otherwise specified.


                                                                                           9
1.2.3 AI Safety Level determination process
Given Claude Sonnet 4.5’s anticipated capabilities relative to Claude Opus 4.1, we
proactively prepared for ASL-3 deployment. Our evaluation strategy focused on:

   ●​ Comprehensive automated testing: we conducted extensive automated evaluations
      across CBRN, cyber, and autonomy domains for both ASL-3 and ASL-4 thresholds;
   ●​ Comparative capability assessment: we directly compared Claude Sonnet 4.5’s
      performance to Claude Opus 4 and Claude Opus 4.1 across our evaluation suite; and
   ●​ Conservative threshold application: since Claude Sonnet 4.5 demonstrated higher
      performance than Claude Opus 4.1 on many evaluations, we determined it required
      the same level of protection (ASL-3).

This approach allowed us to make a timely and appropriately conservative determination
while maintaining rigorous safety standards. The decision was overseen by the Responsible
Scaling Officer (RSO) and followed our established protocols for precautionary ASL
determinations.


1.2.4 Conclusions
Based on our automated evaluations, Claude Sonnet 4.5 demonstrated enhanced
performance relative to Claude Opus 4.1 and therefore requires deployment under ASL-3
protections. Our evaluation results showed that Claude Sonnet 4.5:

   ●​ Remained well below ASL-4 thresholds across all domains of concern;
   ●​ Showed meaningful improvements in cyber capabilities, particularly in vulnerability
      discovery and code analysis;
   ●​ Demonstrated enhanced performance on several biological risk evaluations while
      remaining below ASL-4 rule-out thresholds; and
   ●​ Exhibited improved autonomy capabilities in software engineering and AI research
      tasks, though still below the ASL-4 rule-out threshold.

Similarly to Claude Opus 4 and Claude Opus 4.1, we have not determined whether Claude
Sonnet 4.5 has definitively passed the capabilities threshold that requires ASL-3
protections. Rather, we cannot clearly rule out ASL-3 risks for Claude Sonnet 4.5. Thus, we
are deploying Claude Sonnet 4.5 with ASL-3 measures as a precautionary, provisional
action.

More details on our evaluation process and results can be found in Section 9.




                                                                                          10
