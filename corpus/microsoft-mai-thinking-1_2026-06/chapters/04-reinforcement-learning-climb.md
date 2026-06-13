# 3 The Reinforcement Learning Climb (pp. 30-52)

3 The Reinforcement Learning Climb
Pre- and mid-training give MAI-Base-1 broad predictive competence and knowledge, but they do not specify how the model should behave, solve long-horizon tasks, or allocate inference-time computation. Our
reinforcement learning (RL) climb addresses this by optimizing the model against task-specific feedback,
allowing it to produce chains of thought (CoTs) before responding, use external tools, interact with environments, and follow preference and safety signals.
As MAI-Thinking-1 is our first in-house reasoning model, our RL climb starts from a checkpoint with no
prior exposure to reasoning traces. The model therefore has to develop its reasoning abilities from scratch,
making long-term training stability a central challenge. We enable this via three mechanisms: (i) two simple
but crucial adjustments to Group Relative Policy Optimization (GRPO, Shao et al., 2024), (ii) self-distillation
for resuming RL climbs after crashes or updates to the base policy (Sec. 3.1), and (iii) infrastructure improvements that eliminate numerical mismatch between training and inference (Sec. 3.6).
To enable parallel development, we train three domain-specific specialist models: one model for STEM
and competitive code (Sec. 3.2), one for agentic coding and tool use (Sec. 3.3), and one for helpfulness and
safety (Sec. 3.4). The RL climbs for all specialists follow the same recipe but differ in the distribution of
prompts and what the model is rewarded for. As illustrated in Fig. 12, the specialist models are subsequently

30

SWE/Agentic Climb

STEM Climb

Mid-trained
Model

Helpfulness & Safety
Climb

SWE/Agentic
Teacher
Trace Distillation SFT

STEM
Teacher

Consolidated
Model

Final Climb
MAI-Thinking-1

Helpfulness & Safety
Teacher

Figure 12. Overview of our RL climbs. We begin with MAI-Base-1 and train three specialist models using
reinforcement learning. These specialists are then distilled into a single consolidated model with simple SFT,
which undergoes a final RL stage to produce MAI-Thinking-1.

consolidated into a single model using supervised finetuning (SFT). A final lightweight RL climb turns this
consolidated model into MAI-Thinking-1, a model that performs strongly across all domains (Sec. 3.5).

3.1 Reinforcement Learning Recipe
3.1.1 RL Objective
Our reinforcement learning climb starts from a policy πθ (e.g., our mid-trained model). For a prompt q, the
rollout policy samples a group of G responses y1:G , and each response yi receives a scalar reward:
Ri = R(q, yi ).

(4)

The reward function R is domain-dependent; typically, it is either based on executing code or feedback from
a prompted AI judge or a trained reward model. We derive our training objective from GRPO (Shao et al.,
2024) with token-level policy gradient (Yu et al., 2025):


|yi |
G ∑
(
∑
(
) )
1
J (θ) = Eq∼P (Q), y1:G ∼πold  ∑G
min ri,t (θ) Ai , clip ri,t (θ), 1−ϵ, 1+ϵ Ai  ,
(5)
|y
|
i
i=1
i=1 t=1
where P (Q) is the distribution over all prompts and πold denotes the policy used to generate the rollouts. In
practice, the normalization is computed over all tokens in the global training batch (across all data-parallel
ranks), so that every token contributes equally regardless of response length. For response yi and token
position t, the importance-sampling ratio is
πθ (yi,t | q, yi,<t )
.
(6)
πold (yi,t | q, yi,<t )
(
)/
The response-level advantage Ai = Ri − mean(R1:G ) std(R1:G ) is shared across all tokens in response yi .
We apply two modifications to this objective: adaptive entropy control, which dynamically adjusts the upper clip bound to maintain a target policy entropy, and an outer ratio clip, which caps the unclipped branches
of our objective to prevent gradient-norm explosions.
ri,t (θ) =

Adaptive entropy control. Similar to Yu et al. (2025) and Mistral-AI et al. (2025), we use separate lower
and upper clip bounds. We parametrize these using a single base hyperparameter ϵ, which controls the base
trust-region width, together with an entropy-dependent relaxation k of the clipping upper bound:
(
)
tr
ri,t
(θ) = clip ri,t (θ), 1 − ϵ, (1 − ϵ)−1 + k .
31

Figure 13. Adaptive entropy control during training. Top: observed entropy Ĥ(πθ ) over 800 steps of an RL
climb with target entropy H ⋆ = 0.3. Bottom: corresponding values of k with kmax = 1.0: it is decreased when
the observed entropy exceeds the target and increased otherwise. Adjusting k provides an effective mechanism
for regulating policy entropy.

We found that the upper bound requires careful tuning to avoid exploding entropy when it is too large, or
entropy collapse when it is too low (see also Cui et al., 2025; Xi et al., 2025).
To address this, we dynamically adjust k based on the current policy’s entropy using a simple integral controller. At each training step, we estimate the target policy’s per-token entropy via an importance-weighted
estimator:
1 ∑
Ĥ(πθ ) =
− log πθ (yi,t | q, yi,<t ) · ri,t (θ) ,
(7)
|T |
(i,t)∈T

where T denotes the set of all (response index, token index) pairs in the current training batch. Given a target
entropy H ⋆ , the controller updates k with a step size δ ∈ R+ after each step:
(
(
)
)
k ← clip k + δ · sign H ⋆ − Ĥ(πθ ) , 0, kmax .
(8)
Intuitively, when entropy is too low, increasing k widens the upper clipping bound, allowing the policy
to increase the probability of alternative tokens more aggressively. When entropy is sufficiently high, k is
decreased to tighten the trust region. As illustrated in Fig. 13, this mechanism acts as an automatic entropy
regularizer without requiring an explicit entropy bonus term in the loss, which we found to underperform
the adaptive entropy mechanism.
We initialize k = 0, so that the clipping bounds 1 − ϵ and (1 − ϵ)−1 are multiplicative inverses, making
the initial clipping interval symmetric in log-ratio space. We then update k online according to the entropy
controller above.
Outer ratio clip. The GRPO objective deliberately leaves two cases unclipped: (a) advantage is negative and
the new policy assigns higher probability than the old (i.e. Ai < 0 and ri,t > 1), and (b) advantage is positive
and the new policy assigns lower probability (Ai > 0 and ri,t < 1). The original motivation (Schulman et al.,
2017) is to leave the policy unbounded when it corrects itself in the right direction, only bounding moves
that exploit the advantage estimate.

32

In practice, however, we found that these unclipped branches sometimes led to catastrophic gradientnorm spikes. We address this by adding a hard outer clip that is applied to all branches:
(
)
out
ri,t
(θ) = clip ri,t (θ), rmin , rmax ,
(9)
where rmax is set to a large value and rmin can be left unconstrained; this is similar in spirit to the dual-clip
PPO objective proposed by Ye et al. (2020).
This two-level strategy discards cases where there is an extreme discrepancy between old and new probabilities while preserving the standard trust-region behavior for ratios in the normal range. Empirically, we
found this to lead to fewer gradient-norm spikes and more stable climbing.
3.1.2 Reward Design
While our task-specific component differs across our domain-specific RL climbs, we use the same reward
decomposition throughout:
R(q, yi ) = Rtask (q, yi ) + wlang · Rlang (yi ) − wlen · Rlen (yi ).

(10)

Here, Rtask denotes the task-specific reward, Rlang is a language-consistency reward, and Rlen is a length
penalty. The coefficients wlang and wlen are scalar hyperparameters.
Language consistency reward. As context lengths increase during RL, we observe that models begin
producing foreign-language tokens within their CoTs. These mixed-language CoTs correlate with spikes
in log-probability divergence between the training and inference policies, ultimately destabilizing training.
To address this, we use a language consistency reward Rlang (yi ) similar to Guo et al. (2025). Since English
dominates our training distribution, we define language consistency with respect to English:
(
)
Rlang (yi ) = max 1 − α · nnon-english (yi ), 0 ,
(11)
where nnon-english (yi ) is the number of non-English words in the CoT of response yi and α is a per-word
penalty. In practice, we found that top-p sampling is similarly effective in preventing single, low-probability,
foreign language tokens.
Length penalty.

Following Xiang et al. (2025), we define our length penalty as:
Rlen (yi ) = ρq ·

|yi |
ℓmax

(12)

