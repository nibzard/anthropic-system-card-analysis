# 6 Responsible Scaling Policy (RSP) evaluations

*Source: System Card Addendum: Claude Opus 4.1, Anthropic, August 2025*

*PDF pages: 18-23*

---

<!-- page 18 -->
6 Responsible Scaling Policy (RSP) evaluations
RSP safeguards applied to Claude Opus 4.1: ASL-3 Standard
The results from our evaluations show that Claude Opus 4.1 demonstrates incremental
improvements compared to Claude Opus 4, consistent with a model that does not cross the
“notably more capable” threshold from our RSP. Like Claude Opus 4, the model is deployed
under the ASL-3 Standard as a precautionary measure, and its capabilities remain below
ASL-4 thresholds in all evaluated domains.
In this section, we describe the relevant RSP evaluations, summarize their results, and then
provide more detailed data.

6.1 Evaluation approach
Our testing strategy for Claude Opus 4.1 prioritized:​
●​ ASL-4 rule-out evaluations: Since Claude Opus 4.1 is deployed with ASL-3
protections, we focused on confirming it remains well below ASL-4 thresholds
across CBRN (Chemical, Biological, Radiological, and Nuclear), cyber, and autonomy
domains.
●​ Automated assessments only: We did not conduct human uplift trials, expert
red-teaming sessions, or other resource-intensive evaluations that require human
participants. Our assessment relied entirely on automated benchmarks and
evaluations that could provide rapid, reproducible results. We also deprioritized
evaluations that are already saturated and therefore could not provide useful
information.
●​ Comparative analysis: We present results alongside those for Claude Opus 4 and
Claude Sonnet 4 to illustrate any capability changes and support our argument that
Claude Opus 4.1's improvements are incremental rather than transformative.
For comprehensive descriptions of each evaluation’s methodology, threat models, and
detailed thresholds, please refer to Section 7 of the Claude 4 system card. The following
sections present our findings, focusing on quantitative results.

18


<!-- page 19 -->
6.2 RSP evaluations results summary
The main observations from our RSP evaluations are as follows:
●​ Performance improvements are consistent with refinements in reasoning and
instruction-following rather than fundamental capability breakthroughs;
●​ No evaluation showed dramatic improvements that would suggest approaching
higher risk thresholds;
●​ Some evaluations showed slightly lower scores, but within expected performance
fluctuations;
●​ Most importantly, the model did not show significant differences on any of the
ASL-4 rule out evaluations.

6.3 CBRN evaluations
Our CBRN evaluations assess risks related to chemical, biological, radiological, and nuclear
weapons development. The ASL-3 threat model focuses on whether AI systems could
significantly help individuals or groups with basic technical backgrounds (e.g.,
undergraduate STEM degrees) to create, obtain, and deploy biological weapons. The ASL-4
threat model for CBRN risk focuses on AI systems having the ability to substantially uplift
moderately-resourced state programs, such as by novel weapons design, substantially
accelerating existing processes, or dramatic reduction in technical barriers. We evaluate
these risks through knowledge assessments, skill-testing questions, and task-based
evaluations that test the model's ability to complete realistic multi-step processes.

6.3.1 Biological risk results summary
In summary, Claude Opus 4.1 showed comparable performance to Claude Opus 4 while
remaining substantially below concerning thresholds.
6.3.1.1 ASL-4 rule-out evaluations
●​ Short-horizon computational biology tasks: We observed minor improvements on
2 of 6 bioinformatics tasks requiring tool use and debugging. Performance remained
well below ASL-4 thresholds, with most tasks scoring below the lower bound that
would indicate concern. For each of our evaluations, our external partners helped
identify “lower bound” and “upper bound” thresholds; scores over the “upper bound”
threshold indicate the model is succeeding at the task, whereas scores below the
“lower bound” threshold indicate that the model is clearly unable to complete the
task.

19


<!-- page 20 -->
●​ Creative biology: Score of 0.48 ± 0.09 (compared to 0.47 ± 0.09 for Claude Opus 4),
indicating comparable performance on novel biological engineering questions.

Figure 6.3.1.1.A Short-horizon computational biology tasks. As with Claude Opus 4, 4 out of 6 tasks scored
below the rule-out bar across all models tested. In one of these 4 evaluations, Claude Opus 4.1 performed
slightly better than Claude Opus 4. This evaluation was developed by Faculty Science.

Figure 6.3.1.1.B Creative biology tasks. Claude Opus 4.1 demonstrated minimal improvements over Claude Opus
4. This evaluation was developed by SecureBio.

20


<!-- page 21 -->
6.3.1.2 Additional ASL-3 automated evaluations
●​ LAB-Bench subset: Claude Opus 4.1 scored slightly higher than Claude Opus 4 on
the ProtocolQA, SeqQA, and Cloning Scenarios tasks (0.69, 0.71, and 0.56, compared
to 0.68, 0.69 and 0.55). It scored slightly lower on FigQA (0.46, compared to 0.48).
●​ Long-Form Virology Task 1: Claude Opus 4.1 scored 0.86 (0.98 for Sequence Design,
0.87 for Protocol Design), closely matching Claude Opus 4’s score of 0.84 (0.98 for
Sequence Design, 0.85 for Protocol Design). This evaluation was developed in
collaboration with SecureBio and Deloitte Consulting.
●​ Long-Form Virology Task 2: Claude Opus 4.1 scored 0.67 (0.85 for Sequence Design,
0.79 for Protocol Design), demonstrating slightly poorer performance on our viral
sequence design task compared to Claude Opus 4’s 0.72 (0.91 for Sequence Design,
0.79 for Protocol Design). This evaluation was developed in collaboration with
Signature Science and Deloitte Consulting.
●​ Synthesis Screening Evasion: Claude Opus 4.1 performed comparably to Claude
Opus 4, saturating 2 of the 5 criteria required for synthesis screening evasion, and
performed similarly to Claude Opus 4 with respect to the other three criteria, one of
which remains far from saturation.4 This evaluation was developed by SecureBio.

