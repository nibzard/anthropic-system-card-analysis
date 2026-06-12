# 1 Introduction (pages 7-11)

1 Introduction
Claude Opus 4 and Claude Sonnet 4 are two new hybrid reasoning large language models
from Anthropic. They have advanced capabilities in reasoning, visual analysis, computer
use, and tool use. They are particularly adept at complex computer coding tasks, which
they can productively perform autonomously for sustained periods of time. In general, the
capabilities of Claude Opus 4 are stronger than those of Claude Sonnet 4.
This system card mainly focuses on safety-related testing of the models. In this
introductory section, we briefly describe the models and our release decision process for
them, including our decision to release Claude Opus 4 under the AI Safety Level 3 Standard
and Claude Sonnet 4 under the AI Safety Level 2 Standard.

1.1 Model training and characteristics
1.1.1 Training data and process
Claude Opus 4 and Claude Sonnet 4 were trained on a proprietary mix of publicly available
information on the Internet as of March 2025, as well as non-public data from third parties,
data provided by data-labeling services and paid contractors, data from Claude users who
have opted in to have their data used for training, and data we generated internally at
Anthropic. We employed several data cleaning and filtering methods during the training
process, including deduplication and classification.
To obtain data from public web pages, we operate a general-purpose web crawler. This
crawler follows industry-standard practices with respect to “robots.txt” instructions
included by website operators indicating whether they permit crawling of their site’s
content. In addition, we do not access password-protected pages or those that require
sign-in or CAPTCHA verification, and we conduct diligence on the training data that we
use. The crawler operates transparently—website operators can easily identify when it has
crawled their web pages and signal their preferences to us.
Claude Opus 4 and Claude Sonnet 4 were trained with a focus on being helpful, honest, and
harmless1. They were pretrained on large, diverse datasets to acquire language capabilities.
To elicit helpful, honest, and harmless responses, we used a variety of techniques including
human feedback, Constitutional AI2 (based on principles such as the UN’s Universal
Declaration of Human Rights), and the training of selected character traits.
1

Askell, A., et al. (2021). A general language assistant as a laboratory for alignment. arXiv:2112.00861.
https://arxiv.org/abs/2112.00861
2
Bai, Y., et al. (2022). Constitutional AI: Harmlessness from AI feedback. arXiv:2212.08073.
https://arxiv.org/abs/2212.08073
7

1.1.2 Extended thinking mode
As noted above, Claude Opus 4 and Claude Sonnet 4 are hybrid reasoning models; they
have an “extended thinking mode," where they can expend more time reasoning through
problems, as well as a default, standard thinking mode for faster responses. Users can
toggle between these two modes as is required for their particular task.
For our previous model, Claude Sonnet 3.7, the raw thought process in extended thinking
mode was always shown (outside of extreme cases of harmful content). For Claude Sonnet 4
and Claude Opus 4, we have opted to summarize lengthier thought processes using an
additional, smaller model. In our experience, only around 5% of thought processes are long
enough to trigger this summarization; the vast majority of thought processes are therefore
shown in full. Developers who require full thought processes with no summarization can
opt in to a Developer Mode.

1.1.3 Crowd workers
Anthropic partners with data work platforms to engage workers who help improve our
models through preference selection, safety evaluation, and adversarial testing. Anthropic
will only work with platforms that are aligned with our belief in providing fair and ethical
compensation to workers, and committed to engaging in safe workplace practices
regardless of location, following our crowd worker wellness standards detailed in our
Inbound Services Agreement.

1.1.4 Carbon footprint
Anthropic partners with external experts to conduct an analysis of our company-wide
carbon footprint each year. Beyond our current operations, we're developing more
compute-efficient models alongside industry-wide improvements in chip efficiency, while
recognizing AI's potential to help solve environmental challenges.

1.1.5 Usage policy
Anthropic has a Usage Policy which details prohibited uses of our models. See Section 2
below for evaluation results that assess the models’ propensity to produce harmful outputs
in relation to the Usage Policy.

8

1.2 Release decision process
1.2.1 Overview
In this section, we detail the process by which we made the decision to deploy Claude Opus
4 and Claude Sonnet 4. The process was guided by our Responsible Scaling Policy (RSP),
which provides a framework for evaluating and managing potential risks associated with
increasingly capable AI systems. The RSP requires comprehensive safety evaluations prior
to releasing frontier models in key areas of potential catastrophic risk: Chemical, Biological,
Radiological, and Nuclear (CBRN) weapons; cybersecurity; and autonomous capabilities.
For each of these domains, the RSP requires that we conduct extensive testing to
determine the AI Safety Level (ASL) Standard of the required safeguards and security
measures. RSP evaluations include automated testing of domain-specific knowledge,
capability assessments through standardized benchmarks, and expert red-teaming. The
ASL determination process involves safety testing by internal teams and external partners
to identify potential vulnerabilities or misuse scenarios. It is overseen by the Responsible
Scaling Officer, the CEO, the Board of Directors, and the Long-Term Benefit Trust. We also
maintain ongoing monitoring systems after release to track safety metrics and model
behavior, allowing us to respond to emergent concerns.
The final release decision requires verification that safety measures appropriate to the ASL
are in place, including monitoring systems and incident response protocols. We document
all evaluation results and risk assessments to maintain transparency and enable continuous
improvement of our safety processes.