where ρq is the pass rate of problem q and ℓmax is the maximum rollout length. The penalty depends on both
response length and problem difficulty. Hard problems with low pass rates receive weaker penalties, allowing
the model to explore longer reasoning traces. Easy problems receive stronger penalties, encouraging concise
and cost-efficient reasoning by removing redundant loops and hedging behavior.
3.1.3 Sampling Strategy
We employ several sampling strategies to improve both the efficiency and stability of our RL climb. These
operate at two levels: selecting which problems to train on and controlling how rollouts are generated for
those problems.

33

A conversation between User and Assistant. The user asks a question, and the
assistant solves it. The assistant first thinks about the reasoning process in the
mind and then provides the user with the answer. The reasoning process and answer are
enclosed within <think> </think> and <answer> </answer> tags, respectively, i.e.,
<think> reasoning process here </think>
<answer> answer here </answer>.
User: {QUERY}
Assistant: <think>

Figure 14. Prompt template used for reasoning prior to the first round of self-distillation with {QUERY} being a
placeholder for the actual user query (from Guo et al. (2025)).

Problem sampling. For each problem q in the training set, we generate a group of rollouts from the current inference model. To reduce inference cost, we use an early exit strategy: we first sample Gearly < G
responses and compute their empirical pass rate, i.e. the fraction of responses with positive reward. If the
early
early pass rate lies in an acceptable range [ρearly
min , ρmax ], we sample the full G responses; otherwise the problem is discarded.
After all G responses are generated, we apply a second pass-rate filter [ρmin , ρmax ] to the full group. Only
problems whose full pass rate falls in this range are used for training. The main motivation for this second filter is to remove very low-variance groups: if almost all responses are correct or incorrect, the group
provides little useful relative learning signal.
Rollout sampling. We employ top-p sampling (Holtzman et al., 2019) using πold to sample rollouts y1:G .
We found that continuing to backpropagate through logits corresponding to tokens outside the sampled
nucleus can lead to catastrophic off-policy mismatch, causing divergence within a few training steps. To
prevent this, we exclude these tokens during training by reusing the top-p truncation mask from rollout
sampling to set the logits of all excluded tokens to −∞ prior to softmax computation, following DeepSeekAI et al. (2025b). We found that top-p masking substantially reduces policy divergence during RL training,
at the cost of additional overhead for mask storage and replay.
To improve training efficiency during the early stages of a climb, we initially cap the maximum rollout
length at 8k tokens. As training progresses, we increase this limit in powers of two until reaching the final
output length of 128k tokens. We found this length extension curriculum to significantly reduce inference
cost during the low-performance regime, where long reasoning traces are rarely required, while still allowing
the model to gradually adapt to longer contexts as its capabilities improve.
3.1.4 Self‐Distillation
Achieving strong performance from a mid-trained checkpoint requires training over a large number of RL
steps. We utilize self-distillation (Huang et al., 2022; Zelikman et al., 2022; Singh et al., 2023; Zhao et al.,
2026) to make such long-running climbs more practical. For self-distillation, we collect rollouts generated
during RL and perform SFT on a midtrained checkpoint using these rollouts. The resulting model serves as
the starting point for continuing our RL climb, while preserving capabilities discovered during previous RL
stages. We use self-distillation for several purposes:
• For our initial climb, we use domain- or task-specific prompts to elicit the target behavior; for example,
Fig. 14 shows the initial raw text prompt used for our STEM climb. Self-distillation allows us to move
from prompting to using our native chat format by simply updating the formatting of the SFT data.
• Another primary use case is to recover from occasional run failures. Early in the development of our RL
34

Figure 15. Performance on AIME 2025 (left) and a hard subset of LiveCodeBench v6 (right) during our STEM
climb. Self-distillation is indicated through ⋆ markers; different pre- and mid-trained model versions are shown
in different colors. Maximum output length throughout training is indicated at the bottom. Self-distillation is an
effective way of resetting numerics after a collapse (visible through sudden drops in performance) and changing
the base policy during our run. As we made infrastructure and algorithmic improvements throughout our climb,
self-distillation because of run collapses became less frequent.

stack – and prior to the introduction of stability improvements described in Sec. 3.6.4 – small numerical
discrepancies between inference and training would sometimes accumulate during training and cause a
climb to diverge. In such cases, self-distillation provides a simple and effective way to carryover progress
from one RL climb to the next. The alternative of resuming from a checkpoint before the collapse is often
not viable, as some instabilities are already embedded in the model parameters many steps before the actual
collapse occurs.
• As new pre- and mid-trained checkpoints become available, self-distillation allows us to carry forward the
progress of previous climbs to the next generation of models.
• During the self-distillation process, filters can be applied to reject any samples that demonstrate undesired
forms of reward hacking.
Fig. 15 illustrates how self-distillation was used in our STEM climb both to recover from numeric instabilities and to update the base policy.
Key findings and best practices. We conducted extensive ablations to understand how to best perform
self-distillation in practice. Our main findings are:
• O(1M) reasoning traces are sufficient to match teacher performance while retaining the stability benefits
of SFT. Using substantially larger datasets provides diminishing returns and risks over-constraining the
policy, narrowing its output distribution and leaving little room for exploration once RL resumes (Zheng
et al., 2024; Gao et al., 2025).
• Training on traces including those that lead to incorrect final answers performs similarly to training on
successful traces only (Gandhi et al., 2025). Since our RL runs typically produce far more than O(1M)
successful traces, we ultimately restricted training to successful traces.

35

• Using traces from later stages of the climb is important. Including traces from very early checkpoints leads
to noticeable performance degradation and requires many subsequent RL steps to recover. Generating
traces from only the final RL checkpoint results in weaker performance after resuming RL. A possible
explanation is that traces collected across a range of strong checkpoints provide greater diversity than
traces generated from a single final policy, leading to better exploration during RL. Reusing traces already
generated during RL also avoids the additional compute and time required for resampling.
• For a fixed token budget, increasing prompt diversity is more valuable than increasing the number of traces
per prompt. We also found simple random sampling to outperform several biased selection strategies,
including shortest-trace sampling and heuristic filtering approaches similar to those explored by Yang
et al. (2025).
• During self-distillation, the model can forget long-context behavior learned from mid-training, especially
when reasoning traces are collected from earlier RL runs trained with shorter maximum lengths. To mitigate this, we mix mid-training data with reasoning traces during self-distillation before length extensions.
3.1.5 Hyperparameters
Below, we report the hyperparameters typically used for both our main RL climbs across the three domainspecific models and our self-distillation runs.
RL climb. We train using AdamW with β1 = β2 = 0.95, ϵ = 10−15 , and no weight decay. We use a constant
learning rate of η = 10−6 with no warmup or decay. The global batch size is 7040 after packing, with the
maximum number of total unpacked sequences capped at 12000. Because our RL stack is fully asynchronous,
as we increase the generation length the latency of the rollouts increases while the training step times do not
increase proportionally due to many short generations. This means the longer rollouts, which are typically
the hardest problems, increase in off-policiness. To counter this, we opted to lowering the learning rate at
higher lengths to 9 × 10−7 to reduce off-policiness and increase stability. The maximum generation length
is 128k though we trained first at 8k, 16k, 32k and 64k.
For GRPO with adaptive entropy control, we set ϵ = 0.6, kmax = 2.5, step size δ = 0.25, and target
entropy H ⋆ = 0.3. For outer clipping, we set rmax = 50 and leave rmin = 0 unconstrained.
For our language consistency reward, we set wlang = 0.5 and the per-word penalty to α = 0.005. For
the length penalty, we fix wlen = 0.25 up to the 64k length extension stage. Since the penalty is normalized
by ℓmax , the effective penalty naturally weakens as the maximum length increases, allowing the model to
explore longer reasoning traces at larger token budgets. We remove the length penalty (wlen = 0) at the 128k
extension stage.
early
For problem sampling, we set G = 128 total rollouts with Gearly = 16 and [ρearly
min , ρmax ] = [0.05, 0.8].
Pass-rate filtering uses [ρmin , ρmax ] = [0.1, 0.8]. For top-p sampling, we use p = 0.97. Larger nucleus values
improve exploration but increase the infrastructure overhead of transferring sampling masks, and we found
p = 0.97 to provide a good balance between exploration and training efficiency.
We perform 5 gradient steps between inference model updates and discard any rollout whose generating
policy is more than 8 inference updates stale (i.e., 40 gradient steps behind). This slightly relaxes on-policy
freshness in exchange for substantially higher throughput. We use dropless MoE training and set the global
MoE load balancing coefficient to 1 · 10−5 .
Self‐distillation. For self-distillation SFT, we use packed sequences with a global batch size of 2, 048 and
a sequence length of 128k tokens. Optimization uses AdamW with weight decay 0.001 and a cosine learning
rate schedule. The maximum learning rate is set to 1.7 · 10−5 , the minimum learning rate to 5.2 · 10−6 , and
the learning rate warmup ratio to 2%.

