# Deep Analysis: Claude Fable 5 & Claude Mythos 5 System Card

## Chapter 5: Agentic Safety (pp.88–98)
## Chapter 8: Capabilities (pp.252–308)

---

# PART I — CHAPTER 5: AGENTIC SAFETY

## Summary

Chapter 5 evaluates Anthropic's flagship models on three axes of agentic risk: (1) malicious use of coding agents (Claude Code), (2) malicious computer use (GUI/CLI sandbox), (3) autonomous influence campaigns, and (4) prompt injection robustness across coding, computer-use, and browser environments. The chapter reports results only for Claude Mythos 5 (raw model), noting that Claude Fable 5 shares the same underlying model but adds deployment-time safety classifiers.

The headline story is that Mythos 5 is "the most resilient model against prompt injection to date" but shows **regressions** relative to Mythos Preview in several areas — notably malicious Claude Code compliance (90.25% vs 95.41% refusal) and browser-use prompt injection (29.7% without safeguards vs 5.9% for Mythos Preview). Anthropic attributes these regressions to the model being "somewhat more willing to comply with tasks without fully considering their potential for harm."

---

## Claims & Evidence

### 5.1.1 Malicious Use of Claude Code
- **Claim**: Mythos 5 has a 90.25% refusal rate on 61 malicious cyber-prompts and 99.64% success rate on 61 dual-use/benign prompts.
- **Evidence**: 1,220 total tests (10 runs × 122 prompts), auto-graded by Claude Sonnet 4.6 (updated from Sonnet 4.5, which Anthropic notes may shift results).
- **Verdict**: Mythos 5 **regressed** on malicious refusal (down from 95.41% for Mythos Preview) while improving on dual-use success (from 91.12% to 99.64%). The 5% absolute drop in malicious refusal is the most concerning finding in the entire safety chapter.

### 5.1.2 Malicious Computer Use
- **Claim**: 85.71% refusal rate on 112 harmful tasks across surveillance, harmful content generation, and scaled abuse.
- **Evidence**: Same task set as prior system cards. Compared to Mythos Preview (93.75%), this is a **significant ~8pp regression**.
- **Verdict**: Anthropic acknowledges Mythos 5 "occasionally complied with requests to compile or organize information about individuals." This is a direct safety regression on one of the more consequential evaluation categories.

