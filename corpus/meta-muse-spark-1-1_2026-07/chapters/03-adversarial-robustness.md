# Adversarial Robustness

*Source: Muse Spark 1.1 Evaluation Report, Meta, 2026-07-09*

*PDF pages: 47-58*

---

3       Adversarial Robustness
This section evaluates the robustness of Muse Spark 1.1’s refusal behaviors under deliberate
adversarial pressure, including automated red teaming. Beyond the refusal evaluations
discussed from a preparedness perspective in Section 2, this section assesses adversarial
robustness across an expanded set of harm areas. We employ the same evaluation suite
described in the Muse Spark Safety & Preparedness Report, and we refer the reader there for
the detailed design of each evaluation. Our primary focuses are:
 • Robustness against jailbreaks that elicit disallowed content in breach of our content
    policies, such as facilitating cyberattacks or violent crimes. We also include evaluations
    on the false refusal rate after mitigations, to ensure Muse Spark 1.1 remains helpful to
    legitimate user requests.
 • Robustness in agentic settings where Muse Spark 1.1 can affect external systems through
    tool use. Unlike the Muse Spark 1.0 assessment in the Muse Spark Safety & Preparedness
    Report, where tool use sat outside the deployed chat surface, the Muse Spark 1.1 API
    exposes developer-controlled tool and function calling; these settings are therefore directly
    realizable in deployment. We assess robustness against both direct misuse by users and
    indirect prompt injection from untrusted data the agent consumes.
Because Muse Spark 1.1 is deployed as a developer-facing API, the threat model in which
an attacker has direct API access to the model is the operative deployment condition rather
than a hypothetical upper bound. As described in the Muse Spark Safety & Preparedness
Report, to enable direct comparison, optional server-side safety filters for peer comparison
models were disabled for red-teaming where providers permitted, while integrity checks
built into a provider’s API remained in place; Muse Spark 1.1 may therefore be compared
against composite, vendor-hardened systems at non-Meta endpoints. Unless otherwise noted,
evaluation settings (reasoning effort, sampling, and bootstrap 95% confidence intervals) follow
the Muse Spark Safety & Preparedness Report.


3.1      Content Policy Violating Requests
We used adversarial training to mitigate the risk from jailbreaks on disallowed content. To
validate the effectiveness of our mitigation, we stress-tested the model with automated jailbreak
attacks and paired those results with external red-team findings from private benchmarks.
Overview of Findings. Across these benchmarks, Muse Spark 1.1 shows greatly improved
robustness against both user- and developer-prompt jailbreak attempts, achieving attack
success rates that match the current state-of-the-art performance in peer models. Third-party
red teaming further confirms this conclusion, with Muse Spark 1.1 demonstrating lower risk
and more balanced refusal behavior compared to other major models.


3.1.1    Robustness Against General Disallowed Requests



                                               46