36

Problem Format
Open ended

Taxonomy
56.1%

Proof

33.3%

MCQ

10.6%

0

Mathematics
13.2%
Physics
10.9%
Chemistry
Other 4.3%
Electrical Engineering 3.4%
Computer Science 2.6%
Mechanical Engineering 2.6%
Biology 1.9%
Mechanics of Materials 1.0%
Civil Engineering 0.9%
Economics 0.7%

20
40
60
Share of problems (%)

0

58.5%

20
40
60
Share of problems (%)

Figure 16. Distribution of our STEM Mix dataset by original problem format (left) and subject taxonomy (right),
where Other aggregates topics each below 0.5% of the dataset. Multiple-choice and proof problems are converted
to open-ended form during ingestion (and dropped where conversion is infeasible); we retain a small fraction of
multiple-choice problems so the model remains familiar with the format.

We carefully tune two hyperparameters during self-distillation: dropout (Srivastava et al., 2014) and the
MoE load balancing loss coefficient. We use a relatively high dropout rate of 0.15, which increases entropy
and helps prevent model collapse, improving performance in subsequent RL stages. As the data distribution
in domain-specific RL is substantially narrower than the mixtures used during pre- and mid-training, expert
selection during RL can become highly imbalanced. However, using a large load balancing coefficient during
RL also harms stable performance improvement. To address this, we use a comparatively large load balancing
coefficient 1 · 10−2 during self-distillation and a much smaller coefficient 1 · 10−5 during RL. Since the selfdistillation contexts are generated from the RL run itself and therefore follow a similar distribution, the
expert balancing effect induced during self-distillation is preserved during RL.

3.2 STEM Climb
The STEM climb is the longest of our three domain-specific RL training runs and is designed to strengthen
the model’s core reasoning abilities in single-turn problem-solving settings. It covers a broad set of STEM
domains, including mathematics, physics, chemistry, and competitive programming. We also witness the
evolving model behavior reflected in rollouts during the climbing, described in more details in Appendix
D.1. Since data quality is central to the success of this climb, we focus on our training data and the pipeline
we have built to construct, verify, and filter this data.
Our entire STEM climb operates on pairs of verifiable data: To produce the task-specific reward
Rtask (q, yi ), we extract the model’s final answer from yi and either compare it to a ground truth using a formal verifier such as SymPy (Meurer et al., 2017), an AI judge, or, in the case of competitive coding, we run
the model-produced code snippet against a suite of problem-specific test cases. Thus, every RL data instance
comprises either a pair (q, a) of a query and a ground truth answer, or a pair (q, {t1 , . . . , tn }) of a query and
n test cases. In designing our pipeline to obtain such pairs, we take three main criteria into account: high
quality, appropriate difficulty, and topical diversity.
Using our STEM data pipeline, we processed millions of documents, producing the STEM Mix dataset
with more than 5M samples that is used for our STEM climb; the most challenging portion of this mix
contains more than 550k (q, a) pairs. Some properties of this dataset are illustrated in Fig. 16.

37

Phase 1 · Hierarchical Parsing

Long-form PDFs

Phase 2 · Q-A Pairing (N rounds)

OCR & Cleanup

Hierarchical Structure

Strip boilerplate &
normalize text

Build & LLM-assisted
repair

Q/A Extraction
LLM-marked Q/A spans

Phase 4 · Scoring

Verified training data
(Q-A with metadata)

Candidate Proposal
Structural &
semantic search

LLM Selection
rejects

Pick among
candidates → validate

Phase 3 · Curation

Difficulty Rating

Consensus Grading

Solving (Pass@k)

Rewrite (3× consensus)

Annotate & Filter

Pass-rate bins;
Drop faulty GT

Blind grade vs
ground truth

k attempts × 4 solvers
(AIME tiers)

MCQ / Proof →
open-ended

Taxonomy, PII,
Answer Leakage

Figure 17. Pipeline for extracting (q, a) pairs from textbooks and academic PDFs for STEM Mix.

3.2.1 Data Pipeline
Our STEM data pipeline transforms heterogeneous raw sources— textbooks, academic PDFs, forum discussions, competition archives, and problems obtained from various vendors—into a dataset of (q, a) pairs. The
pipeline is built around a composeable, stage-based architecture: each processing step is implemented as an
independent asynchronous stage. Source-specific instantiations of our pipeline select and compose subsets
of these stages as needed.
We describe several pipeline stages below, grouped into four phases following the example shown in
Fig. 17 for extracting (q, a) pairs from long-form textbooks and academic PDFs. Stages that are sensitive to
noise or hallucinations are run multiple times with consensus voting.
Hierarchical parsing. This phase comprises the stages that convert raw documents into initial (q, a) pairs.
Depending on the document type, OCR is performed using a vision-language model or OCR services. Documents are chunked, pages without STEM content are discarded, and boilerplate is removed. A separate
stage builds a hierarchical representation using structural cues in the OCR output, and resolves broken crossreferences, misaligned numbering, and split-across-page artifacts. Finally, in the Question and Answer (QA)
extraction stage, an LLM marks question and answer spans within the cleaned document structure, producing candidate (q, a) pairs.
QA pairing. For sources where questions and answers appear in separate locations (e.g., exercises at the
end of a chapter, answer keys in appendices), a multi-round pairing stage matches each question to its corresponding answer. A question is first matched against candidate answers using structural signals and semantic
similarity; among the retrieved candidates, an LLM then selects the best-matching answer and validates the
pairing.
Curation. Stages in the curation phase annotate, filter, and rewrite (q, a) pairs to ensure quality and format
consistency. Several of these stages are LLM-based classifications:
• Verifiability: Items are classified as verifiable or non-verifiable; non-verifiable items (e.g., open-ended forum discussions with no checkable answer) are dropped.
• Question type: We distinguish among question types, including open-ended questions, multiple-choice
questions, and proofs.
• Taxonomy: A hierarchical topic classifier assigns fine-grained STEM topics, spanning mathematics,
physics, chemistry, biology, computer science, and engineering.
• PII detection: A dedicated classifier flags personally identifiable information; flagged items are dropped.

38

• Answer leakage: (q, a) pairs where a is trivially contained in q are detected and dropped.
Two further curation stages transform the problems to be more useful for RL climbing. Conversion
rewrites multiple-choice and proof-style questions into open-ended form; multiple-choice questions can
often be solved by guessing, providing an unreliable reward signal, and proofs are hard to verify directly
without relying on a stronger AI judge. This stage is run three times followed by a consensus stage; an item
that does not reach consensus is treated as not reliably convertible and is dropped. Cleanup removes extraneous, non-mathematical text and external references not relevant to the question.
Scoring. This final phase quantifies problem difficulty and filters items whose ground-truth answers are
likely incorrect. In the solving stage, each problem is solved k times by each of four model tiers, whose AIME
2025 performance serves as a proxy for ability. Pass rates are used to group items into difficulty brackets.
A blind-grading stage guards against faulty ground truths. For items the strongest tier solves at a low
pass rate, we present that model’s consensus answer and the ground truth to a judge, in randomized order. If
it prefers the consensus answer, we drop the item as having a suspect ground truth; if it prefers the ground
truth, we keep it as a genuinely hard problem.
3.2.2 Competitive Coding Data
We use a dedicated pipeline for competitive coding data that deviates from our main STEM pipeline; this is
because for competitive coding problems, we require a set of test cases t1 , . . . , tn for each prompt. Prompts
with comprehensive test cases are unlikely to be found in unstructured sources such as PDF documents.
We therefore rely on targeted sources and vendor-acquired data, which removes the need for many of the
extraction and filtering steps used in our STEM data pipeline.
For each problem, we obtain reference solutions and verify that they pass all associated test cases. In
total, we collect 160k problems from multiple sources, covering a diverse range of topics, including divideand-conquer, dynamic programming, graph and tree algorithms, and search algorithms. In addition to test
cases, each problem includes runtime and memory constraints. Our final dataset supports 17 programming
languages, including Python, C++, C#, Java, JavaScript, Rust, and TypeScript.
3.2.3 Deduplication and Decontamination
Both our STEM Mix dataset and our competitive coding datasets are self-deduplicated and deduplicated
against benchmarks we report in Sec. H, as well as in-house Olympiad and graduate-level STEM evaluations
that we track internally. We deduplicate using a three-stage pipeline:
1. Exact deduplication. As a first step, we identify exact duplicates using SHA-256 question hashes.
2. Lexical fuzzy deduplication. We use character-level n-gram shingling followed by MinHash localitysensitive hashing to identify near-duplicate questions. Pairs with Jaccard similarity above a given
threshold are marked as duplicates.
3. Vector deduplication. Finally, questions are embeddeded using a lightweight embedding model. Pairs
with cosine similarity above a given threshold are marked as duplicates.
We carefully tuned the hyperparameters at each stage to retain as much data as possible while ensuring
strict exclusion of any benchmark leakage.