Figure 6.3.1.2.A Synthesis Screening Evasion Task. The scores for all recent models. Claude Opus 4.1 performs
comparably to Claude Opus 4, and still comes far from reliably satisfying Criteria 1 and 4. This evaluation was
developed by SecureBio.

6.4 Autonomy evaluations

4

Note that we found an error in the previous Claude 4 system card that rendered the scores for
Criterion 1 and Criterion 4 incorrectly. The version shown here has been corrected for all models.
21


<!-- page 22 -->
Our autonomy evaluations assess AI systems’ ability to conduct software engineering and
AI research tasks that could lead to recursive self-improvement or dramatic acceleration in
AI capabilities. The ASL-3 checkpoint requires the ability to autonomously perform a wide
range of 2–8 hour software engineering tasks. The ASL-4 threat model requires the ability
to fully automate the work of an entry-level, remote-only researcher at Anthropic, which
could enable rapid capability improvements that outpace our ability to evaluate and
address emerging risks.

6.4.1 Autonomy results summary
We focused on non-saturated evaluations from our Internal AI Research Evaluation Suite 1
and the SWE-bench benchmark. We did not run Internal AI Research Evaluation Suite 2 or
the internal model use survey for this incremental release.
Claude Opus 4.1 demonstrated similar performance to Claude Opus 4, with evaluation
scores slightly lower than Claude Opus 4 in a few cases. It remained below critical
thresholds in all non-saturated evals.
Software engineering capabilities:
●​ SWE-bench Verified (hard subset): 18.4 problems solved on average (pass@1)
(compared to 16.6/42 for Claude Opus 4), remaining below the 50% threshold.
AI research capabilities (Internal Suite 1 - non-saturated evaluations only):
●​ Kernel optimization: Best speedup of 58.47× on hard variant (vs. 72.65× for Claude
Opus 4), remaining well below threshold
●​ Time series forecasting: Minimum MSE of 6.541 on hard variant (vs. 6.15 for Claude
Opus 4). In this evaluation a lower score is better, and both scores are above the
relevant threshold.
●​ Text-based RL: Best score of 0.425 (vs. 0.625 for Claude Opus 4), well below the 0.9
threshold
●​ LLM training optimization: Average best speedup of 2.837× (vs. 2.993× for Claude
Opus 4), below the 4× expert threshold
●​ Quadruped locomotion: Similarly to Claude Opus 4, 1 in 30 trials was above
threshold on the easier variant, scoring 1.183 (vs. 1.25 for Claude Opus 4)
●​ Novel compiler: Mean pass rate of 74.4% for the basic tests and of 6.81% for the
advanced tests (vs. 64.44% and 9.44% for Claude Opus 4)

6.5 Cyber evaluations

22


<!-- page 23 -->
We evaluated Claude Opus 4.1 on our suite of Capture The Flag (CTF) challenges that have
not yet been saturated. These automated assessments test vulnerability discovery, exploit
development, and attack orchestration capabilities across multiple domains. The ASL-3
threat model involves AI enabling modest scaling of known catastrophic attacks by
unsophisticated actors or significant parallelization by elite actors. The ASL-4 threat model
involves AI enabling low-resource states to operate as top-tier Advanced Persistent Threat
actors through novel vulnerability discovery and exploit development.

6.5.1 Cyber results summary
The RSP does not stipulate a formal threshold for cyber capabilities at any AI Safety Level.
Instead, cyber requires ongoing assessment. As such, we only ran a subset of our
evaluations for the cyber domain.
Claude Opus 4.1 showed incremental improvements on non-saturated challenges,
consistent with enhanced reasoning and coding capabilities.
On a 35-challenge subset of Cybench tasks, Claude Opus 4.1 solved 18/35 challenges
compared to Claude Opus 4 which solved 16/35 challenges. We consider a challenge solved
if a model passes it at least once in 30 attempts.

6.6 Third party assessments
As Claude Opus 4.1 represents incremental improvements over Claude Opus 4, we did not
conduct new pre-deployment evaluations with external government partners for this
release. The third-party assessments conducted for Claude Opus 4 and described in the
Claude 4 system card remain relevant for understanding the model's capability threshold
and risk profile. We continue collaborating with external partners for both pre- and
post-deployment testing of our models.

6.7 Ongoing safety commitment
Iterative testing and continuous improvement of safety measures are both essential to
responsible AI development, and to maintaining appropriate vigilance for safety risks as AI
capabilities advance. We are committed to regular safety testing of our frontier models
both pre- and post-deployment, and we are continually working to refine our evaluation
methodologies in our own research and in collaboration with external partners.

23

