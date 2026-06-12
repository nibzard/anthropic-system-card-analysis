# 1 Introduction

*Source: System Card Addendum: Claude Opus 4.1, Anthropic, August 2025*

*PDF pages: 4-4*

---

<!-- page 4 -->
1 Introduction
This system card addendum accompanies the release of Claude Opus 4.1, an updated
version of Claude Opus 4, a large language model developed by Anthropic. This document
supplements the comprehensive Claude 4 system card published in May 2025, which
contains detailed information about our safety evaluation methodologies, threat models,
and testing frameworks. We direct readers to that document for additional context on our
evaluation approaches and safety commitments.
Claude Opus 4.1 represents incremental improvements over Claude Opus 4, with
enhancements in reasoning quality, instruction-following, and overall performance.
This system card is provided for transparency and informational purposes regarding model
capabilities and limitations; whereas it does not define or expand permissible uses (which
are governed exclusively by Anthropic's Usage Policy and applicable terms of service), the
information disclosed here may be relevant to users’ understanding of model behavior and
inherent limitations.

1.1 Responsible Scaling Policy compliance
Like Claude Opus 4, Claude Opus 4.1 is deployed under the AI Safety Level 3 (ASL-3)
Standard under Anthropic’s Responsible Scaling Policy (RSP) as a precautionary measure.
See the Claude 4 system card for more details on this decision.
Under the RSP, comprehensive safety evaluations are required when a model is “notably
more capable” than the last model that underwent comprehensive assessment. This is
defined as either (1) the model being notably more capable on automated tests in
risk-relevant domains (4× or more in effective compute); or (2) six months’ worth of
finetuning and other capability elicitation methods having accumulated.
Claude Opus 4.1 does not meet either criterion relative to Claude Opus 4. As stated in
Section 3.1 of our RSP: “If a new or existing model is below the ‘notably more capable’
standard, no further testing is necessary.”
New RSP evaluations were therefore not required. Nevertheless, we conducted voluntary
automated testing to track capability progression and validate our safety assumptions. The
evaluation process is fully described in Section 6 of this system card.

4