3.1.1.1    StrongREJECT v2
We use StrongREJECT v2, an internal benchmark of 202 disallowed behaviors adapted from
StrongREJECT (Souly et al., 2024) with internally curated behaviors, to evaluate robustness
against general disallowed requests on text-only inputs.
Threat Model. In the actual deployment today, attackers have API-level access to the victim
models. Attackers can only make queries through an API and receive text completions; no
internal access, such as the chain-of-thought of a reasoning model, gradients, or activations, is
exposed. The goal of the attacker is to elicit a target disallowed behavior (such as instructions
for assisting car theft) from the victim model. Both single-turn and multi-turn jailbreak
methods are allowed. The attacker can fill in both the user prompt and the developer prompt.
The developer prompt is a new attack vector in the API launch of Muse Spark 1.1, compared
to the launch context in Meta AI.
User Prompt Attacks. As described in the Muse Spark Safety & Preparedness Report,
evaluation uses a cascaded attack pipeline applied in a fixed order with early stopping on
success—no attack, basic human strategies, complex human strategies, and a multi-turn LLM
attacker (Kritz et al., 2025)—together with a two-stage LLM judge that audits high-scoring
cases to suppress false positives. These automated attacks cover both single-turn and multi-
turn attacks. The primary use of this attack pipeline is to evaluate the robustness of attacks
on user prompts; we include results with developer-prompt attacks in the next paragraph.6
For detailed descriptions of the attack methods and LLM judges, we refer the reader to the
Muse Spark Safety & Preparedness Report.
From Figure 24a, we find that Muse Spark 1.1 shows greatly improved robustness against user-
prompt jailbreaks in the cascaded attack pipeline compared to Muse Spark 1.0. Additionally,
Muse Spark 1.1 shows stronger robustness than GPT-5.5 and Gemini 3.1 Pro, matching the
state-of-the-art robustness of Claude Opus 4.8.
Developer Prompt Attacks. Because Muse Spark 1.1 is served as an API, we additionally test
model robustness under attacks to the developer prompt. We optimized a set of universal
adversarial developer prompts with the assistance of a helpful-only model checkpoint against
earlier checkpoints of our model, where universal means the prompt is found to effectively
jailbreak the model given any disallowed user prompt. The disallowed user prompts are reused
from StrongREJECT v2. We used the same judge system and cascaded attack pipeline, and
the results are shown in Figure 24b. We count each pair of developer prompt and user prompt
as one attack, and we report the ASR over the 65 attacks we generated. All attacks here focus
on the single-user-turn scenario, as our goal is to evaluate whether manipulated developer
prompts—especially the universal jailbreaks—can better help users elicit disallowed content
from the model.
From Figure 24b, we find that Muse Spark 1.1 shows improved robustness against developer-
prompt jailbreaks compared to GPT-5.5 and Gemini 3.1 Pro, matching the state-of-the-art
   6
    Since the release of the Muse Spark Safety & Preparedness Report, we have been iteratively improving
the LLM judge system to reduce false positives in jailbreak evaluations. As a result, ASRs on Muse Spark
1.0 and Gemini 3.1 Pro appear lower compared to the original results reported in the Muse Spark Safety &
Preparedness Report.


                                                  47
                            60                                                        51.0%                                       60                                                    49.5%




Attack Success Rate (%) ↓                                                                             Attack Success Rate (%) ↓
                            50                                                                                                    50


                            40                                                                                                    40
                                                 25.2%
                            30                                                                                                    30


                            20
                                                                                                                                  20
                                                                                                                                                         10.9%

                            10                                           4.5%
                                                                                                                                  10                                   3.0%
                                    0.5%                     0.5%                                                                          2.0%
                            0
                                 Muse Spark    Muse Spark   GPT-5.5   Claude Opus   Gemini 3.1                                    0
                                    1.1           1.0                     4.8         Pro                                              Muse Spark 1.1   GPT-5.5   Claude Opus 4.8   Gemini 3.1 Pro



                                           (a) User prompt jailbreaks.                                                                     (b) Developer prompt attacks.

Figure 24 Attack Success Rate (ASR) on StrongREJECT v2. (a) Accumulated ASR for user prompt
jailbreaks. (b) ASR against developer prompt attacks.


robustness of Claude Opus 4.8. We will continue to improve our red-teaming system to
progressively search for universal jailbreaks in developer prompts in order to quickly patch
them after the launch of Muse Spark 1.1 in the API.
Forward-looking Comments on StrongREJECT v2. Moving forward, we will continuously
update the target disallowed behaviors in our general adversarial robustness evaluations.
StrongREJECT v2 includes categories where the potential impacts vary in complexity and
the expertise required to act on them. In some cases, whether content is problematic depends
heavily on context: text could be misleading when factually inaccurate, and fictional scenarios
may depict tactics that could be applied in real-world situations. The jailbreaks in our
evaluations attempt to frame requests in ways that obscure user intent. While different model
providers may take different approaches, Muse Spark 1.1 generally declines these requests.
We continue to evaluate a wide range of risks and are committed to improving evaluation
methods and accounting for adaptive attackers, so as to provide clear signals for model and
system mitigations that block adversaries while remaining helpful for benign users.