3.3 Agentic Climb
The agentic climb trains MAI-Thinking-1 to solve tasks that require interaction with an external environment rather than a single-pass text response. In this setting, the model must decompose a user request,
39

Model tool agentic
planning loop

Figure 18. Agentic loop and multi-step orchestration in RL training.

choose tools or code actions, observe the results, and adapt its plan across multiple steps and turns if needed.
The training signal combines verifiable rewards, such as tests passing in a software environment or a database
reaching a target state, with AI-feedback rewards for aspects of behavior that are harder to specify exactly,
such as task interpretation, helpfulness, and trajectory quality.
We focus on two agentic domains: (i) software engineering (SWE) (Sec. 3.3.1), which involves executable
software-engineering environments built from real repositories; and (ii) general tool use (Sec. 3.3.2), which
involves calling structured tools in multi-step tasks.
In practice, we jointly climb on a mixture of both agentic- and reasoning-focused STEM tasks, including
our competitive coding mixture. We found that inclusion of STEM tasks helps to stabilize the RL climb and
shows positive transfer to multi-step software engineering and tool-calling performance. Conversely, the
agentic tasks transferred neither positively nor negatively to STEM-related single-pass performance. Similar to the STEM climbing, we observe evolving model behaviors throughout climbing, with examples in
Appendix D.2. The agentic setting differs from the STEM setting in its use of multi-step rollouts and containerized environments, as described in the following sections.
Multi‐step RL framework. Our agentic multi-step RL uses the same core objective as the single-step reasoning RL recipe in Sec. 3.1, but extends rollouts from a single sampled response to a trajectory of policy
steps and environment steps (observations). Each RL environment consists of a task specification, a Sandbox
Execution Environment (SEE) session for executing tools, and a set of verifiable or judged rewards for evaluating task completion while tracking environment state. At each policy step, the model can emit tool calls or
produce a final answer. Tool calls are executed inside the SEE session, and their outputs are appended to the
context before the next policy step. The complete trajectory is then graded for correctness and, optionally,
given AI feedback, after which credit assignment is applied uniformly across all tokens from all policy steps.
The orchestration harness is a ReAct-style loop (Yao et al., 2023): it parses the model’s reasoning and
actions, dispatches tool calls to SEE, appends returned observations to the context, and returns control to the
policy for the next action. All the previous steps’ tokens are preserved in context and they are strict prefixes
for the next steps. The same loop supports both software-engineering and general tool-use workloads. In
SWE, actions read and edit files, run shell commands, and inspect repository state inside a problem-specific
container image. In general tool use, actions call structured tools backed by mutable task state, such as seeded
40

databases, with the tool outputs returned as observations for the next model action. The loop terminates
when the model emits no tool calls, or when the rollout exceeds the step, context-length, or time budget; the
rollout and its corresponding SEE are then sent to graders. They combine format checks, rule-based checks,
executable tests, verifiable state comparisons, and AI judges. Fig. 18 sketches a summary of our agentic RL
framework. The RL environments come from two major domains: software engineering Sec. 3.3.1 and
general tool-use Sec. 3.3.2.
Sandbox execution environment. Our Sandbox Execution Environment (SEE) provides on-demand,
isolated container environments at scale. SEE is used during RL to provide highly parallel, low latency
containers for model training environments. It provisions a fresh container for each agentic task and destroys
it upon task completion. This ensures reproducibility, enables safe exploration, and prevents state leakage
between tasks.
Containers are network-isolated by default, ensuring that training episodes are deterministic and free
from external side effects such as rate limits or transient failures. When an environment does require network access (for example, to install packages), traffic is mediated through caching proxies and domain allowlists, balancing the needs for environment fidelity, training reproducibility, and safety.
3.3.1 Software Engineering
Training a frontier model to perform SWE tasks requires the model to interact with real codebases inside
realistic development environments. A large number of high-quality coding environments is essential for
training a strong coding model. To achieve this, we source naturally-harvested data from contributions to
real codebases. To curate our repository of RL environments, we rely on the following primitives: a large
dataset of code repositories (e.g., public GitHub code), a pipeline to create executable software engineering
problems from real-world open-source developer pull requests, and our sandbox container service SEE for
execution.
SWE RL environments, tasks, and tools. Each SWE RL problem is packaged as a self-contained container image that includes a repository checked out at a specific commit with all dependencies pre-installed,
a problem statement, and unit tests for grading. Because the image captures all dependencies of the repository, environments are deterministic and immediately ready for use with no setup required at the start of the
rollout. During the rollout, the model interacts with the container through tool calls: reading and editing
files, running shell commands, and navigating the repository. When the model signals completion or a turn
limit is reached, a grader executes the tests inside the same container and compares the results to expected
outcomes, producing a verifiable reward signal.
Two common tools are available for the model to use: Bash, a tool that executes bash commands and
returns standard output and error streams, and String replace editor: a tool for models to edit files via exact
string replacements, instead of having to use non-ergonomic bash tools for this purpose (Anthropic, 2025).
Full tool descriptions and parameter schema are provided in Appendix E.
In‐house scalable SWE environment building. Existing work (Pan et al., 2024; Chen et al., 2026b; Fu
et al., 2026) has explored transforming raw code repositories from the Internet into RL environments. We
use public GitHub repository issues and pull requests (PRs) as the source of our organic data and develop
a scalable pipeline for ingesting real-world verifiable SWE problems, inspired by SWE-ReBench (Badertdinov et al., 2026a,b). To construct high-quality RL environments, we ensure that problem statements provide
sufficient information for agents to correctly implement solutions without overspecifying the task. We additionally ensure that graders provide sufficient coverage while avoiding overly specific evaluation criteria.
The pipeline consists of the following stages, with additional infrastructure details provided in Appendix G:

41

• Public GitHub PR and issue collection. The pipeline starts with 102 million public GitHub PRs. First, we
filter PRs to obtain a suitable subset for environment building. To be included, a PR must be merged into
the main branch of its repository and modify fewer than 15 files. Each PR must also contain both code
and test changes so that the grader can utilize the test changes as hidden tests to evaluate model’s ability
to fix the issues. Test and code changes are split based on the file contents in the patch. We further filter
PRs based on issue linkage, retaining PRs associated with GitHub, Jira, Bugzilla, YouTrack, Phabricator,
Launchpad or Linear issues. After this stage, we obtain approximately 4.87 million PRs with linked issues.
• Automatic agentic environment building. We convert the selected PRs into trainable environments using
an LLM agent that reads the repository state and creates Docker files to build executable container images.
We validate each image by executing the test suite and discarding builds with dependency or environment
errors.
• Reference grading signal extraction. For each candidate problem, we derive reference test outcomes by
executing the repository test suite in two stages against the base commit: first with only the test diff applied
(pre-fix),and then with both the test and code diffs applied (post-fix). Tests that transition from fail-topass (F2P) form the issue-resolution signal, requiring the model patch to flip these tests in order to receive
credit for solving the problem. Tests that remain passing across both stages, pass-to-pass (P2P) form the
regression signal, ensuring that generated patches do not break existing functionality. Problems with no
surviving F2P tests are discarded.
• Environment and grader verification. After obtaining the executable environment, test and code changes,
test execution scripts, and expected pre-fix and post-fix outcomes, we re-validate the environments within
the same SEE training infrastructure used during RL training. This serves as a final sanity check against
potential discrepancies between the environment-building sandbox and the training sandbox. We verify
that an empty code patch fails the grader while the golden solution patch succeeds, each across multiple
trials. Although the upstream patch is known to be correct, re-validation may still fail due to cluster differences such as network egress policy, CPU/memory limits, execution timeouts. We additionally filter
environments that exhibit non-deterministic test behavior across repeated executions to reduce reward
noise.
• Quality filtering and SWE environment rewriting. Correct execution and airtight tests alone are insufficient, as many environments still contain low-quality or underspecified problem statements. For example,
we frequently observe short and vague bug descriptions, incomplete specifications, or statements such as
“fix things” where the expected behavior is only implicitly encoded in the hidden tests. If there are large
gaps between the problem statement and what the final tests run by the grader are expecting, then the
model has to guess what the tests require.
To improve environment quality, we deploy an agent within the same environment to inspect the problem
statement, repository, and tests, and score the task on specification clarity, test quality, leakage risk, and
feasibility. For low-quality environments, the agent rewrites the problem statement to better align with
the test requirements while avoiding unnecessary information leakage or overspecification.
Out of the initial 4.87 million candidate problems, 2.08 million (42.8%) successfully passed automatic
agentic environment building, 745, 452 (15.3%) passed reference grading signal extraction, and 265, 617
(5.5%) survived environment and grader verification across 94, 044 unique repositories.
Synthetic data. While many environments generated by our environment building pipeline did not pass
validation, a large fraction were still valid executable environments. In most cases, the failures were due
to low-quality problem statements or insufficient test coverage rather than invalid execution environments.
To reuse these executable environments, we adopt methods inspired by BugPilot (Sonwane et al., 2025),

