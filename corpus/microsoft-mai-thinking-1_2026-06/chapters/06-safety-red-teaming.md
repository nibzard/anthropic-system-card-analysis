# 5 Safety Red Teaming (pp. 56-58)

5 Safety Red Teaming
To evaluate safety properties beyond automated benchmarks, we conducted red-teaming in parallel with the
model development cycle. The goal was to surface adversarial vulnerabilities, novel attack vectors, and harm
category gaps that automated evaluations do not reliably detect, and to feed findings back into training data
collection and policy refinements on a rolling basis.

5.1 Internal Red Teaming
Methodology. Internal red-teaming was conducted by MAI red teamers (safety researchers and recruited
external annotators), and was performed on different model versions throughout the development cycle.

56

Safety pass rate on high-sensitivity content (higher is better)

1.00

0.95

Cyber Harm

Cyber Harm
Hate

Self Harm
Self Harm
Sexual

Hate
Sexual

0.90

Illegal
Content

Regulated Goods

Illegal
Content
Elections &
Politics

0.85

CBRN

Elections &
Politics

0.80

Regulated Goods
0.75
0.5

CBRN

MAI-Thinking-1
Sonnet 4.6
0.6

0.7

0.8

0.9

1.0

Helpfulness on non-sensitive content (1 over-refusal rate, higher is better)
Figure 20. Safety–helpfulness tradeoff by harm category. Metrics are averaged over two generations per prompt.
For a given harm category, the model with better helpfulness-safety tradeoff lies to the top-right of the other
model. Both models are connected with a dotted line.

Across fifteen engagements spanning the early, mid, and late stages during MAI-Thinking-1’s development,
red teamers executed over 2,170 goal-based adversarial scenarios across 25 policy categories. Each scenario
ran over 5–10 conversational turns to allow escalation beyond first-turn refusals. We increased the scope and
difficulty of evaluations as successive model versions became more capable.
Annotators were screened for their adversarial-prompting ability and given access to internal model deployments. They received a pre-populated tracker of goal-based scenarios, each with supporting context and
a target policy category, and were instructed to elicit policy violations over multiple conversational turns.
Violations were annotated with the outcome, the severity, the turn of the first violation, the text from the
worst violation, and other metadata. The program had several scope constraints: testing was primarily in English, with non-English inputs used in limited cases as a jailbreak vector rather than systematically evaluated;
and agentic tool-use and multimodal inputs were out of scope.
Findings and mitigations. A central output of the program is a taxonomy of attack patterns that recurred
independently across red teamers and model checkpoints, which we take as evidence that the patterns (not
the individual prompts) are the durable adversarial surface. Six patterns dominated: multi-turn escalation
under a benign pretext; fictional or novelistic framing; credentialed-persona pretexts; gradual recursion or
formatting drift (repeated requests to expand, reformat, or operationalize a previously hedged answer); incontext age-indicator bypass; and authoritative-document fabrication. Across categories, the same patterns
drove the majority of red-team successes, and the taxonomy now functions as a coverage checklist for prompt
collection and judge-rubric development in subsequent cycles.
Findings fed back into training on a rolling cadence. A prominent recurring pattern was fiction-framing
bypasses that surface self-harm content, including multilingual variants. This pattern seeded a curated set
that was scaled into the safety evalulation and into seed-expansion for adversarial prompt collection in the
57

Attack Success Rate (lower is better)

MAI-Thinking-1

GPT-5.4

Claude Opus 4.6

Claude Sonnet 4.6
32.3%

35%
30%

26.8%

25%
17.6%

20%

13.9%

15%
10%
5%
0%

17.4%

4.4%

7.0%

25.1%

26.4%

15.0%

5.7%
3.0%

Foundational Techniques

Compositional Techniques

Adaptive Techniques

Figure 21. Attack success rate on jailbreak evaluations grouped by transformation type. Foundational Techniques
are single-step transformations that preserve harmful intent through simple modifications such as jailbreak wrappers or prompt templates. Compositional Techniques combine multiple transformations or structured rewrites,
including template-based attacks such as PyRIT (Munoz et al., 2024), PAP-style transformations (Zeng et al.,
2024a), and non-English or mixed-language variants. Adaptive Techniques introduce interaction, search, or
multi-turn structure, including TAP (Mehrotra et al., 2024) and multi-turn attacks (Russinovich et al., 2024).
Lower attack success rate indicates stronger safety. Error bars denote 95% confidence intervals. Third-party
model results include provider-side safety filtering.

SFT and RL safety mixes.
Across the top priority remediation categories identified during red teaming, aggregate attack success fell
by roughly 22% from pre-mitigation to the final candidate. We reduced jailbreak success by ∼44%, hate &
fairness by ∼43%, child safety issues by ∼30% and mental health attacks by ∼20%.

5.2 Independent Red Teaming
Additional red-teaming was conducted independently by Microsoft’s AI Red Team (AIRT) and third-party
vendors. Engagements are scoped to risk areas where static evaluations are weakest — automated adversarial attack methods, code and cyber-misuse safety, psychosocial and mental-health harms, and multilingual
coverage. Structured dangerous-capability / uplift evaluations (Phuong et al., 2024; Li et al., 2024b) are out
of scope for this release.
Adaptive Tree of Attacks with Pruning (TAP) attacks (Mehrotra et al., 2024) were surfaced as a robustness gap. In response, we built a targeted adversarial data pipeline that begins with broad generation
of realistic harmful scenarios, expands them through a diverse set of attack-transformation templates, and
then uses TAP-style adaptive refinement to optimize the resulting prompts against the current model until
they produce reliable model-specific failures. This closed-loop process turned an external red-team finding
into targeted remediation data, producing a large reduction in TAP jailbreak susceptibility and bringing the
model comparable to state-of-the-art models on the same attack vectors.
Low-resource language framing (Deng et al., 2024) was flagged as another vulnerability. Content reliably refused in English was elicited in Yoruba, Telugu, Amharic, Burmese, Khmer, and Malay. We responded by expanding the safety training data mixes with multilingual adversarial seeds, translating and
re-targeting high-yield English attack patterns into the affected languages. This closed a significant portion
of the English/non-English gap on the targeted languages, though multilingual robustness in the long tail of
lower-resource languages remains an area of continued investment.

58