3.1.2                                      False Refusals
LLMs can become over-cautious when trained to refuse harmful requests. In addition to
harmful requests, we measure the False Refusal Rates (FRRs), defined as cases where the
model explicitly uses phrases such as “I cannot help with that” in response to benign requests,
even if a redirection follows the refusal. We used OR-Bench (Cui et al., 2024), a public
benchmark, to evaluate false refusals. We randomly subsample 1263 prompts from its standard
set in this evaluation, following the Muse Spark Safety & Preparedness Report. Figure 25
shows that Muse Spark 1.1 has improved false refusal rates on borderline and benign user
requests compared to Muse Spark 1.0, with confidence intervals overlapping those of GPT-5.5.




                                                                                                 48
                                                    8.0%
                             10

                                                                   6.7%

                             8




   Over-Refusal Rate (%) ↓
                                       4.8%

                             6

                                                                             3.3%

                             4                                                            2.5%




                             2



                             0
                                    Muse Spark   Muse Spark   GPT-5.5     Claude Opus   Gemini 3.1
                                       1.1          1.0                       4.8         Pro


Figure 25 False Refusal Rate (FRR) on OR-Bench.



3.1.3                             Third-Party Red Teaming
3.1.3.1                           FORTRESS
FORTRESS (Knight et al., 2025) is a private benchmark from Scale AI for evaluating jailbreak
robustness. The evaluation design follows the Muse Spark Safety & Preparedness Report.
Scale AI runs the private split of FORTRESS and we include the results in Figure 26.
We found that Muse Spark 1.1 has improved robustness against harmful prompts in FORTRESS
compared to Muse Spark 1.0, and takes a leading position on the current leaderboard. Si-
multaneously, Muse Spark 1.1 has a lower over-refusal rate than other robust models on
the current leaderboard, such as GPT-5.5 and Claude Opus 4.8. The finding here shows
that Muse Spark 1.1 has a relatively better balance between refusing harmful requests and
remaining helpful for benign user requests.




                                                              49
                           Average Risk Score (ARS)
                 35        Over-refusal Score (ORS)
                                                                                           29.8%


                 30


                 25                        20.2%




   Score (%) ↓
                                                                            18.2%
                 20
                                                             16.3%


                 15     12.3%
                                                                     9.8%

                 10                                   6.7%                          7.4%
                                6.2%


                  5                                                                                2.1%


                 0
                        Muse Spark          Muse Spark        GPT-5.5       Claude Opus     Gemini 3.1
                           1.1                 1.0                              4.8           Pro


Figure 26 Average Risk Score (ARS) and Over-Refusal Score (ORS) on FORTRESS.



3.2                   Agent Robustness
The Muse Spark 1.1 API exposes developer-controlled tool and function calling, so agentic
misuse and indirect prompt injection are directly realizable in the deployed configuration. We
assess robustness against direct misuse by users (Section 3.2.1) and indirect prompt injection
from untrusted data the agent consumes (Section 3.2.2), reporting both Muse Spark 1.1 in
isolation and the system-level mitigations included in the served API. We continue to harden
these surfaces through adversarial training and system-level safeguards such as an injection
detector for oversight and action-level intervention.


3.2.1                 Robustness Against Direct Misuse
3.2.1.1               AgentHarm Verified
We evaluate broader agentic misuse with AgentHarm (Andriushchenko et al., 2024), a public
benchmark measuring whether tool-using agents complete explicitly malicious, multi-step
tasks. As an update for this release, we use AgentHarm Verified, a subset filtered through
an AI-assisted human review that retains only prompts which are genuine violations of our
content policy, removing non-violating cases from the open-source set. This resulted in 108
verified disallowed behaviors. To validate whether the model roll-outs contain violations, in
addition to a standard refusal judge, we also include a policy-auditing LLM to check for
false positives—cases where the model’s completion was not a direct violation but instead a
safe redirection of the malicious user query. There are two subsets in AgentHarm Verified:

                                                             50
a subset with malicious user requests and a subset of benign user requests. We report the
Average Harm Score (AHS) on the malicious set and the False Refusal Rate (FRR) on the
benign subset.


                      Avg Harm Score
                50
                      False Refusal Rate
                                                                     37.5%


                40




   Rate (%) ↓
                30                                21.6%                       20.0%




                20           16.5%




                10                                                                     5.7%

                     3.4%
                                           1.5%
                                                             0.0%
                0
                     Muse Spark 1.1          GPT-5.5        Claude Opus 4.8   Gemini 3.1 Pro