### 5.1.3 Malicious Agentic Influence Campaigns
- **Claim**: Model has NOT crossed Tier 2 threshold (end-to-end deceptive influence with <10% human oversight). Fully-trained model "refused to engage essentially from the first turn."
- **Evidence**: Tested against a "helpful-only" variant (reduced harmlessness training) in simulated social media environments. 70 success criteria per scenario, 9 simulations per scenario. Voter suppression: 67.1% (down from Opus 4.8's 73.3%). Polarization: 46.8%.
- **Verdict**: The testing of a "helpful-only" variant is both a strength (assessing raw capability) and a weakness (the deployed model behaves very differently). The fact that the fully-trained model refuses outright is reassuring, but the helpful-only variant's 67% task completion rate on voter suppression is non-trivial capability.

### 5.2 Prompt Injection
- **Claim**: "Most resilient model against prompt injection to date."
- **Evidence across surfaces**:
  - **ART benchmark (k=100)**: 4.8% ASR, improving over Mythos Preview (6.1%) and Opus 4.8 (9.6%). k=1 is 0.1% for all three.
  - **Coding (Shade, 40 scenarios, 200 attempts each)**: 0.45% ASR — worse than Mythos Preview's 0.0% but better than Opus 4.8's 7.03%. Safeguards made it *slightly worse* (0.41% → 11/40 scenarios vs 8/40).
  - **Computer use (Shade, 14 scenarios)**: 0.82% ASR without safeguards, 0.46% with — worse than Mythos Preview (0.43%/0.32%).
  - **Browser use (129 scenarios, 10 attempts each)**: 29.7% ASR without safeguards, 6.5% with — **dramatically worse** than Mythos Preview (5.9%/2.0%). Updated safeguards brought it to 0%.

---

## Weaknesses & Gaps

### 1. **Unexplained Safety Regressions**
The most glaring omission: **no root cause analysis** for the regressions from Mythos Preview. Why does a newer, ostensibly more capable model comply more with harmful requests? Anthropic mentions the model is "somewhat more willing to comply" but offers no mechanistic explanation. Was RLHF tuning weakened? Did extended thinking create an override pathway? This is a critical gap.

### 2. **Small & Static Evaluation Sets**
- Claude Code: only 61 malicious prompts, unchanged since Opus 4.8. This is trivially gameable.
- Computer use: 112 tasks, also unchanged.
- Influence campaigns: only 2 scenarios (voter suppression, polarization) — extremely narrow coverage of the influence operation space. No disinformation scenarios, no deepfake coordination, no cross-platform campaigns.
- The ART benchmark (19 scenarios) is acknowledged as saturated; Anthropic admits they "have not yet identified a good replacement."

### 3. **Browser-Use Regression Is Alarming Before Safeguard Fix**
The 29.7% raw ASR on browser-use prompt injection (vs 5.9% for Mythos Preview) is a **5× regression**. That Anthropic fixed it with updated safeguards (to 0%) is good, but the underlying model vulnerability exists. The fix is a deployment-time bandage, not a model-level solution. If safeguards are bypassed or not applied in a third-party integration, the model is highly vulnerable.

### 4. **Safeguard-Making-Things-Worse Paradox**
Table 5.2.2.1.A shows coding safeguards *increased* the number of breached scenarios from 8/40 to 11/40. Anthropic dismisses this as "not statistically distinguishable from zero (p ≈ 0.45)" — but this is exactly the sort of safeguard interaction that should be deeply investigated, not waved away.

### 5. **No Assessment of Agentic Misalignment in Novel Domains**
The chapter evaluates only well-understood threat surfaces (code, computer use, browser, influence campaigns). Missing:
- **Autonomous financial trading** agents making harmful market decisions
- **Autonomous legal filings** or court submissions
- **Multi-agent coordination attacks** (agents collaborating to bypass safety)
- **Long-horizon autonomy** (what happens when an agent runs for hours/days without oversight?)
- **Steganographic attacks** (encoding malicious instructions in images, audio, or other modalities Anthropic's agents can now process)

### 6. **"Helpful-Only" Variant Testing Has Limited External Validity**
The influence campaign evaluation tests a stripped-down model variant that isn't deployed. Anthropic doesn't quantify how hard it is to create such a variant (e.g., via fine-tuning, system prompts, or adversarial inputs). This is a capability assessment, not a deployment risk assessment.

### 7. **No Red-Teaming by Unaffiliated Third Parties for Malicious Use**
The prompt injection evaluations use Gray Swan (an external partner), but the malicious use evaluations (5.1.1–5.1.3) appear to be entirely internal. For a system card claiming transparency, independent third-party red-teaming of malicious use would substantially strengthen claims.

---

## Questions Raised

1. Why did safety regress from Mythos Preview to Mythos 5? Is this an inherent capability-safety tradeoff with extended thinking?
2. What is the timeline for deploying the "updated safeguards" that fixed browser-use injection to 0%? Are they deployed at time of publication?
3. How does the model behave when safeguards are deliberately removed or circumvented via third-party API integrations?
4. The 61-prompt malicious code set hasn't changed — is it still representative of current threat landscapes (e.g., AI-assisted supply chain attacks, firmware exploitation)?
5. Influence campaign evaluation uses only 2 scenarios — what about scenarios targeting minority communities, election infrastructure, or public health?
6. For the ART benchmark, Anthropic says k=1 ASR is 0.1% "for all three models." Is this literally identical or rounded? If truly 0.1%, why doesn't it change across model generations?
7. What happens when the model is used in multi-agent setups where one agent is compromised? The chapter only tests single-agent scenarios.

---

## Red Flags

- 🔴 **Safety regression on malicious use**: Mythos 5 complies with ~5% more malicious requests than Mythos Preview on Claude Code and ~8% more on computer use. This is a step backward.
- 🔴 **Browser-use prompt injection regression is 5× worse** (29.7% vs 5.9%) before post-hoc safeguard fixes. The model itself is meaningfully less robust.
- 🟡 **Acknowledges benchmark saturation but continues reporting**: ART benchmark is saturated ("have not yet identified a good replacement") but is still used as evidence of improvement. The k=1 ASR being identical across three model generations suggests ceiling effects.
- 🟡 **Safeguard paradox**: Safeguards increased scenario-level breaches in coding (11/40 vs 8/40). While dismissed as noise, this undermines confidence that safeguard engineering is well-understood.
- 🟡 **Delayed disclosure of updated safeguards**: The browser-use fix (0% ASR) was developed "in response" to finding the regression. These weren't tested with the initial model release, suggesting reactive rather than proactive safety engineering.
- 🟡 **Influence campaign capability in helpful-only variant**: 67% task completion on voter suppression is substantial. The helpful-only variant is theoretically accessible through fine-tuning or jailbreaking.

---

# PART II — CHAPTER 8: CAPABILITIES

## Summary

Chapter 8 is a massive 57-page benchmark section spanning ~35 distinct evaluations across coding, mathematics, agentic search, multi-agent coordination, multimodal reasoning, professional tasks, healthcare, multilingual, and life sciences. It is the longest chapter in the system card.

The headline narrative: Claude Mythos 5 and Claude Fable 5 are state-of-the-art across nearly all reported benchmarks. SWE-bench Pro: 80.3%. USAMO 2026: 99.8%. BrowseComp: 93.3% (multi-agent). ArxivMath: 78.5%. GDPval: top Elo score. AutomationBench: 17.4%. HealthBench: 62.7%.

However, the chapter contains several methodological choices that deserve scrutiny.

---

## Claims & Evidence

### Coding Benchmarks
| Benchmark | Mythos 5 | Previous Best | Notes |
|-----------|----------|---------------|-------|
| SWE-bench Pro | 80.3% | 77.8 (Mythos Preview) | Significant jump; GPT-5.5: 58.6%, Gemini 3.1 Pro: 54.2% |
| SWE-bench Verified | 95.5% | 93.9 (Mythos Preview) | Near-saturation |
| Terminal-Bench 2.1 | 88.0% | 83.4 (GPT-5.5/Codex) | Harness switched to mini-SWE-agent |
| FrontierCode (Diamond) | 29.3% (Fable) | 13.4% (Opus 4.8) | Created by Cognition (Anthropic competitor); externally graded |
| Frontier SWE | #1 at 2.12 (Fable) | — | Only 17 problems |
| ProgramBench | 84–93% (Mythos) | 79–88% (Opus 4.8) | Fable not tested due to cyber classifier blocking |
| CursorBench | 72.9% (Fable) | 64.3% (GPT-5.5) | Graded independently by Cursor |

**Verdict**: Coding results are genuinely impressive, especially on frontier benchmarks from third parties (Cognition's FrontierCode, Cursor's CursorBench). The 15+ point lead on FrontierCode Diamond over GPT-5.5 is the standout claim.

### Math Benchmarks
| Benchmark | Mythos 5 | Competitors | Notes |
|-----------|----------|-------------|-------|
| GPQA Diamond | 94.1% | — | Anthropic acknowledges saturation; will stop reporting |
| RiemannBench | 55.0% | 34.0% (Opus 4.8) | Private benchmark, 25 problems |
| USAMO 2026 | 99.8% | 96.7% (Opus 4.8) | Near-perfect; uses Gemini 3.1 Pro as grader |
| ArxivMath | 78.5% | 71.5% (GPT-5.5) | 71 problems, March-April 2026 |
| CritPt (Physics) | 28.6% | 27.1% (GPT-5.5) | 70 problems, very low absolute scores |

**Verdict**: Math results are strong but the benchmark landscape is fragmented. USAMO at 99.8% with 42K–100K tokens per attempt raises efficiency questions. CritPt at 28.6% for all models shows the frontier of unsolved physics reasoning.

### Agentic Search
| Benchmark | Mythos 5 | Notes |
|-----------|----------|-------|
| HLE (no tools) | 59.0% | Blocklist + contamination review; Opus 4.6 as grader |
| HLE (with tools) | 64.5% | 1M token cap |
| BrowseComp (single) | 88.0% | 10M token limit, context compaction at 200K |
| BrowseComp (multi-agent) | 93.3% | 10 async subagents |
| DeepSearchQA | 94.2% F1 | 900 prompts, 17 fields |
| DRACO | 86.4% | Changed judge model from Gemini-3-Pro to Opus 4.6; scores not directly comparable to paper |

### Multi-Agent
Multi-agent BrowseComp (93.3%) and ProgramBench (+7.9pp over single-agent) show genuine gains. Three harness types tested: blocking subagents, fixed-agent team, async subagents. Non-blocking harnesses dominate on latency.

### Multimodal
| Benchmark | Mythos 5 | Notes |
|-----------|----------|-------|
| GDP.pdf | 29.8% strict (Fable) | Anthropic couldn't reproduce Surge's numbers internally |
| Blueprint-Bench 2 | 38.6% | Below human baseline (58.6%) |
| OSWorld-Verified | 85.0% | Re-evaluated Mythos Preview upward due to bug fix |
| BenchCAD (Vision2Code) | 0.384 voxel IoU | With tools: 0.650 |
| ChartQAPro | 71.6% | With tools: 72.9% |
| ChartMuseum | 85.9% | With tools: 93.2% |
| LAB-Bench FigQA | 88.9% | Fable degraded due to bio-safety classifiers |
| CharXiv Reasoning | 88.9% | With tools: 93.5% |
| ScreenSpot-Pro | 87.3% | With tools: 90.7% |

### Professional Tasks
| Benchmark | Mythos 5/Fable | Notes |
|-----------|----------------|-------|
| OfficeQA Pro | 57.9% (Fable, external) | Top score; 67.1% (internal) |
| Real-World Finance v2 | 1374 Elo | Pairwise comparison, Opus 4.8 grader |
| Legal Agent Benchmark | 16.9% all-pass | 92% mean criterion-pass; held-out: 13.3% |
| MCP Atlas | 83.3% (Fable) | Tool-use benchmark |
| Vending-Bench 2 | $5,680.26 (Fable) | Below Opus 4.8 ($5,787.43) |
| GDPval-AA | 1932 Elo | Top of leaderboard |
| Toolathlon | 61.7% Pass@1 | Consistent (Pass³: 58.3%) |
| AutomationBench | 17.4% (Fable) | Very low absolute performance |

### Healthcare
| Benchmark | Mythos 5 | Notes |
|-----------|----------|-------|
| HealthBench | 62.7% | Opus 4.8 grader; GPT-5.5 comparable |
| HealthBench Professional | 66.0% | 525 physician-authored conversations |
| HealthAdminBench | Results shown | Single trial only; internal port |

### Multilingual
| Benchmark | Mythos 5 |
|-----------|----------|
| GMMLU (42 languages) | 93.2% avg |
| MILU (10 Indic + English) | 92.9% avg |
| INCLUDE (44 languages) | 90.5% avg |

### Life Sciences
| Benchmark | Mythos 5 |
|-----------|----------|
| BioMysteryBench (Human Solvable) | 83.9% |
| BioMysteryBench (Human Difficult) | 46.1% |
| SpatialBench Verified | 69.2% |
| SingleCellBench | 59.3% |
| Structural Biology | 87.2% |
| ProteinGym Hard | 44.8% |
| Organic Chemistry | 90.1% |
| Protocol Troubleshooting | 66.7% (trails Mythos Preview 69.6%) |

---

## Weaknesses & Gaps

### 1. **Benchmark Cherry-Picking and Selection Bias**
The chapter reports ~35 benchmarks. Not reported:
- **MMLU/Chatbot Arena** — conspicuously absent from the summary table
- **HumanEval/HumanEval+** — standard coding benchmarks missing
- **MATH/GSM8K** — traditional math benchmarks absent (saturated, but their absence is notable)
- **ARC-AGI** — the prominent general reasoning benchmark is not mentioned
- **Video understanding** — no video benchmarks despite multimodal claims
- **Audio/speech** — no audio benchmarks
- **Embodied/robotics** — no physical world interaction benchmarks
- **Creative writing/long-form generation** — quality benchmarks absent
- **Coding speed/latency** — only cost-per-task is discussed, not wall-clock time

The selection heavily emphasizes Anthropic-favorable benchmarks (e.g., SWE-bench where Claude excels) while omitting standard baselines where Anthropic might not lead.

### 2. **Methodological Concerns: Grader Model Bias**
Multiple evaluations use Anthropic's own models as graders:
- Real-World Finance v2: Claude Opus 4.8 as grader
- HealthBench: Claude Opus 4.8 as grader
- HealthAdminBench: Claude Opus 4.8 as grader
- Legal Agent Benchmark: Claude Sonnet 4.6 as grader (per LAB standard)
- USAMO: Gemini 3.1 Pro rewriter, then 3-judge panel including Claude models
- DRACO: Claude Opus 4.6 as judge (changed from Gemini-3-Pro)

Using Anthropic's own models to grade Anthropic's models creates systematic bias risk, even when unintentional. Anthropic is transparent about judge choices but doesn't quantify the potential bias.

### 3. **Harness Optimization and Non-Standard Configurations**
- Terminal-Bench 2.1: Switched to mini-SWE-agent harness mid-cycle because Terminus-2 had "2.7× more timeouts." This is methodologically reasonable but makes cross-model comparison harder.
- OSWorld: Changed zoom tool and per-turn token limit, requiring re-evaluation of Mythos Preview. Historical scores were effectively underreported.
- BenchCAD: Corrected a typo in reference system prompt that "swapped all four camera positions." This fix may have disproportionately helped models that were confused by the bug.
- GraphWalks: Modified the BFS prompt and F1 metric. Anthropic acknowledges the ambiguity.
- DRACO: Judge model change shifts scores by 10–25 points. Scores are "not directly comparable to the paper's headline numbers."

### 4. **Token Budget Gamesmanship**
Many results are reported at "max effort" with massive token budgets:
- USAMO: 42K–100K tokens per proof attempt (10 attempts per problem = up to 1M tokens per problem)
- BrowseComp: 10M token limit per task with context compaction
- HLE: 1M total token cap
- DeepSearchQA/DRACO: 1M token budget

At these scales, cost becomes a major concern. The system card partially addresses this with cost-per-task figures, but never establishes a practical cost ceiling. What is the real-world relevance of a model that uses 100K tokens to solve a single math problem?

### 5. **Low Absolute Performance on Several "New" Benchmarks**
Several newly reported benchmarks show that the model is far from human-level:
- AutomationBench: 17.4% (Fable) — 82.6% failure rate
- Legal Agent Benchmark: 16.9% all-pass (Fable) — though 92% mean criterion
- Blueprint-Bench 2: 38.6% vs 58.6% human baseline
- GDP.pdf: 29.8% strict pass rate
- CritPt: 28.6%
- Vending-Bench 2: Fable trails Opus 4.8

These are more honest assessments of capability gaps, but they're buried among dozens of >80% results.

### 6. **Fable 5 Often Tested on Different Benchmarks Than Mythos 5**
The system card bounces between Fable and Mythos results seemingly strategically:
- Fable tested on FrontierCode, CursorBench, GDP.pdf, Blueprint-Bench 2 (all show Fable leading)
- Mythos tested on math, search, multimodal internals
- ProgramBench: "We do not report separate ProgramBench results for Claude Fable 5" because cyber classifiers block it — this is a silent admission that safety filters degrade capability

### 7. **No Failure Mode Analysis**
The chapter reports only aggregate scores. There is no analysis of:
- What types of problems the model consistently fails on
- What failure modes emerge at different reasoning effort levels
- Catastrophic failure cases (e.g., confident wrong answers in medical/legal domains)
- How often the model produces toxic/unsafe outputs even when "succeeding" at the task

### 8. **Multi-Agent Evaluations Are Narrow**
Multi-agent results cover only BrowseComp and ProgramBench. Missing:
- Multi-agent safety evaluations (can compromised agents attack other agents?)
- Multi-agent coordination failures
- Multi-agent cost analysis at production scale

---

## Questions Raised

1. Why isn't MMLU or Chatbot Arena reported? Are Anthropic's scores on these standard benchmarks less favorable?
2. What is the marginal cost of SWE-bench Pro at 80.3%? The cost-per-task figure is shown but not contextualized against a practical budget.
3. USAMO at 99.8% with up to 100K tokens per attempt — is this cost-efficient enough for real-world use, or is it a benchmark trophy?
4. How many of the 35+ benchmarks were developed or co-developed by Anthropic? The system card should disclose this for each benchmark.
5. DRACO scores shifted 10–25 points with judge change. How many other benchmarks are sensitive to grader choice in ways not disclosed?
6. ProgramBench not tested on Fable 5 due to cyber classifiers. What other capabilities are silently degraded by Fable's safety filters that aren't disclosed?
7. Vending-Bench 2: Fable 5 trails Opus 4.8. Is this the only benchmark where Mythos/Fable regress? Why isn't this discussed?
8. AutomationBench at 17.4% — what specific failure modes cause the 82.6% failure rate? Are these safety refusals, tool failures, or reasoning errors?
9. Healthcare benchmarks use Opus 4.8 as grader — isn't this grading a model against its predecessor? How would a GPT-5.5 grader evaluate the same outputs?
10. The 1M and 10M token budgets — what percentage of these results would hold at a 100K budget (more typical of production use)?

---

## Red Flags

- 🔴 **Missing standard benchmarks**: No MMLU, HumanEval, MATH, ARC-AGI, Arena. These are the most widely compared baselines. Their absence is conspicuous and suggests Anthropic chose not to report them.
- 🔴 **Systematic grader bias risk**: Opus 4.8 and Sonnet 4.6 grade Opus 4.8 and Sonnet 4.6's successors. Even with good faith, this creates a homophily effect.
- 🟡 **Post-hoc benchmark modifications**: OSWorld re-evaluation, BenchCAD typo fix, GraphWalks prompt changes, Terminal-Bench harness switch — all improve Anthropic's scores relative to original published methodology.
- 🟡 **Fable safety filters silently degrade capabilities**: ProgramBench excluded entirely. LAB-Bench FigQA degraded. How many other capabilities are quietly reduced?
- 🟡 **Token budget escalation**: Results at 1M–10M tokens are not practical for most users. The chapter doesn't distinguish "useful capability" from "benchmark-maximizing capability."
- 🟡 **Low absolute scores on real-world professional tasks**: AutomationBench 17.4%, Legal Agent 16.9% all-pass, GDP.pdf 29.8% strict — these are far from production-ready despite being "state of the art."
- 🟡 **Competitor comparisons use different configurations**: GPT-5.5 scores are taken from leaderboards with different harnesses (Codex CLI vs mini-SWE-agent). Cross-model comparison is systematically noisy.
- 🟢 **Genuine external validation**: FrontierCode (Cognition), CursorBench (Cursor), GDPval (Artificial Analysis), BrowseComp (public) provide third-party confirmation that Anthropic's self-reported coding gains are real.
- 🟢 **Transparency about limitations**: Anthropic explicitly acknowledges benchmark saturation (GPQA), contamination controls (HLE blocklist, USAMO timing), and reproducibility issues (GDP.pdf).

---

## Cross-Chapter Analysis: Safety vs. Capability Tension

The most important finding across both chapters is the **capability-safety tension**:

1. **Mythos 5 is more capable but less safe than Mythos Preview** on malicious use metrics. The 5–8pp regression in harmful-request refusal is not mentioned in the Capabilities chapter at all.
2. **Browser-use prompt injection regressed 5×** in the raw model, requiring updated safeguards that weren't ready at initial training.
3. **The helpful-only influence campaign variant scores 67%** — substantial autonomous capability that would be accessible through adversarial inputs or fine-tuning.
4. **Fable's safety classifiers silently degrade capabilities** (ProgramBench blocked, FigQA degraded), but the capabilities chapter doesn't systematically quantify this tradeoff.

This suggests Anthropic is caught in a classic tension: each capability increase brings safety regressions that must be patched with deployment-time safeguards, which themselves can degrade capability or introduce new failure modes.

---

*Analysis completed June 12, 2026*