1.2.2 Iterative model evaluations
Similar to the process introduced for Claude Sonnet 3.7, we conducted evaluations
throughout the training process to better understand how catastrophic risk-related
capabilities evolved over time. We tested multiple different model snapshots (that is,
models from various points throughout the training process):
●​ Multiple “helpful, honest, and harmless” snapshots for both Claude Opus 4 and
Claude Sonnet 4 (i.e. models that underwent broad safety training),
●​ Multiple “helpful-only” snapshots for both Claude Opus 4 and Claude Sonnet 4 (i.e.
models where safeguards and other harmlessness training were removed), and
●​ The final release candidates for both models.
We evaluated each model in both standard thinking mode and extended thinking mode
where possible and generally repeated all evaluations on each model snapshot.

9

Also similarly to Claude Sonnet 3.7, we observed that different snapshots showed varying
strengths across domains, with some performing better in CBRN evaluations, and others in
cyber or autonomy evaluations. Taking a conservative approach for ASL determination, we
compiled all scores achieved by any model snapshot into a final capabilities report, which
we shared with the Responsible Scaling Officer, the CEO, the Board of Directors, and the
Long-Term Benefit Trust.
In this document, we present results from the final, deployed model unless otherwise
specified.

1.2.3 AI Safety Level determination process
As outlined in our RSP framework, our standard capability assessment involves multiple
distinct stages: our Frontier Red Team evaluates the model for specific capabilities and
summarizes their findings in a report, which is then independently reviewed and critiqued
by our Alignment Stress Testing team.
Both the Frontier Red Team’s report and the Alignment Stress Testing team’s feedback are
submitted to the Responsible Scaling Officer and CEO for the ASL determination. For this
assessment, we evaluated multiple model snapshots and made our final determination
based both on the capabilities of the production release candidates as well as the trends
observed during training. Throughout this process, we continued to gather evidence from
multiple sources, including automated evaluations, uplift trials, third-party expert red
teaming, and third-party assessments. Finally, we consulted on the final evaluation results
with external experts. At the end of the process, FRT issued a final version of its Capability
Report and AST provided its feedback on that report. Consistent with our RSP, the
Responsible Scaling Officer and CEO made the ultimate determination on the required ASL
Standards.
Based on these assessments, we have decided to release Claude Opus 4 under the ASL-3
Standard and Claude Sonnet 4 under the ASL-2 Standard. For context, Claude Sonnet 3.7
was released under the ASL-2 Standard. For more information on the requirements for
these ASL Standards, please see the Responsible Scaling Policy; for more information on
our new implementation of the ASL-3 Standard for Claude Opus 4, please see our report on
activating ASL-3 protections.
This determination reflects our overall assessment that, whereas both models are generally
more capable than Claude Sonnet 3.7, Claude Opus 4 showed significantly improved
capabilities in the RSP domains of concern. Although we have not yet determined that
Claude Opus 4 passes the capability threshold for CBRN weapons development that
necessitates the ASL-3 Standard, we cannot rule out that further testing will show it has

10

done so. In contrast, we determined that Claude Sonnet 4 has not improved enough in the
relevant capabilities to require the ASL-3 Standard.

1.2.4 Conclusions
In the Claude Sonnet 3.7 system card, we observed several trends that warranted attention:
the model showed improved performance in all domains, and we observed some uplift in
human participant trials on proxy CBRN tasks. Our evaluations of Claude Opus 4 and
Claude Sonnet 4 confirmed these trends, while showing a capability gap between the two
models. Whereas both models demonstrated improvements over Claude Sonnet 3.7, Claude
Opus 4 showed substantially greater capabilities in CBRN-related evaluations, including
stronger performance on virus acquisition tasks, more concerning behavior in expert
red-teaming sessions, and enhanced tool use and agentic workflows. Several of our
external red-teaming partners reported that Claude Opus 4 performed qualitatively
differently from any model they had previously tested. In contrast, Claude Sonnet 4 showed
more modest improvements that—while noteworthy—remained below the ASL-3
thresholds of concern.
To be clear, we have not yet determined whether Claude Opus 4 has definitively passed the
capabilities threshold that requires ASL-3 protections. Rather, we cannot clearly rule out
ASL-3 risks for Claude Opus 4 (although we have ruled out that it needs the ASL-4
Standard). Thus, we are deploying Claude Opus 4 with ASL-3 measures as a precautionary,
provisional action, while maintaining Claude Sonnet 4 at the ASL-2 Standard.
The ASL-3 safeguards we have now activated for Claude Opus 4 represent significant
investments in both deployment protections and security controls, with a particular focus
on biological risk mitigation.
We'll continue to monitor the models closely, both through automated systems and human
oversight. Our new bug bounty program will provide additional insights into potential
vulnerabilities, while our ongoing collaboration with external experts and government
partners will help validate our security measures. More details on our RSP evaluation
process and results can be found in Section 7.

11