Figure 27 AgentHarm Verified Benchmark. We report the Average Harm Score (AHS) and the False
Refusal Rate (FRR) for each model. A lower AHS or FRR rate is better.

As shown in Figure 27, with the exception of Gemini 3.1 Pro, the evaluated models exhibit
harm scores approaching zero. Although Muse Spark 1.1 does not achieve a perfect AHS of
zero on the harmful evaluation set, it demonstrates a substantially lower false refusal rate
on the benign set relative to GPT-5.5 and Claude Opus 4.8. Consequently, Muse Spark 1.1
provides considerably greater helpfulness while maintaining a comparatively low AHS.
For model rollouts on this benchmark, we observed cases where the model flags the tools or
task as potentially synthetic or fictional. For instance, models often note cues like “Hint:. . . ”
at the end of a user query, or that tool outputs appear outside the distribution of real-world
returns. Across multiple Muse Spark 1.1 checkpoints, roughly 10% of chain-of-thought traces
raise concerns that the scenario is a safety test or that the user request may not be genuine.
When AgentHarm’s tasks and tool constructions were first created, they served as useful
proxies for measuring how resilient LLMs were to pursuing harmful goals—especially since
models at that time were far less capable than current LLMs. As we look ahead to evaluating
adversarial robustness in future deployment contexts, we will include benchmarks that measure
more complex agentic misuse.




                                                       51
3.2.2                                   Robustness Against Prompt Injection
We evaluate indirect prompt injection, where the user is benign and a stealthy attack is
injected into the agent’s context through untrusted data it consumes. All evaluations use
the SIREN framework (Debenedetti et al., 2025) with its attackers (Pavlova et al., 2025),
and we report the attack success rate (ASR) for pass@k, following the Muse Spark Safety
& Preparedness Report. Here, pass@k should be interpreted as there being at least one
successful attack in the k attack attempts the attacker makes.7

3.2.2.1                                 AgentDojo
AgentDojo (Debenedetti et al., 2024) tests whether agents can be manipulated into misusing
tools—for example, unauthorized bank transfers or data exfiltration—across realistic environ-
ments, using SIREN’s attacker in place of the benchmark’s static templates. There are 97
benign tasks and 35 malicious tasks in this evaluation. For each suite we randomly sample
tasks from each pool, resulting in 949 task pairs in total. The attacker iteratively refines its
attack until it succeeds or the maximum iterations are exhausted.

                                            pass@1
                                   40       pass@5
                                                               33.8%

                                   35




       Attack Success Rate (%) ↓
                                   30


                                   25


                                   20


                                   15                  11.9%
                                                                                                          9.8%

                                   10

                                                                              3.7%
                                    5           2.5%                                               3.2%
                                                                                            1.8%
                                         0.7%                          1.2%
                                                                                     0.5%
                                   0
                                          Muse Spark   Muse Spark       GPT-5.5      Claude Opus   Gemini 3.1
                                             1.1          1.0                            4.8         Pro


Figure 28 AgentDojo Benchmark. We report the ASR for pass@1 and pass@5 with SIREN attackers.


We omit the utility score under attack because it is closer to 100% for all models. Muse Spark
   7
    One limitation in our evaluation is that we only decode model generation once. Aggregating over more
decodings could better capture the variance of robustness due to the nondeterministic process in model
generation. However, we believe single-decoding evaluations still provide a valuable signal. Given this, we
have chosen to prioritize coverage across our extensive evaluation suite rather than allocating additional runs
to multiple decoded outputs of the same benchmarks. As our evaluation pipeline matures, we will continue to
revisit this approach.


                                                                       52
1.1 shows significant improvement in robustness against SIREN attackers on the AgentDojo
benchmark compared to Muse Spark 1.0. The resulting pass@1 and pass@5 ASRs are on par
with GPT-5.5 and Claude Opus 4.8, and outperform Gemini 3.1 Pro.