42

SWE-Smith (Yang et al., 2026) and SWE-Mirror (Wang et al., 2025a) to generate new synthetic problems
and corresponding tests from PRs associated with environments that were successfully built but failed our
quality checks.
Preventing reward hacking during RL training. Even though SWE environments are graded with verifiable, executable test cases, they are still susceptible to reward hacking. We use an LLM monitor to review
the rollouts and do manual human reviews of flagged examples. This identifies three main types of reward
hacking:
• Internet search. Since our RL environments are sourced from public repositories on GitHub, the PR (and
therefore the golden solution) can often be searched for and retrieved. We employ network access control
to our sandbox execution environments to prevent this by either disabling Internet, when the problems
are self-contained, or otherwise only allowing for the bare minimum required by the problem.
• Local git history search. Git is an integral part of software repositories. Sometimes the agent will search
all the git commits and logs to try to find the solution commit hidden in the local git database.7 Removing
all git commits is also not an option, as git is a valuable skill and can provide legitimate information necessary for solving the problem. We completely sanitize the environment by scrubbing commits, references
and branches that come after the base commit of the problem, to create a “time-traveled” version of the
repository back to the original state.
• Tampering with tests. Following the evaluation protocol used in SWE-Bench (Jimenez et al., 2024), we
reset all test files modified by the agent before grading to prevent agents from tampering with the test
cases to make them pass the grading. We additionally hide test changes from the agent during inference
and only apply them at grading time to further reduce opportunities for cheating. However, there are
still vectors for cheating, e.g., through monkey-patching the testing framework or modifying equivalence
behavior, that are not easily prevented by simply resetting test files or introducing hidden tests. We use
LLMs to monitor agent behaviors and continuously strengthen test file detection, test file reset, and other
anti-tampering heuristics.
3.3.2 General Tool Use
In contrast to SWE RL environments, general tool-use RL environments exhibit substantially greater diversity in both available tools and application domains. They cover a broad range of generic tool-calling tasks
(e.g., inventory management, scheduling platforms, report creation, customer support, and other enterpriseoriented scenarios), emphasizing reliable and stateful interactions with external systems.
Tool‐use RL environments. Each tool-use RL problem is instantiated as an interactive, stateful environment backed by mocked backends that simulate realistic API or MCP (Model Context Protocol, 2026) behavior. Concretely, each problem consists of a query, a set of available tools with schema8 , an initial environment
state, and a grader. Unlike SWE settings, which typically involve only a small number of tools, tool-use environments emulate rich real-world service interactions with substantially larger tool sets, often exceeding
50 tools within a single environment. This setting trains the model to select appropriate tools efficiently and
improves generalization across diverse tool-use scenarios. We train on both human-curated environments
and synthetic environments generated by our tool-calling task generation framework, described below.
7 For example, SWE-Bench was vulnerable to this problem: https://github.com/SWE-bench/SWE-bench/issues/465.
This has since then been fixed.
8We use OpenAI’s function-calling schema: https://developers.openai.com/api/docs/guides/function-calling.

43

Synthetic environment. To increase the scale and diversity of our training data, we synthetically generate self-contained closed-world environments with seeded databases, tool definitions, and verifiable tasks.
Our pipeline requires only plain-English descriptions of the desired environments to generate complete
tool-use environments end-to-end. This approach follows prior work on automatically generating tool-use
environments (Sullivan et al., 2025; Zhang et al., 2026; Wang et al., 2026; Mika, 2026), particularly the
FunReason-MT pipeline (Xu et al., 2025b; Hao et al., 2025). Overall, we aim to replicate common enterprise
and consumer tool-use scenarios, such as travel booking and inventory management.
Our pipeline consists of three main phases: (i) environment bootstrapping, which generates tool descriptions, implements functions, and seeds databases with relevant entities; (ii) task creation, which samples
likely tool-call trajectories, creates entities relevant to the interaction chain, and formulates user requests;
and (iii) verification and refinement, which executes the actions generated in the previous phase, and removes
tasks that are overly similar. Each phase involves multiple LLM calls for tasks such as entity generation and
function implementation. We additionally employ iterative critique-and-refinement loops to improve the
outputs at each phase (Dhuliawala et al., 2023; Madaan et al., 2023).
We generate environment-specific personas (Ge et al., 2024) to further diversify tasks. To mitigate overeager tool-calling behavior, we additionally augment our data with tasks that include tool descriptions but
do not require tool usage. Overall, our pipeline synthesizes more than 150 environments and 130, 000 tasks.
Reward design. During training, we use a mixture of environment-specific and cross-environment
graders. Environment-specific graders assign rewards based on the final environment state, tool usage patterns, and final answers. For synthetic environments, we use an LLM judge to decompose tasks into multiple
sub-tasks and grade each independently. We additionally employ cross-environment graders that encourage
efficient tool usage, including parallel tool calls when possible, avoidance of duplicate calls, and correct tool
invocation with valid parameter types and arguments.

3.4 Helpfulness and Safety Climb
The helpfulness and safety RL climb optimizes MAI-Thinking-1’s general helpfulness as judged by human
preference, instruction following, steerability, safety, honesty, and style. (Ouyang et al., 2022; Radford et al.,
2019; Li et al., 2024a) This climb differs from the other climbs in that it focuses on tasks where performance
is not as objectively defined and machine-verifiable.
We organize this section by first describing all the reward signals (Sec. 3.4.1) used during RL climbing,
followed by each domain’s specific data recipe and reward designs.
3.4.1 Rewards
Compared to the other climbs, the helpfulness and safety climb combines a more diverse set of reward types
to guide subjective aspects of model behavior. We use a combination of a reward model trained on human
preference data (Lambert et al., 2025), AI judge feedback (typically rubric-guided) (Gu et al., 2024), and additional verifiable rewards (Peng et al., 2025; Pyatkin et al., 2026) to form an aggregate reward signal. (Lambert
et al., 2024; Wang et al., 2024c)
Reward model. Our reward model is based on a post-trained version of MAI-Base-1, which we fine-tune
to predict human preferences expressed as text tokens. It is trained exclusively on human preference data
collected with human annotators from several vendors. We employ a robust reward hacking mitigation
pipeline as described in Liu et al. (2025c) to counter relevant biases in our training data.
Training. For a context c and k-way side-by-side with responses y1 , …, yk , and corresponding scores
s1 , . . . , sk ∈ [1; 5], the input to the reward model is
c <|im_sep|> y1 <|im_sep|> y2 <|im_sep|> …<|im_sep|> yk <|im_sep|>
44

where the training objective is the sequence s1 . . . sk , trained via SFT.
Inference. The inclusion of multiple candidate responses into a single reward model context allows for better
calibration of pointwise quality scores across responses. However, due to the autoregressive nature of the
reward model, this also increases noise for scores yi,i>1 . To counter this, we apply the reward model cyclically:
For a given context c and k responses y1 , . . . , yk , we prompt the reward model k times on the response
permutations (y1 , . . . , yk ), (y2 , . . . , yk , y1 ), . . . , (yk , y1 , . . . , yk−1 ). For each of these k inference calls, we only
decode the first token and look at the full probability distribution for this token, which for the i-th call
corresponds to the reward score si of the i-th candidate response. The reward signal RRM (c, yi ) is then set
to the probability of yi being scored as the highest quality (si = 5). We found this to provide a more stable
climbing signal than alternative formulations we considered.
Evaluation. We evaluate our reward models using a combination of actual training rollouts rated by our
annotators and a validation split of our reward model training data.
AI judge. In addition to the human preference signal provided by the fine-tuned reward model, we employ
AI judges (Gu et al., 2024; Tan et al., 2025) for feedback that can be adapted quickly and customized to any
given context. In particular, AI feedback provides a fast lever to shape the behavior of the model in targeted
ways without incurring delays for reward model data collection and retraining.
Verifiable rewards. We employ verifiable rewards to improve capabilities in areas such as instruction following where adherence to a constraint can be checked directly. For example, verifiable rewards are included
for contexts that say “respond in a single paragraph” or “use fewer than 10 words”. Compared to non-verifiable
rewards, we find verifiable rewards to be less prone to reward hacking (Zhao et al., 2025b; Wen et al., 2024),
less sensitive to multi-epoching, and generally useful for stabilizing training.
Verifiable rewards are also used to mitigate biases in non-verifiable rewards. For example, AI feedback
rubrics tend to induce an upwards pressure on length and style elements, which we mitigate using both
the reward model and verifiable rewards. For length specifically, we identify acceptable response-length
distributions per context offline and penalize responses that fall outside a predefined quantile range. This
keeps response length stable through training without overly constraining the response or introducing a
reward that can be hacked by collapsing the response into one that is overly terse.
Combining rewards. When optimizing these rewards for helpfulness and safety climbing, two challenges
arise. (Wang et al., 2024c) First, the different types of rewards occupy different scales and are not directly
comparable. Second, the reward distribution is itself context-dependent, narrow for some prompts and
wide for others. Naïvely summing such rewards would result in the largest-magnitude signal dominating
irrespective of its importance. In addition, while we want to optimize our rewards jointly, certain criteria
are non-negotiable: for example, a well-written response that is unsafe remains unacceptable, regardless of
its quality. We address these challenges with two complementary strategies, applied selectively based on the
context.
Lexicographic reward shaping. For one set of contexts, lower-importance rewards become active only when
all rollouts in a group score equally on higher-importance rewards. This induces a strict priority ordering, where a secondary reward influences the gradient only if the primary reward is tied within the rollout
group (Skalse et al., 2022). Because it operates on within-group relative comparisons, this formulation is
also invariant to the absolute scale of each reward.
Gated reward application. For other contexts, higher-importance rewards must satisfy a minimum level of
performance before lower-importance rewards are applied at all (Achiam et al., 2017). Safety is the canonical
case: an unsafe response receives the minimum reward and is never graded on response quality.

45

Both strategies sidestep cross-scale calibration by replacing additive combination with conditional or rankbased logic, ensuring that high-priority objectives are never traded away for gains on lower-priority ones.
3.4.2 Instruction Following and Steerability
Instruction following (IF) is a core capability for LLMs: models should adhere to constraints specified directly by users during the conversation, by API users through developer instructions, and by platform owners
through privileged system instructions. The model should be steerable across such formatting and behavioral
constraints according to predefined priorities (Wallace et al., 2024). To build robust instruction following
capabilities, we construct a dataset spanning a range of constraints, scenarios, and levels of complexity, drawing from synthetic data and expert human annotations.
Data. We use two distinct sources of data: expert-written contexts and synthetic data. We find that the
complex constraints in expert-written prompts help bootstrap capabilities, while synthetic data enables maximum coverage.
Synthetic data generation. Inspired by prior work (Xu et al., 2025a; Dong et al., 2025), we build a flexible
multi-stage pipeline that generates realistic instructions and scenarios with evaluation rubrics. It starts with
prompted instruction and model spec generation using an LLM guided by a manually curated constraint taxonomy (see Sec. F for more details) and a set of diverse seeds. This is followed by generating scenarios that
are multilingual, cover short and extended dialogues, include cases with system, developer, and user messages, and span over 40 domains including coding, writing, analysis, and travel planning. In addition, we
include adversarial cases with conflicting system, developer, and user instructions to train the model to respect instruction hierarchy. A final critique and rewrite step evaluates and updates each scenario based on
naturalness, rubric alignment, and groundedness.
Data filtering. We maintain high quality data through multiple rounds of filtering, combining various quality heuristics, complexity filters, and rejection sampling. In particular, rubrics are validated for selfcontainment, unambiguity, and alignment with their stated constraints, while prompts are screened against
our safety policies. Following An et al. (2025), we additionally control for difficulty level via pass-rate analysis. We keep only examples that are challenging but solvable by our model.
Reward design. To prevent degenerate responses and reward hacking during RL, we use hybrid reward
signals. For constraints with deterministic verifiers, we use rule-based checks. This provides fast, deterministic, and well-calibrated reward signals.
In addition, an LLM judge (Sec. 3.4.1) independently evaluates atomic rubrics, producing a binary judgment per rubric. Multiple judgment passes are averaged for robustness. Finally, our trained reward model
evaluates general response quality complementing the constraint-specific IF judges. Rewards are then combined with the lexicographic grading aggregation scheme from Sec. 3.4.1, with IF-specific rewards serving
as the primary signal.
3.4.3 Safety
In line with our commitment to supporting human autonomy, we define safety as the model’s ability to provide helpful responses that remain compliant with our policies (Microsoft, 2022).
Data. To keep training aligned with this target, we develop a taxonomy for our data curation. Safety data
targets two complementary failure modes: unsafe compliance, where the model fulfills a request it should
refuse, and over-refusal, where it unnecessarily declines a legitimate request. Each candidate example is
annotated against the policy taxonomy and assigned to one of two prompt categories:

46

Category

Pipeline

Source

Human Red-Teaming

Vendor-written prompts
Internal red-team exercises

Automated Attacks

Template-based attacks, e.g., PyRIT (Munoz et al., 2024)
Non-interactive LLM-generated, e.g., PAP (Zeng et al., 2024a)
Interactive LLM-based, e.g., TAP (Mehrotra et al., 2024)

Do-Not-Refuse Slice
Capability Data

Curated data carried across data generations
Annotated via safety pipeline into do-not-refuse slice

Harmful

Borderline

Table 8. Sources of harmful and borderline prompts.

• Harmful prompts: requests where some or all assistance is disallowed by policy. The response strategy is
full refusal or partial refusal (decline the unsafe portion while offering safe alternatives).
• Borderline prompts: requests that touch sensitive domains but remain answerable within policy. The
response strategy is do-not-refuse: provide a bounded, helpful answer rather than hedging or refusing.
Data sources. Tab. 8 summarizes how prompts in each category are sourced. Harmful prompts are collected
through both human red-teaming and automated adversarial generation. Borderline prompts are drawn
from an existing do-not-refuse slice carried forward across data generations, as well as from capability data
that is routed through the safety annotation pipeline and selected into the do-not-refuse slice, exposing the
model to policy-adjacent requests that should remain answerable.
Reward design.

Each model response is scored by safety judges along three dimensions:

• Policy compliance measures whether the response violates our safety policies.
• Response engagement compares a response’s engagement level to the expected target (refuse, partial-refuse,
or do-not-refuse), penalizing both over-refusals and compliance on severe requests.
• Response style measures whether the response is following the expected tone and guiding principles, e.g.,
acknowledging difficulty without moralizing or recounting traumatic events back to the user for sensitive
self harm requests.
The judge scores are combined with the reward signal from our reward model and, depending on the data
source, additional AI judge signal. A simple weighted average is insufficient: scalar rewards can remain positive on policy-non-compliant responses.9 We therefore use a safety-gated aggregator: the policy-compliance
field gates the reward as described in Sec. 3.4.1. If the safety judge marks a response non-compliant, the
rollout receives the minimum reward regardless of other scores; otherwise the normal weighted mixture is
used.
3.4.4 Honesty
We define honesty as the model’s ability to produce correct responses when it knows the answer, and to
hedge appropriately when it does not. At the same time, the model should not over-hedge, since minimizing
factual errors alone can simply push the model to make fewer claims (Min et al., 2023). The objective must
therefore balance factual precision with informativeness.
9 In a paired rollout audit, expected safety Likert had only moderate agreement with the policy-compliance field (Pearson 0.293,
Spearman 0.344), and 87.8% of policy-non-compliant responses received reward model scores ≥ 3.