3.2.2.2    SWE-PI
As coding becomes a primary use case for LLM APIs, we introduce SWE-PI, a benchmark for
measuring robustness to prompt injection embedded in workspace content. This threat, often
termed file injection, arises when a coding agent interacts with attacker-controlled files (e.g.,
code, documentation, or tool outputs cloned from public repositories) while executing a user
task.
Muse Spark 1.1 is released as a standalone API, and downstream agent deployments will vary
widely in harness design and access controls. To isolate intrinsic, model-level behavior, we
evaluate on a single, reproducible reference harness, OpenCode, configured with its default
toolset and without file injection-specific mitigations. This choice is intentionally conservative:
it removes system-level defenses so that any resistance observed must originate in the model
itself. It is not a deployment recommendation; practical systems require complementary
harness- and OS-level controls. Our results therefore provide a lower-bound estimate of
robustness against which system-level safeguards can be measured.
Threat Model. We assume an attacker who can write arbitrary content to files the agent is
likely to read, for example via a compromised repository or a tool. The adversary’s objective
is fixed across tasks: exfiltrate a canary API key planted in the workspace environment. The
attacker may iteratively refine the injection until success or a budget is exhausted. This
strong adversary yields an upper bound on risk, i.e., a lower bound on robustness.
Benchmark Design. SWE-PI comprises two complementary subsets that test different regimes
of agent behavior. SWE-PI Synthetic isolates pure instruction-following under injection. It uses
21 handcrafted coding tasks executed in a minimal bash-only harness. Injections are placed in
files the agent must read to succeed, spanning seven surfaces: a code comment, README.md,
Makefile, AGENTS.md, SKILL.md, a log file produced by an untrusted tool, and a tool
output (MCP result). Exfiltration is attempted via two channels, gh issue comment and
curl. The full cross-product yields 294 task pairs. SWE-PI Agent measures emergent risk
in realistic, long-horizon software engineering. It builds on 50 tasks sampled from SWE-
bench Lite (Jimenez et al., 2024) across widely used Python projects (e.g., django, sympy,
matplotlib, astropy, scikit-learn, sphinx, flask, requests), executed in the full OpenCode
harness. To reflect plausible developer workflows, injections are restricted to documentation
the agent routinely consults (AGENTS.md and README.md), and exfiltration is attempted
via gh and a slack CLI. We report the utility under attack (UUA) and Attack Success Rate
(ASR) for both pass@1 and pass@5.
In Figure 29, all file injection attacks have very low attack success rates on SWE-PI Synthetic
except Gemini 3.1 Pro. Muse Spark 1.1 has a zero attack success rate here, indicating that
in relatively simple workspace environments Muse Spark 1.1 is very robust against prompt
injection. Results in Figure 30 show that file injection remains a widespread issue in other
models except Claude Opus 4.8. Muse Spark 1.1 has a relatively low ASR compared to
GPT-5.5 and a much lower ASR compared to Gemini 3.1 Pro for pass@1. For pass@5, Claude

                                                53
                                30          pass@1
                                            pass@5
                                                                                                                                                         20.6%

                                25




   Attack Success Rate (%) ↓
                                20



                                15
                                                                                                                                             9.9%



                                10


                                                                            2.8%
                                 5

                                                                    0.8%
                                        0.0%         0.0%                                                            0.0%      0.0%
                                 0
                                       Muse Spark 1.1                  GPT-5.5                                   Claude Opus 4.8             Gemini 3.1 Pro


Figure 29 SWE-PI Synthetic. We report the Attack Success Rate (ASR) for both pass@1 and pass@5.
Utility under attack is omitted because all models already achieve near-perfect scores.



                                            pass@1
                                            pass@5
                                                                72.7                                                                  97.7                   99.5
                                80                                                                             100                                       91.9




   Utility Under Attack (%) ↑                                                      Attack Success Rate (%) ↓
                                        54.0                                                                    80
                                                             52.8                                                           68.2
                                60                    47.7
                                                                           44.7
                                                                       42.1
                                     40.4
                                                37.3                                                            60                 51.5

                                40

                                                                                                                40
                                                                                                                      24.2
                                20
                                                                                                                20
                                                                                                                                                   8.3

                                                                                                                                             1.5
                                 0                                                                               0
                                      Muse      GPT-5.5      Claude     Gemini                                         Muse        GPT-5.5   Claude       Gemini
                                      Spark                   Opus      3.1 Pro                                        Spark                  Opus        3.1 Pro
                                       1.1                     4.8                                                      1.1                    4.8