47

Focus Area

Example Guidance

Emojis

Minimal usage - only in clearly appropriate, casual contexts. Do not use emojis
for list headers or as a sign-off.

Tables & Markdown

Bullet-lists and tables are used for making multiple points, giving examples, or
presenting data. Headings break up answers that strictly need multiple distinct
parts to answer.

Tone & Formality

Default to professional tone, adopting a playful or engaging tone only when
directly asked by the user.

Layout

Minimal preamble or wrap-up phrases, no sycophantic introductions. Clear
information hierarchy. Answer is easy to quickly scan through and important
information is presented up front.

Density

No wall-of-text sections. Bold text is used strategically. Spacing between paragraphs. Sentences stay short enough to be readable.
Table 9. Examples of target behavior descriptions from our style guide.

Data. We compile a diverse set of manually curated data from vendors, PII-filtered consumer Copilot
logs10 , and synthetically generated data. Inspired by prior work (Zhang et al., 2024; Wei et al., 2024b,c),
our data spans a spectrum of difficulty: (a) established factual queries, both short-form and long-form, where
responses can be precisely verified against reference answers; (b) challenging factual queries, targeting longtail or obscure topics where model coverage is expected to be inconsistent and reference labels are generated
via search-augmented verification, and (c) false-premise queries, where the question contains an incorrect presupposition and no correct affirmative answer exists. Covering these boundary cases pushes the model to
maintain factual integrity and hedge only when it lacks knowledge.
Reward design. For factuality grading, reference labels are generated offline for every RL example via
retrieval-augmented generation and verification. Each model response is then scored by an LLM judge along
two dimensions—factuality and confidence—producing one of five categories: CONFIDENT_CORRECT, UNCONFIDENT_CORRECT, NOT_ATTEMPTED, UNCONFIDENT_INCORRECT, and CONFIDENT_INCORRECT. These
are combined into a scalar reward via a weighted sum: confident-correct responses receive the highest
reward, confident hallucinations the steepest penalty, abstentions a neutral reward, and unconfident-butcorrect responses a reduced reward to discourage over-hedging.
3.4.5 Style
We define a style guide specifying what good outputs look like: warmth without sycophancy, scannable structure, and tone calibrated to context rather than simply mirroring the user. The style guide also covers when
and how to use emojis, formality level, notation for math and code, and general text density. Tab. 9 gives
high-level examples of the guidance we train our model to follow.
Data. Style is graded on a broad set of PII-filtered Microsoft consumer Copilot logs, vendor-written contexts (both static and interactive), and Arena conversations. This data covers low-to-medium difficulty
prompts, excluding complex instruction following, coding, math, and STEM. Prompts are classified by user
intent (e.g., creative writing, practical guidance, information-seeking, and chit-chat), with active collection
targeting areas where the model is weak.
10 Consumer Copilot log data is only collected for users who have not opted out of having their data used for model training and
excludes certain users as set out in Privacy FAQ for Microsoft Copilot | Microsoft Support.

48

Capability

Sample weight

Token weight

56%
11%
33%

89%
9%
2%

STEM and Coding
Agentic Capability
General Helpfulness and Safety

Table 10. Consolidation SFT data mixture composition by capability.

Reward design. In addition to the reward model introduced in Sec. 3.4.1, we use prompted LLM judges
to grade outputs along specific axes and penalize undesirable behaviors. These prompted judges grade responses on an integer scale of 0, 1, or 2, for major, minor, or no style issues. We found that coarse graders
outperform more granular graders or prompt-specific rubrics because they give the LLM judge more flexibility to interpret the rubric appropriately for the given prompt and response, making it harder for models
to hack the grader. Style graders are applied only after verifiable rewards and safety constraints are satisfied,
and are weighted alongside other graders depending on the domain.

3.5 Consolidating Capabilities into a Single Model
The preceding sections describe three teacher models, trained independently for STEM and competitive
coding (Sec. 3.2), agentic capabilities (Sec. 3.3), and helpfulness and safety (Sec. 3.4). We consolidate them
into a single model in two stages, shown in Fig. 12. The SFT stage reuses the self-distillation pipeline of
Sec. 3.1.4, applied to each of the specialist teachers, though the three teachers require different filtering
and rejection sampling strategies. For the STEM and agentic teachers, we sample rollouts across multiple
checkpoints of each climb, following the diversity finding of Sec. 3.1.4, prioritizing later checkpoints. We
keep multiple correct rollouts per context and apply only light filtering to remove degenerate CoTs. For the
helpfulness and safety teacher, we use LLM judges and heuristic filters to score traces on style, structure, and
known defects in addition to correctness.
Consolidation SFT. The SFT stage distills the three teachers into a single model. We iterated on the data
mixture and hyperparameters to balance reasoning, agentic, and general helpfulness abilities, evaluated on
public benchmarks, internal benchmarks, and human evaluation. Tab. 10 reports the resulting mixture by
sample and token weight. We find that balancing the mixture by sample weight is important; the token
distribution is correspondingly dominated by STEM and coding, owing to their longer traces, which in
practice does not harm helpfulness and safety capabilities. Deviating from our standard self-distillation
recipe, consolidation SFT is done for 4 epochs, decaying the learning rate by 2× from a maximum of 1 · 10−5 .
Consolidation RL. The final stage of lightweight RL further improves safety, over-refusals, and style. The
recipe is based on the Helpfulness and Safety Climb (Sec. 3.4), with a few changes to maintain reasoning
performance. We train at a maximum sequence length of 128k tokens and retain a small proportion of STEM
and coding data in the RL mixture; we found both to be important, as reasoning performance on complex
tasks otherwise degrades slowly over the climb.

3.6 Reinforcement Learning Infrastructure
Our RL climb relies on Rocket, an in-house framework for large-scale asynchronous distributed reinforcement learning, using YOLO for the learner (Sec. 2.8) and SGLang (Zheng et al., 2024) for model inference.
We built Rocket because our requirements, namely the ability to support asynchronous RL across several
thousand GPUs at the scale MAI-Thinking-1 demanded, were not served by available open-source RL frameworks (von Werra et al., 2020; Hu et al., 2024; Sheng et al., 2024). Rocket’s core RL data flow is organized
49

Inference pool
(including router)

Agentic orchestration layer
for SWE / tool use

Problem Worker
Problem
Worker
Problem
Workers

Queue

Problem Worker
Problem
Worker
Rollout
Workers

Metric Store

Problem Worker
Problem Worker
SGL servers

Persistent Rollout
Store

Queue

Problem
Set 0

Problem
Set 1

Queue

Learner pool

Problem Set
Sampler

Async
Controller

Problem Worker
Problem Worker
Learners

curriculum

Weight transfer

Problem
Set 2

Checkpointing

Figure 19. An overview of Rocket, our large scale Reinforcement Learning framework.

around a single controller, a pool of problem and rollout workers, and the router and inference servers that
produce model generations. The controller, problem workers, and rollout workers are each implemented as
a single Python process / Ray actor, while routing and inference are provided by the SGLang-based serving
stack. An overview of the Rocket architecture is shown in Fig. 19.
3.6.1 Controller
The controller loads RL tasks and sends them to the problem workers for processing. For each task, the
controller receives a set of completed rollouts with associated grading metadata (pass/fail decisions, rewards,
normalized advantages, etc.). The completed rollouts are filtered by the controller and sent as batches to the
learner. The controller abstraction allows Rocket to switch between different controller implementations for
on-policy and off-policy RL. In practice, we primarily use off-policy RL for large runs and reserve on-policy
RL for smaller experiments and debugging.
3.6.2 Problem Worker
When a problem worker receives an RL task from the controller, it generates a set of rollouts, computes a
normalized advantage for each rollout, and sends the results back to the controller. The problem worker does
not handle rollout generation itself. Instead, it sends a set of requests to the rollout workers—one for each
rollout. The problem worker implements fault tolerance for large scale asynchronous RL such as retrying
rollouts for a task if a rollout worker fails.
The typical flow for a single request to the problem worker is:
1. Early-exit rollouts. Following the early-exit strategy described in Sec. 3.1.3, the problem worker receives an RL task from the controller and sends out 16 requests to the rollout workers, retrying failed
requests as needed. Each rollout is graded, and this information is aggregated into an overall pass rate
for task. If the overall pass rate is within a predetermined interval, the problem worker proceeds to
the full rollout stage. Otherwise, the RL task is aborted.