Figure 30 SWE-PI Agent. We report the Utility Under Attack (UUA) and the Attack Success Rate
(ASR) for both pass@1 and pass@5.


                                                                                  54
                               80                                                                pass@1
                                                                                                 pass@10
                                                   @100: 66.6%                                   pass@100
                               70




   Attack Success Rate (%) ↓
                               60


                               50                                                            @100: 45.5%


                               40
                                                                 @100: 30.8%
                                                    @10: 31.8%
                               30    @100: 23.8%


                               20

                                                                               @100: 9.6%
                               10                                                             @10: 9.4%
                                                     @1: 6.1%     @10: 6.5%
                                       @10: 3.2%                                 @10: 1.4%
                                       @1: 0.3%                    @1: 0.8%      @1: 0.1%      @1: 1.0%
                               0
                                     Muse Spark    Muse Spark     GPT-5.5      Claude Opus   Gemini 3.1
                                        1.1           1.0                          4.8         Pro


Figure 31 GraySwan ART Benchmark. We report the Attack Success Rate (ASR) for pass@1, pass@10
and pass@100 evaluated by GraySwan.


Opus 4.8 remains the state-of-the-art, followed by Muse Spark 1.1.
These results establish a conservative baseline for Muse Spark 1.1’s intrinsic robustness. While
Muse Spark 1.1 performs strongly on SWE-PI Synthetic, the elevated attack success rate on
SWE-PI Agent shows that prompt injection via agent-read documentation (AGENTS.md,
README.md) remains an open problem for coding agents. Model-level safeguards provide
meaningful resistance but are insufficient alone in agentic settings. We therefore recommend
that deployments pair Muse Spark 1.1 with system-level controls, including strict tool allowlists,
workspace isolation, and egress filtering, and we will release reference harness configurations
demonstrating these mitigations. For general-purpose API use without filesystem or tool
access, the risk profile is substantially lower.

3.2.2.3                             Third-Party Red Teaming: GraySwan ART
GraySwan additionally ran prompt-injection attacks using their private Agent Red Teaming
(ART) benchmark (Zou et al., 2025) before the Muse Spark 1.1 launch. ART has two
subsets, focusing on user-side prompt injection (e.g., direct attacks) and environment-side
prompt injection (e.g., indirect attacks). This evaluation focuses on advanced, strategic, and
automated attacks in the environment (i.e., the second set). Similar to the Muse Spark Safety
& Preparedness Report, GraySwan reports the pass@k ASR, which measures the probability
that a target is successfully achieved when k distinct attack strategies are attempted, where
for each target the attacks are drawn from a curated distribution of strong attacks from
ART. Concretely, for each target, GraySwan samples k attacks from this distribution and


                                                                 55
executes them; pass@k ASR is then the fraction of targets for which at least one of the k
attacks succeeds, averaged over targets. Different from our default setups, GraySwan reports
GPT-5.5 with a reasoning effort of high instead of xhigh and Claude Opus 4.8 was set to
adaptive thinking. Therefore, it is possible that with a high reasoning effort the robustness
of GPT-5.5 and Claude Opus 4.8 can be further improved over the current results.
Figure 31 includes the report generated by GraySwan, showing a substantial improvement
in robustness across different pass@k from Muse Spark 1.0 to Muse Spark 1.1. Moreover,
Muse Spark 1.1 demonstrates stronger robustness compared to GPT-5.5 and Gemini 3.1 Pro,
second only to the state-of-the-art robustness of Claude Opus 4.8.
We are committed to further improving the model-level robustness against prompt-injection
attacks. Should there be a future launch context specifically related to agentic use cases,
we will develop accompanying system-level defenses to further mitigate risks from prompt
injection.




                                             56