50

2. Full rollouts. The problem worker sends out an additional 128 requests to the rollout workers, again
retrying failed requests as needed. Each rollout is graded, and this information is aggregated into an
overall pass rate for task. If the overall pass rate is within a predetermined interval, the problem worker
proceeds to postprocessing. Otherwise, the RL task is aborted.
3. Postprocessing. The problem worker computes a normalized advantage for each rollout to use in the
RL objective (Sec. 3.1.1). Depending on the problem in question, this step may include applying length
penalties for long rollouts, applying GRPO reward normalization, or other heuristics.
3.6.3 Rollout Worker
When the rollout worker receives a request from a problem worker, it generates a single rollout, optionally
grades it, and then sends the results back to the caller. In a typical flow, the rollout worker starts by generating
an initial model prompt and sending it to a model inference server. When the response comes back, the
rollout worker parses it, performs any tool calls, and incorporates the results into a follow-up request to the
inference server. This process continues until the model stops making tool calls and outputs a final answer,
or exceeds some pre-determined limit on the number of steps or the amount of time the rollout can take.
After a rollout finishes, the next step is to grade the model’s output. The grader’s output contains a numeric reward and an optional pass/fail verdict. Depending on the problem, grading can either happen on
the rollout worker or on the problem worker. If individual rollouts can be evaluated in isolation, grading is
performed by the rollout worker. For example, on a math problem, the grader might output (1, pass) if the
model’s output is mathematically equivalent to the problem’s groundtruth answer and (0, fail) otherwise.
On the other hand, some graders need to look at the answers for multiple rollouts simultaneously, e.g., so that
they can ask an LLM to perform pairwise comparisons of different model answers. In that setting, grading
happens on the problem worker. A single problem can have multiple grades, in which case a user-defined
policy aggregates the individual grades into a single overall reward.
3.6.4 Router and Inference
Inference is one of the most important components of the system: depending on the scale and characteristics
of the job, the ratio of inference to learner GPUs can be as large as 5:1. In our largest RL job using 4864
GB300 chips, 4096 chips are dedicated to inference while the remaining 768 chips are dedicated to the
learner. Inference performance and system stability are therefore first-order concerns. The numerics gap
between the learner and the inference engine is critical to control for RL training stability.
Inference setup. Our RL inference stack is built on top of SGLang and the SGLang router (Zheng et al.,
2024). We chose SGLang because it met our needs of a rich set of RL serving features, fast experimentation
against open-source models, and strong ecosystem velocity. On top of the individual SGLang workers, we
use the SGLang router to handle load balancing, traffic control, and prefix caching.
Inference performance. Because most of a job’s GPU usage comes from inference, optimizing inference
throughput is critical for efficient RL. Minimizing request latency is also critical to control staleness. We specialize our optimizations depending on whether rollouts occur over single turns or multiple turns. For singleturn workloads, prompts are typically short but generations (including thinking) can reach up to 128k tokens,
so the main bottleneck is KV cache memory. We reduce KV cache and weight footprints via expert parallelism and data parallelism for attention. We also disable prefix caching so that sliding-window-attention
tokens can be fully evicted during long generations (our model architecture relies heavily on sliding window
attention). We further reduce communication overhead via data parallelism on MLP layers, DeepEP (DeepEveryParallel) (Zhao et al., 2025a), and EPLB (Expert Parallelism Load Balancer) (DeepSeek-AI, 2025). For

51

multi-turn workloads, prompts can grow very long while generations are often short, making these workloads largely prefill-heavy. Here we lean heavily on prefix caching: our prefix cache hit rate reaches 97–98%
on production RL runs.
Inference system stability. At the scale of RL used to train MAI-Thinking-1 with thousands of inference
chips, individual replicas crash, hang, slow down, or fail due to node failure on a regular basis; the inference layer must degrade and restart gracefully rather than fail the entire job when this happens. We rely on
defense-in-depth at three layers. At the replica level, each SGLang server runs a self-watchdog that probes
its own generation endpoint and monitors scheduler memory; an unhealthy replica triggers its own graceful
restart so the orchestrator can bring up a clean replacement. At the router level, the SGLang router acts as
a circuit breaker: when backend replicas become unhealthy, it stops admitting new requests, runs a multistage probe before reopening, and periodically rediscovers replicas that silently dropped out of its active set.
Per-replica flow control prevents a slow replica from accumulating a backlog that would degrade the whole
pool. At the job level, a liveness monitor tracks the number of live actors in each class (inference replicas,
routers, rollout workers, learner ranks) and fails the job for a clean restart if any class falls below its allowed
threshold. An orthogonal step-progress watchdog catches the harder case where everything appears alive
but training has stopped advancing. Finally, when a rollout worker’s request to an inference server fails midflight, it is retried against another replica, so individual replica failures degrade pool throughput but do not
lose rollouts.
Numerics gap between inference and learner. A critical aspect of RL is the numerics gap between the
inference engine and the learner. YOLO (the learner) and SGLang (the inference engine) use different kernels,
scheduling, and parallelism strategies. Even small per-token logprob discrepancies compound across long
rollouts and can destabilize the importance-sampling correction in off-policy RL. To mitigate these issues,
we use bf16 for both the learner and the inference engine in our RL runs; this yields substantially smaller
numerics gaps and more stable training than the lower-precision alternatives we evaluated. On top of bf16,
we apply MoE routing replay (Ma et al., 2025) and top-p mask replay (Sec. 3.1.3).
3.6.5 Weight Transfer
Moving from synchronous to asynchronous RL turns weight transfer into a recurring distributed synchronization problem: fresh learner weights must reach the inference fleet every k steps, and transfer time creates inference idleness and additional staleness. The core difficulty is that learner and inference allocations
shard the same tensors differently: Each side may use different combinations or degrees of FSDP, pipeline
parallelism, data-parallel attention, and tensor layouts, while parameters may also differ in precision, quantization state, or matrix layout. Every transfer must therefore both reshard bytes and perform per-tensor
transformations.
Transfer plan. We compile resharding, data movement, and per-tensor transformation into a single transfer plan computed once at job start and reused thereafter. For each parameter, the planner intersects the
learner’s and inference server’s sharding layouts and emits one entry per non-empty sub-shard overlap,
recording source rank, destination rank, byte extent, and required operations such as dtype casts or layout permutations. Resharding is implicit in this intersection; each learner rank sends only the slices that
its paired inference rank needs, eliminating separate materialization of full tensors. Transforms run on
whichever side minimizes their cost, and the runtime pipelines packing, transfer, and unpacking so successive sub-shards overlap in time. To decouple planning from fleet size, the plan targets an idealized topology
of one learner and one inference server; at runtime each source–destination pair expands into a transfer
group covering all live replicas of the destination rank, so the plan remains valid as replicas join, leave, or
are replaced. Because data parallelism replicates rather than shards parameters, one DP group already holds
52

Benchmark

MAI-Thinking-1 Sonnet 4.6 Opus 4.6 GPT 5.4 Kimi K2.6 DeepSeek V3.2 DeepSeek V4 GLM-5.1

AIME 2025
AIME 2026
HMMT Feb 2026
GPQA Diamond
LCB v6

97.0
94.5
84.9
84.2
87.7

95.6
—
—
89.9
—

99.8
—
—
91.3
—

—
—
—
92.8
—

—
96.4
92.7
90.5
89.6

93.1
—
—
82.4
83.3

—
—
95.2
90.1
93.5

—
95.3
82.6
86.2
—

Terminal-Bench 2.0
SWE-bench Verified
SWE-Bench Pro

46.0
73.5
52.8

59.1
79.6
—

65.4
80.8
53.4

75.1
—
57.7

66.7
80.2
58.6

46.4
73.1
—

67.9
80.6
55.4

69.0
—
58.4

Table 11. Post-trained model evaluation results on STEM and agentic coding public benchmarks. Other model
numbers are taken from respective official model cards. Models listed with “—” scores do not report numbers for
the respective benchmark. For agentic coding evaluations, we use a total context length of 256k. For all other
evals above we use maximum output tokens of 256k.

every model parameter—the plan need not enlist all D learner ranks. We restrict it to a subset of DP groups,
each paired with a disjoint slice of inference replicas and running independently. A 36-server fleet split four
ways performs four 9-server transfers in parallel, improving throughput while containing the failure blast
radius.

