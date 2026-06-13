# 2 Pre-training (pp. 5-29)

2 Pre‐training
The base model for MAI-Thinking-1, called MAI-Base-1, is a 35B-active / 1T-total sparse MoE model pretrained from scratch on 8K GB200 GPUs on a Microsoft-operated cluster within the Azure platform, using
an in-house distributed training infrastructure (Sec. 2.8). Our training corpus was built entirely in-house
from both publicly available and acquired data sources, free of any distillation data (Sec. 2.4). From this
corpus we ran a main pre-training phase of 30 trillion tokens, followed by mid-training phases totaling 3.55
trillion tokens (Sec. 2.6).
Our goal in pre-training is to produce a base model that is capable across a wide range of domains, and
whose capabilities are learned from human knowledge, rather than imitations of existing AI models. We establish an ablation protocol to carefully examine the scaling properties of our model decisions by measuring
efficiency gains (Sec. 2.2) along a “ladder” of pre-trained models of increasing scale. To support these ablations, we developed a suite of pre-training metrics (Sec. 2.3), consisting of held-out negative log-likelihood
(NLL) evaluations covering a broad range of subjects, tasks, and data distributions. We report the performance of MAI-Base-1 and contemporaneous base models to illustrate the use of these evaluations on models
without post-training (Sec. 2.7).

+
Norm
Sparse MoE (8 / 512)
Norm

+

Up Proj

Norm

Repeat x (L / 2)

Combine
Local / global Attention
Norm

e0

e1

e2

...

e392

...

e510

e511

+
Norm

Dispatch

Router

Dense FFN
Down Proj
Norm

+
Norm
Local / global Attention
Norm

Figure 2. Overview of the MAI-Base-1 architecture. Left: the overall layout of the Transformer body, where we
interleave high-sparsity MoE layers with small dense FFNs, and global attention with local attention. Right: The
MoE layer, in which 8 of 512 experts are activated per token in a compressed latent space.

5

2.1 Model Architecture
The model architecture of MAI-Base-1 was designed to leverage the benefits of scale on our infrastructure
and hardware. We use a decoder-only Transformer (Vaswani et al., 2017) with periodic local and global attention layers and alternating dense and MoE feed-forward blocks. A high-level overview of the architecture
is shown in Fig. 2. In each layer, we employ RMSNorm (Zhang and Sennrich, 2019) at both the input and
output immediately before the residual addition (Gemma Team et al., 2025). We do not use any biases in the
model, and the input and output embedding weights are tied. While we have observed some improvement
in model performance from tokenizers trained in-house, we chose the o200k_base tokenizer with a vocabulary size of 200,019 (OpenAI, 2022; Hurst et al., 2024) to simplify integration with existing in-house tools
and workflows. A key consideration in our architecture design was the co-optimization with the underlying
GPU infrastructure to ensure efficient scaling for both pre-training and reinforcement learning (RL).
Attention. We follow the periodic attention design of Gemma 3 (Gemma Team et al., 2025), pairing 5
local attention layers (Beltagy et al., 2020) with 1 global attention layer, which significantly reduces the
computational cost of attention for training and the KV cache size during inference. The local attention
layers use rotary position encoding (RoPE) (Su et al., 2023) with sliding window size of 512 and a base frequency of 10,000. The global attention layers do not use any position encoding (Kazemnejad et al., 2023),
which performs comparably to RoPE while being more efficient. We use group-query attention with 8 KV
heads (Ainslie et al., 2023) and a per-head dimension of 128. We apply RMSNorms to the queries and the
keys (Roy et al., 2020; Henry et al., 2020; Dehghani et al., 2023; Wortsman et al., 2023). The use of these
standard components allows us to leverage FlashAttention-4 (Zadouri et al., 2026) and Ulysses-style context
parallelism (Jacobs et al., 2023) for efficient training on long contexts.
Feed‐forward and MoE. For the feed-forward layer in each block, we alternate between MoE layers
and dense feed-forward networks (FFN). We find that this paradigm of pairing a high-sparsity layer with a
zero-sparsity (dense) layer scales comparably to a balanced sparsity allocation—i.e., medium-sparsity MoEs
throughout—while being more efficient in wall-clock time under both iso-active and iso-total model parameter settings (Sec. 2.2.3). We also find that the every-layer-MoE layout relies much more heavily on shared
experts, whereas adding shared experts to the interleaved layout has little or no benefit. Our first feedforward layer is dense (DeepSeek-AI et al., 2025a; Kimi Team et al., 2026; Dai et al., 2024), and we use SwiGLU
(Shazeer, 2020) for both dense and MoE feed-forward layers.
We adopt the LatentMoE design (NVIDIA et al., 2025), where a shared down-projection is applied before
the all-to-all dispatch. The latent representations are then projected back to their original dimension after
the all-to-all combine. Importantly, routing decisions are based on the original representation, and each
compressed representation is routed to 8 out of the 512 experts with softmax gating.
We use global-batch load balancing loss (Qiu et al., 2025; Yang et al., 2025) where the empirical expert frequencies are obtained by aggregating across both the data parallelism workers and micro-batches within the
same global batch. We found the aggregation strategy to matter much more than the load balancing loss type.
The GShard-style loss (Lepikhin et al., 2020) that we use performs similarly to the loss-free variant (Wang
et al., 2024a) as long as global aggregation is ensured.
Notably, we observed that the experimental results regarding the optimal load-balancing methodology
can depend on the expert capacity. Under finite capacity, even when the token-dropping strategy is carefully
designed to avoid subtle causal leakages and the dropping rate is kept low with a generous capacity budget,
the resulting conclusions can still differ from those obtained in settings without dropping. We therefore
converged to a fully dropless MoE implementation (details in Sec. 2.8.1) which supports variable message
size for all-to-all communications and ensures bounded memory usage under high imbalance.

6

Model

Active

Total

Layers

Hidden

FFN

Down
Proj

Expert
FFN

Top-k/Experts

KV/Q

L12
L18
L24
L30
L36
L42
L66
L78

365M
760M
1.5B
2.6B
4.0B
6.1B
21.7B
35.6B

3.9B
13B
30B
58B
100B
159B
615B
1015B

12
18
24
30
36
42
66
78

1024
1536
2048
2560
3072
3584
5632
6656

2048
3072
4096
5120
6144
7168
11264
13312

512
768
1024
1280
1536
1792
2816
3328

1536
2304
3072
3840
4608
5376
8448
9984

8/512
8/512
8/512
8/512
8/512
8/512
8/512
8/512

8/16
8/16
8/24
8/32
8/32
8/40
8/64
8/80

MAI-Base-1

34.7B

962B

78

6656

13312

3072

10240

8/512

8/80

Table 1. Configurations for all model sizes in the MAI-Base-1 architecture family. The (Expert-)FFN sizes refer
to the output size of the first linear layer, which is 2x of the input size for the second linear layer due to SwiGLU.
The configuration for MAI-Base-1 is slightly different from L78 to facilitate training and inference efficiency.

2.2 Model Ablation Methodology
We now describe the experimental setup used to evaluate different architectural and data-related design
choices for pre-training. A key consideration is the role of scale: the apparent benefits of model innovations
or new datasets often diminish as the compute budget increases. Accordingly, before adopting changes to our
baselines, we must gather sufficient supporting evidence across different scales. In the following subsections,
we introduce the main components that enable us to carry out this process in a principled and reproducible
manner: scaling ladders and efficiency gains.
2.2.1 Scaling Ladder
All ablations are done specifically with scaling properties as the central focus. To achieve this, we utilize a
scaling ladder: we train different model sizes at a constant number of tokens per (active) parameter (TPP)
for any ablation, and compare the scaling curves to our baseline. The TPP to use depends on the nature of
the experiment. For instance, most architecture ablations are conducted near the Chinchilla optimal region
(Hoffmann et al., 2022) at 100-200 TPP, while our main run is typically over-trained at much higher 5001,000 TPPs to produce a relatively more compact model suitable for heavy inference needs. Ablations are
performed using the latest ladder and the accepted changes become part of the next baseline ladder configuration, and the process repeats.
For our architecture family described in Sec. 2.1, a model configuration is fully specified by a single
parameter: the number of layers L. For the 5:1 local to global attention ratio that we use, L must be a multiple
of 6 so that the last attention layer applies global attention. The hidden size D is then determined by D =
L × 256
3 to maintain the same aspect ratio across the ladder. This choice of aspect ratio is similar to that
of some recent models (OpenAI, 2025; Liu et al., 2024; Gemma Team, 2024) and leads to more hardwarefriendly values for D in our setup since L is always a multiple of 6. The number of query heads is set to L,
rounded up to the nearest multiple of 16 for ease of serving with tensor parallelism. Each dense feed-forward
layer expands the hidden dimension by a factor of 2. For LatentMoE layers, we use a compression factor of
2× and expand the compressed representations by a factor of 3× within each expert.
The details of the full scaling ladder are shown in Tab. 1. The final architecture of MAI-Base-1 has 78
layers. While it is based on L78 in the ladder, we revised its expert input size slightly for DeepEP (Zhao et al.,
2025a), which requires the hidden dimension for all-to-all collectives to be divisible by 512.

7

MoE every layer (8/384)

MoE every layer (7+1 shared/384)

Eval Category

EGFLOPs

EGTime

EGFLOPs

EGTime

General
STEM
Math
Code
Multilingual

0.88
0.93
0.94
0.94
0.94

0.69
0.73
0.74
0.74
0.75

0.99
1.04
1.06
1.03
1.05

0.78
0.82
0.84
0.82
0.82

Weighted Average

0.94

0.73

1.03

0.82

Table 2. Efficiency gain for two MoE-every-layer variants over the interleaved layout of MAI-Base-1 (8/512 MoE
+ dense FFN). Both variants are near the baseline when measured by EGFLOPs , but are clearly behind on EGTime .

2.2.2 Efficiency Gain
In our architecture and scaling discussions, efficiency gain (EG) measures how much higher a training cost
the baseline model would need to match an evaluation metric reached by a given candidate model (Kaplan
et al., 2020; Hoffmann et al., 2022). In most cases, the evaluation metric is an aggregated evaluation loss
defined using our pre-training evaluation suite (Sec. 2.3). We first fit a scaling law to the baseline ladder,
L = f (C) = AC −α + E

(1)

where C denotes the training cost such as FLOPs or time with the given infrastructure. A is the scaling
coefficient that controls the overall magnitude of the reducible loss term, α is the scaling exponent that
controls how fast the loss decreases with more compute, and E is the irreducible loss. For a candidate run
achieving L′ with cost C ′ , we compute the baseline cost budget required to reach the same loss as f −1 (L′ ),
and define EG as
f −1 (L′ )
(2)
EG =
C′
As an example, EG = 1.3 means that the baseline model would require a 30% higher cost to reach the
candidate model’s loss (Liu et al., 2025a; Dey et al., 2023). We further perform ablations at different cost
budgets to obtain a series of EG vs. cost, which helps us in finding improvements that persist as the scale
increases.
We most commonly use FLOPs to define the cost C, which intentionally does not account for the wallclock efficiency that can be achieved in training. Implementations of established architectures have often
accumulated numerous performance optimizations over time, which can make them appear stronger than
newer variants. By decoupling the metric from FLOPs utilization (MFU) (Chowdhery et al., 2023), we can
look at how architectures may stack up against each other if equal effort is given to optimizing their implementations. However, in cases where we do care about hardware efficiency given our existing stack, we use
the time definition for cost C above. In those cases, we refer to efficiency gain as EGTime explicitly.
2.2.3 Model Ablation Examples
We use ladder and EG comparisons extensively in our day-to-day ablations. Below we present two sets of
experiments that demonstrate how EGs may vary across different evaluation categories, and how EGs can
be extended to reflect co-design factors with our infrastructure.
Example 1: Sparsity allocation. Tab. 2 compares our interleaved layout with high-sparsity MoE and
dense FFN against the more common design of using medium-sparsity MoE layers throughout. Experiments are conducted in a sparsity-controlled setup, in which all model families share similar total-to-active
8

Top 8 / 512 experts

General

1.5

STEM

1.5
1.414

1.3
1.213

1.2
1.1

1.4
1.326

1.3
1.2

1.181

1.1
1

1
0.9

5

5

1020 2

1021 2

5

1.199

1.2
1.1

EGFLOPs

1.392

1.3

1.4

1.4

1.3

1.3

1.2
1.129
1.091

1.1
1

1
0.9

1021 2

5

5

1020 2

5

1021 2

5

5

1.354
1.189

1.1

0.9

5

1021 2

1.2

1

FLOPs

5

Weighted Average

1.5

0.9

1020 2

1020 2

FLOPs

Multilingual

1.5

1.4

5

5

FLOPs

Code

1.5

5

EGFLOPs

1021 2

FLOPs

EGFLOPs

1.1

0.9

5

1.202

1.2

1

1020 2

1.332

1.3

0.9

5

Math

1.5

1.4

EGFLOPs

1.4

EGFLOPs

Top 8 / 1024 experts

EGFLOPs

Top 8 / 256 experts

5

1020 2

FLOPs

5

1021 2

5

FLOPs

Figure 3. Pre-training efficiency gains (Sec. 2.2.2) across eval task categories with increasing sparsity of model
families. Results are obtained by training a model ladder (Sec. 2.2.1) for each sparsity level. Since every data
point is compared against the scaling law (Eq. 1), EG for the baseline raw data points may not be exactly one.

parameter ratios; this is achieved by fixing top-k (8, or 7+1 with a shared expert (Dai et al., 2024; Qwen
et al., 2025)) while adjusting the expert expansion rate and number of experts for the MoE-every-layer families. We report two versions of EG defined along two cost dimensions: FLOPs and training time, measured
on ladder models L12–30 described in Sec. 2.2.1. While MoE-every-layer combined with shared experts
achieves an EG of 1.03 in FLOPs, the interleaved paradigm offers the better tradeoff once training MFU is
taken into account, as reflected by EGTime < 1.
Example 2: Sparsity scaling. A scalable architecture design should yield healthy improvements with
increased sparsity. Fig. 3 demonstrates that our architecture family carries this property, showing consistent
efficiency gains as we increase the number of experts from 256 to 1024 with top-k = 8 (MoE sparsity level
from 32× to 128×). For MAI-Base-1 we select the top-8/512 configuration to balance model quality with
training and inference efficiency, and leave further exploration of sparsity scaling for future work.

2.3 Evaluation Methodology
We use a suite of internal benchmarks focused on NLL tasks for our experimentation and progress tracking.
These come from different sources: vendors who have created data fully held out from training, internal
sources not present on the web, and web sources that we are careful to remove from our training data. Examples of our benchmarks are listed in Tab. 3, and we discuss our motivation for using NLL evaluation
benchmarks in Sec. 2.3.2. We report our evaluation results after pre-training in Sec. 2.7.
In total, we have nearly 40 such benchmarks grouped into 5 different categories: Code, STEM, Math2 ,
General Knowledge, and Multilingual. When we need to aggregate these into a single number for direct EG
2We choose to explicitly up-weight math and treat it differently from the more broad STEM category.

9

comparisons (Sec. 2.2.2) or for ranking models, we use the following formula:
Target = 0.5×Coding+0.175×STEM+0.175×Math+0.1×General knowledge+0.05×Multilingual (3)
These explicit weights allow us to codify the decisions about the relative priority and importance of each
set of benchmarks. Our focus on downstream performance on code and reasoning tasks is reflected in the
larger weights we assign to those categories in pre-training.
To compute the individual category scores in Eq. 3, we first normalize the raw NLL results using a fixed inhouse reference model as a baseline, then take the uniform average across all the benchmarks in that category.
All evaluated models use identical tokenizers, so NLL values are directly comparable. Note that we choose
to elevate mathematics to its own category, while STEM focuses on science, technology, and engineering.
Category

Evaluation Data

Source

Coding

Microsoft code and pull requests

Internal private projects

Human-AI coding sessions

Internal testing of previous models

STEM

Worked solutions to graduate-level STEM
problems

Commissioned from vendor

Math

Worked solutions to advanced math
problems

Commissioned from vendor

General knowledge

Online Community Discussions

Public web forums

Human-AI interactions

Internal testing of previous models

Pyramidal trivia

Publicly available databases deduplicated
against training data

Hard trivia questions

Commissioned from vendor

Multilingual Human-AI interactions

Internal testing of previous models

Multilingual

Table 3. Example types of data within our NLL evaluation suite. All examples are carefully deduplicated from
any training data.

2.3.1 Public Evaluation Decontamination
Publicly available evaluation benchmarks have been helpful for guiding the development of many of our
models. As the importance of AI models has grown in recent years, there has been an increase in the leakage
of evaluation datasets into sources of training data. This is particularly common on GitHub, where many
researchers and developers of AI share their work. Many common evaluations are published on GitHub in
their original form (Austin et al., 2021), and nearly every benchmark is replicated there many times, typically with solutions, generations from models, etc. Many public evaluations are derived from some of the
online sources we use for training, but with additional curation processes (for example (Wei et al., 2024a;
Hendrycks et al., 2020)). As our training sets have grown in scale and coverage, the influence of that overlap
becomes significant. Similar to prior works (Godey et al., 2025), we’ve observed in experiments that this
contamination can lead to counterintuitive results, such as data that is nominally meant to improve coding
performance also leading to an improvement in long-tail general knowledge evaluations.
We have used several methods for detecting and removing leaked evaluation examples in our training
data. All data from huggingface.co and mirror domains are removed, and a universal 20-gram fuzzy
deduplication is applied with a similarity threshold of 80% to all our training sources. We find that these
methods accurately remove a significant number of leaked examples, but they are imperfect.
10

In recognition of this, we have developed private benchmarks for our own use which we are confident
are not found elsewhere on the web.
2.3.2 Comparison of Accuracy and NLL Evaluations
We use internal proprietary evaluations for day-to-day development. These evaluations are curated by members of the MAI team, with some commissioned from data vendors who employ domain experts, and others
collected from domain experts across the global Microsoft organization.
For pre-training, we choose to focus on evaluations with an NLL scoring method rather than multiple choice, generative, or other formulations. Evaluations that measure how many questions a model can
correctly answer are convenient for comparing across models and to human benchmarks, but they have a
number of operational challenges outlined below.
Efficiency and cost of evaluations. Many frontier benchmarks require chain-of-thought reasoning
(Phan et al., 2025; Rein et al., 2023), tool use, or other generations. This autoregressive generation is expensive and time-consuming. Training frameworks and configurations are often not optimized for the fast
autoregressive inference suited to these evaluations. The use of more efficient inference frameworks can
accelerate these evaluations, but introduces additional complexity and support for architectural variants.
Evaluations with open-ended or natural language answers often require the use of a judge model, adding
further cost. In contrast, NLL evaluations are the same fundamental next-token-prediction objective as pretraining and can be run very efficiently. By lowering the cost in time and compute of each evaluation, we
can run more exhaustive evaluations and ensure consistency across every experiment.
Sensitivity to confounding factors. Evaluations can be highly sensitive to seemingly minor variations
in the pre-trained model’s behavior. For example, MMLU (Hendrycks et al., 2020), MMLU-Pro (Wang et al.,
2024b), and related benchmarks (Yue et al., 2024, 2025; Singh et al., 2025b) have been valuable for assessing
pre-trained knowledge, but their multiple-choice format implicitly assumes that a model has acquired the
ability to interpret and answer multiple-choice questions—a capability that typically emerges only at surprisingly large scale when evaluated in pre-training (Du et al., 2024). Although these tasks are sometimes
evaluated using an NLL-based scoring scheme over logits for A, B, C, and D, many questions require more
than factual recall, and free-form generation is often a more faithful evaluation protocol.
Similarly, MATH (Hendrycks et al., 2021) requires strict adherence to formatting conventions such as
wrapping answers in \boxed{}, and MBPP (Austin et al., 2021) exposes models to inconsistencies between
Unix-style newlines (\n) in the shared prompt and Windows-style newlines (\r\n) in the problem statements. Minor formatting discrepancies in pre-training data, especially when they vary across sources, can
significantly influence how models respond to such inconsistencies. We have observed interactions of this
kind across many of our experiments, complicating the interpretation of results and increasing the likelihood of misinterpretation by both new and experienced researchers.
NLL evaluations are more robust to such issues. At every prediction step, the model is conditioned on
the ground truth prefix. This teacher-forcing setup limits the degree to which a minor error can compound.
Our conclusions follow prior work showing that loss- or perplexity-based metrics can provide higher-signal
model-development feedback over tasks with formatting choices (Heineman et al., 2025; Du et al., 2024).
Complexity of construction. Building a high-quality Q&A evaluation requires substantial and carefully
coordinated effort. Multiple iterations of data collection, difficulty calibration, deduplication, and quality
control are typically necessary before an evaluation reaches an acceptable standard, and each stage must
be carried out in close collaboration with domain experts. Designing novel questions is itself a nontrivial
challenge, particularly at the frontier of domain knowledge.

11

Figure 4. Pipeline for processing HTML pre-training data. We start with both a proprietary crawl and Common Crawl which goes through HTML extraction before filtering based on various heuristics. We then perform
exact and fuzzy deduplication, cross source deduplication, and embedding generation. This data is then further
processed by different pipelines; see Appendix B for the specifics of these pipelines.

By contrast, the barrier to entry for a NLL-based evaluation is considerably lower. Any topic-relevant
content can serve as an initial corpus, and subsequent improvements–such as imposing additional structure,
pruning to more representative samples, or incorporating more advanced material–translate directly into
incremental gains in evaluation quality.

2.4 Pre‐training Data
MAI-Base-1 is trained on a mixture of publicly available and licensed human-generated data. We compile
a high-quality, diverse set of pre-training data covering web, public GitHub code, books, academic papers,
news, multilingual text, and domain-specific materials. We choose not to use language-model-generated
synthetic data for pre-training, and we make an effort to avoid and remove AI-generated content within
collected data sources (Appendix B).
All of our pre-training data is processed in-house from one of our base sources: HTML and PDFs from
the web, books and journals, and public GitHub code. We do not use any open source training datasets,
and we exclude common machine learning repositories from our web data, such as huggingface.co and
similar sites. We repeatedly found careful iteration on data quality, not just quantity, to be paramount not
12

Source family

Knowledge cut off date

Web HTML pages
Web PDFs
Public GitHub Code
Books and journals

September 2025
December 2025
June 2025
March 2026

Table 4. Knowledge cut off dates for our training data sources.

only for pre-training results, but also for downstream performance on reasoning benchmarks. The subsections below describe the common techniques we apply when processing each of our major data sources. For
specifics on the data pipelines for each individual source, with full technical details, see Appendix B. An
overview of our data processing pipeline for web data is shown in Fig. 4.
2.4.1 Data Sources, Licensing, and Governance
The publicly available portion of our data is collected in accordance with applicable terms of use and industry
standards for web controls. For web data, we use a proprietary crawler that respects the Robots Exclusion
Protocol (robots.txt) and related meta-tag and HTML controls, enabling site owners to manage how
content on their sites is accessed and used. We also exclude sources that violate Microsoft Responsible AI
policies or appear on the Office of the United States Trade Representative (USTR) Notorious Markets list.
Our training corpus also includes datasets acquired from third-party providers through commercial
agreements. Third-party datasets are subject to diligence processes to assess data fidelity, ownership, and
applicable usage rights, and are governed by confidentiality terms and conditions. Knowledge cut off dates
for the various sources are shown in Tab. 4.
We did not use private customer data or data from Microsoft products and services for pre-training,
except where users have explicitly opted in or where use is covered under applicable agreements, with respect
for user opt-outs. Prior to training, our entire corpus is processed using PII-risk and safety filtering; details
on these steps can be found in Appendix B. For privacy, legal, safety, and competitive reasons, we do not
disclose the full list of datasets or data providers.
2.4.2 HTML Extraction
A large portion of our data comes from the web, where trainable content needs to be extracted from the raw
HTML. There are many ways to do this, and resulting quality differences can often be quite subtle. Some of
the content we are most interested in – mathematics, code, etc. – is not represented in a consistent way across
the web, and many off-the-shelf methods end up dropping large amounts of this key data, while retaining
the surrounding text. Tables and other structured content are also often quite important, but preserving this
data requires some care.
We do not use a single extraction method for all sources; instead, we apply different approaches depending on the structure and reliability of each domain:
• Source-specific structured parsers are used for standardized formats such as HTML or XML, where
schema-aware parsing enables accurate conversion into textual representations.
• Hand-crafted extractors, implemented with tools such as BeautifulSoup (Richardson, 2026), are applied
to domains that exhibit consistent structure but are not well handled by our general heuristics, or where
the value and volume of content justify additional engineering effort.
• LLM- and agent-based processing is employed for domains requiring targeted extraction, normalization,
or semantic filtering beyond what deterministic rules can provide (Mahabadi et al., 2025). In all cases

13

where we use this approach, the LLM only ever chooses to keep or remove text from the original source
text and is unable to add additional synthetic content to the output.
• Training on raw content is used when further processing risks discarding important information. For example, Wikipedia’s bespoke markup language, wikitext (MediaWiki, 2026), lacks mature tooling compared
to HTML, and elements such as infoboxes are not always faithfully preserved by existing parsers. Although
wikitext is roughly 3× more verbose, we find that training on the complete raw markup yields better results than relying on stripped-down conversions. For high-value, low-volume sources like Wikipedia, this
tradeoff is well justified.
2.4.3 Deduplication
Models at the scale and sparsity of ours possess an exceptional capacity to acquire and recall detailed knowledge. While this capability is central to their effectiveness as generalist systems, it also increases the risk
of memorization and overfitting to training data (Lee et al., 2022; Abbas et al., 2023). When memorization
occurs, the model fails to generalize the underlying concepts, leading to degraded performance in other
domains. A primary driver of such overfitting is repetition within the training corpus.
Large-scale web data contains substantial redundancy: many documents are near-duplicates, differ only
by minor formatting changes, or are replicated across multiple sites. Without careful filtering, a model may
be exposed to numerous instances of the same content. As model capacity increases, the impact of this
redundancy becomes more pronounced. In particular, predictive scaling behavior is sensitive to the effective number of unique tokens: larger models show degraded scaling when trained on corpora with reduced
novelty, because they exhaust the supply of new information earlier. Once the dataset’s unique content is
saturated, additional training tokens provide little benefit, limiting further improvement. Across many experiments, we consistently observe that rigorous deduplication and removal of redundant data improve both
pre-training metrics and downstream reasoning benchmarks.
Given the importance of limiting redundancy, our pipeline incorporates multiple deduplication stages,
each targeting a different class of redundancy. All of our data, regardless of source, receives one or more of
these deduplication treatments. For the specifics on how each of the sources (web HTML and PDFs, books
and journals, public GitHub code) is handled, see the full technical details in Appendix B. Here we describe
the variety of techniques that we employ:
• Boilerplate removal. Web HTML pages often contain repeated boilerplate text. Using line-occurrence
statistics within and across documents, we remove elements such as headers, navigation bars, footers, sidebars, and redundant paragraphs introduced by parsing artifacts.
• Exact duplicates. Identical content can appear multiple times due to republication across sites or repeated
snapshots caused by system-level faults. We remove all exact byte-level and hash-level duplicates.
• Fuzzy duplicates. We apply MinHash Locality-Sensitive Hashing(LSH) based fuzzy deduplication (Broder,
1997) with a similarity threshold of 0.8, following the configuration of Smith et al. (2022).
• Templated web pages. Many sites generate pages from a shared template with only minor lexical variation
(e.g.,“calculator” web pages with raw arithmetic tables). We skeletonize each page to its most frequent
tokens and perform fuzzy deduplication over these templates to eliminate large families of near-identical
pages.
• Semantic duplication. Documents produced independently can still be highly similar due to shared context or canonical problem formulations. This is especially common in code datasets, where well-known
programming exercises recur across homework sets, exams, interviews, and competitions. Although authored independently, solutions often converge (e.g., standard traversals of a binary search tree). Such

14

clusters are abundant in organic datasets, and removing them improves model robustness and task diversity (Sorscher et al., 2023; Abbas et al., 2023; Tirumala et al., 2023). We use an Qwen3-Embedding0.6B (Yang et al., 2025) model to identify semantically similar documents and retain only a limited number
of representatives per cluster.
We apply these deduplication techniques both at the early stages of each processing pipeline and again
across datasets as a final step before training. Historically, we managed overlap among training sources using explicit filters–for example, excluding the Wikipedia domain from all web-crawl data. However, as the
diversity and coverage of our sources have increased, and as our processing pipelines have become more
complex, opportunities for unintended overlap across datasets have grown.
To address this, we perform cross-dataset deduplication using a global drop-order over datasets. When
fuzzy or semantic duplicates are detected, the instance is retained only in the highest-ranked dataset in which
it appears and removed from all datasets with lower drop-order priority. The choice of drop-order is therefore critical when interpreting experimental results and assessing the contribution or value of individual
datasets. Modifications to one dataset can introduce new overlaps, effectively shifting data from one source
to another even when no new content has been added.
2.4.4 Filtering and Categorization of Data
A central goal of downstream processing is to convert large, heterogeneous raw corpora into data that is
both useful for pre-training and controllable for data mixture optimization (Sec. 2.5). Across sources, we
first remove data that is unlikely to contribute positively to training, including spam, restricted or policysensitive content, and other source-specific noise. We then categorize the remaining data into interpretable
buckets, such as quality tiers, language groups, topical categories, educational value, educational level, source
type, and domain-specific subcorpora.
The exact filtering and categorization strategy varies by source, since different corpora expose different
signals and failure modes. We therefore apply and combine several classes of techniques:
• Leveraging metadata signals, such as domain names, filenames, repository metadata, PDF creator and
producer fields, and document-level metadata.
• Source-specific heuristics, such as web text-quality filters, OCR-artifact filters, math-aware filters for
STEM content, and path- or content-based filters for generated code.
• Learned classifiers, including fastText-style classifiers (Joulin et al., 2016) and embedding-based models
for language, topic, educational value, educational level, quality, and other semantic attributes.
• Prompted LLMs, used selectively for higher-value or more ambiguous decisions such as section-level extraction, quality judging, and nuanced topic labeling.
• Manual exploration and labeling, used to identify failure modes, validate filtering precision, audit highimpact source categories, and construct training data for classifiers and LLM judges.
Together, filtering and categorization transform processed source corpora into a structured collection
of data buckets. Filtering improves data quality by removing low-value or problematic content, while categorization organizes the remaining corpus into interpretable dimensions that are useful for data mixture
optimization. This structure enables controlled ablations across source families, quality tiers, topics, educational levels, languages, and source-specific formats. Further implementation details for each major source
are provided in Appendix B.
2.4.5 Data Ablations
Each processed pre-training dataset goes through rigorous ablation. We use two approaches for data ablation:
single-source ablation and scaling-ladder ablation. Single-source ablation is an isolation methodology used to
15

131M
2.75

Code Validation Loss

2.50
2.25

933M

2.00
1.75

3B

1.50
1.25
1.00
2.25

2.50

2.75

3.00 3.25 3.50 3.75
Web HTML Validation Loss

4.00

4.25

Figure 5. An illustrative example of the frontier of data mixing. 183 models are trained from scratch with equal
TPP at 3 different model scales on 61 diverse mixtures of Web HTML, Code, and other data. The solid line
indicates the frontier of validation loss performance for Web HTML and Code. Models on this Pareto frontier
are the mixtures where these two components dominated, and those off the frontier had a larger fraction of the
‘other’ subset.

quantify the marginal utility of a specific dataset, and attribute its contribution to NLL-based evaluations.
We upweight the target data to 50% in the mixture and train from scratch. For scaling-ladder ablations, we
use the scaling ladder described in Sec. 2.2.1 and ablate the data within the full mixture to forecast how a
data-curation decision will perform at the final target scale and token horizon, in the context of all other
datasets. Data-source downsampling is performed in the ladder ablation to mimic the multi-epoch nature of
the target model.

2.5 Selecting a Data Mixture for Training
The data sources sampled during training and their relative proportions significantly affect the resulting
model. Given a fixed compute budget and a corpus of hundreds of heterogeneous sources, we must determine
how to weigh them.
To achieve this, we first define an objective function. As illustrated in Fig. 5, a given set of target capabilities (e.g., coding or general knowledge) can yield multiple Pareto-efficient mixtures, where it is impossible
to improve one capability without degrading another. We must therefore assign relative importance to these
different capabilities. Specifically, we choose to minimize Equation 3, an aggregate over a suite of held-out
NLL evaluations.
Optimizing the data mixture requires balancing trade-offs between domains of interest, data quality, the
volume of unique tokens available, and the maximum number of times a dataset can be repeated before
encountering diminishing returns or overfitting.

16

2.5.1 Challenges to Optimization
The choice of datamix has a significant influence on the resulting model, and so we want to take a principled
and structured approach to this problem. An effective technique must deal with several challenges:
• The definition of utility. How do we concretely define the goal against which to optimize? Our overarching
goal is to develop models that are effective in real-world use, but running a full post-training process for
each candidate data mixture would be prohibitively expensive.
• Vast search space. As the number of datasets grows to the hundreds, the space of datamixes is so large that
an exhaustive search is not computationally feasible.
• Scale-dependent effects. One data source may be particularly useful for models at smaller scale, while
another is more useful at large scale (Ye et al., 2025).
• Cross-dataset interactions. Datasets are both complementary and substitutive for each other in different
ways. The utility of a dataset cannot be measured independently of the rest of the mixture.
• Multi-epoch effects. Datamixes cannot be evaluated in isolation: training horizons matter (Chen et al.,
2026a). While tempting, placing high weight on high quality but small datasets can lead to diminishing
returns when the training horizon is large, as the dataset ends up being consumed many times. In the worst
case, this can lead to overfitting.
• Compute cost. Training many models with various data mixes quickly becomes expensive, especially when
trying to explore an extremely high dimensional search space.
2.5.2 Forecasting‐Based Approaches
One class of approaches to data selection is to train many models at significantly smaller scale and then build
a predictive model over these model’s evaluation results. From these fit-functions on the smaller models, one
can try to estimate the globally optimal data mixture or, at least, guide the search. This family of approaches
includes methods like RegMix (Liu et al., 2025b). One key feature of these techniques is that by relying on
small models, they enable rapid iteration.
We experimented with variants of these methods, sampling data mixtures based on a baseline mixture
and training several thousand small models, each with between 760M and 4B active parameters (L12-L36
models as per Tab. 1) – examples of the Web / Code data frontier are shown in Fig. 5. For each model, we
compute our full NLL suite looking at correlations between different data subsets and different evaluations
– both aggregated and individual – an example of which is shown in Figs. 5 and 7. Ultimately, we assign a
single score for each mix, as given by Eq. 3 in Sec. 2.3, which we attempt to globally optimize (minimize).
A case of scale dependence in practice. During our data-mixing experiments, we uncovered an empirical finding that challenged one of our core scaling assumptions: the idea that the relative ordering of
two datamixes – which one yields better evaluation performance – is preserved as compute increases. This
assumption, often referred to informally as the rank invariance hypothesis (Liu et al., 2025b), is appealing
because it suggests that inexpensive small-scale experiments can reliably guide decisions for large-scale runs.
However, we found this to not always be the case.
In an earlier model generation, we sought to measure the sensitivity of coding and STEM reinforcement learning to pretraining data mixtures. We produced two candidate mixtures with different mixture
optimization methods and weightings of our evaluations: a code-heavy-mix (approximately 50% code,
predicted to be especially strong on our Coding category) and stem-heavy-mix (STEM data significantly
upweighted, to target the STEM and Math categories). Intermediate scale verifications were run, followed

17

1.24

1.20

code-heavy-mix
stem-heavy-mix

1.225
1.200

1.18

Held-Out STEM

Held-Out STEM (final)

1.22

1.250

stem-heavy-mix (5B)
stem-heavy-mix (23B)
code-heavy-mix (5B)
code-heavy-mix (23B)

1.16
1.14
1.12

1.175
1.150
1.125
1.100

1.10

1.075

1.08
1023

1024

Training FLOPs

1.050

0%

25%

50%

75%

Training progress (100% = 20T tokens)

100%

Figure 6. Rank non-invariance in data mixture scaling. (left): stem-heavy-mix performs better on a heldout STEM NLL evaluation at small scale, but code-heavy-mix performs better at larger (23B) scale. (right):
NLL of the STEM evaluation throughout training for the two 23B active parameter models for different data
mixtures.

by 23B active parameter models on each mixture for approximately 20T tokens (roughly equivalent to L66
as per Tab. 1). No changes were made other than the weighting of the training sources.
Results are shown in Fig. 6. As expected from the low-scale results, stem-heavy-mix outperformed
code-heavy-mix on NLL STEM evaluations early in training. However, the STEM evaluation curves
crossed midway through training, with code-heavy-mix eventually surpassing stem-heavy-mix. This
contradicts the hypothesis that the relative ranking of datamixes is preserved as training compute is scaled
up.
From inspection of training and validation loss trends of individual sources, we identified two data
sources that had high quality STEM content, but more fuzzy duplication than our other datasets and
less diversity of content. These two sources had 11.8% weight in stem-heavy-mix, but just 0.3% in
code-heavy-mix. Our hypothesis is that these sources were very helpful for the smaller model, but their
lack of diversity was inherently less useful at larger scale.
Following this result, we have put more emphasis on the scaling performance of candidate data mixtures
in addition to their performance at a fixed experimental scale. Furthermore, in future data mixing studies,
we paid extremely careful attention to the scaling properties of data mixes via our ladder approach.
2.5.3 Final Mix Selection
Because of the high number of datasets and our desire to validate them across multiple scales, we adopted
a hierarchical approach to improve on our previous best data mix. We divided the data into about 10 categories such as coding, STEM, PDFs, and general web. Then we performed alternating local and global
optimizations:
• Local Search. We keep all high-level categories fixed, and locally vary the weights within a single subset –
for example, varying the weights between code files, PRs, and commits while keeping general web, STEM,
etc. weights frozen.
• Global Search. We keep the relative make-up of each high-level bin fixed, and vary the relative weight

18

Graduate Level Physics NLL

NLL

Web PDFs

Web: General
0.99

0.99

0.98

0.98

0.98

0.97

0.97

0.97

0.96

0.96

0.96

0.95

0.95

0.95

0.94

0.94

0.94

0.93

0.93
Less

More

0.93
Less

Web: Math

NLL

Web: STEM

0.99

More

Less

0.99

0.99

0.99

0.98

0.98

0.98

0.97

0.97

0.97

0.96

0.96

0.96

0.95

0.95

0.95

0.94

0.94

0.94

0.93
Less

Amount of Data Source

More

0.93
Less

More

Multilingual: stem

code

0.93

Amount of Data Source

More

Less

Amount of Data Source

More

Figure 7. For a vendor-created graduate level physics evaluation set, we show the relative contribution of different
datasets (lower NLL is better). We sample different datamixes, train on each of them, and evaluate the resulting
models; then, we look at correlations between the final NLLs and the mixes’ data composition. We see clear
positive trends with our PDF datasets, math and STEM data extracted from the web. Our general web corpus is
mostly neutral, while adding more code to the mix (instead of others) does not seem to help with Physics.

between different subsets (e.g., up-weighting STEM and PDFs and reducing the weight of all other components). Fig. 7 illustrates how this process works.
Throughout these searches, we cap the maximum number of repetitions of any given dataset at 8, to safeguard against overfitting and the diminishing returns from looping over the same data multiple times (Chen
et al., 2026a).
After performing multiple iterative rounds of global and local data optimization, we selected a few
promising candidate mixtures that minimized our NLL objective function. We trained these models for
approximately 2.8× more compute than that used for global mixing and selected the best candidate. After
these adjustments to the data mix procedure, we saw good scaling in this scale-up validation step, where the
optimal candidate no longer changed with scale.
Tab. 5 summarizes the resulting composition. Each source family contains several datasets, and the number of epochs per dataset varies. Some datasets could potentially belong to several categories (e.g., a STEM
dataset in French), and for the table, we assign each dataset to the first matching row from top to bottom. In
our final mixture, we end up with around 300 billion high-quality math tokens. These are sampled 5.28×
on average, the most of any source family. The bulk of our training mixture is coding data however, coming
in at 16.4T training tokens, with just over 2 epochs on average. Our web text and PDF data are each seen less
than once on average (0.55× and 0.53×), meaning the full available corpus of those sources is not exhausted
even over a 30T-token run. Note that for both PDFs and Web text, math and stem components are counted
in subject-specific categories. Our multilingual corpus is the most aggressively downsampled: 8.1T unique
tokens are available, but the final mix consumes only 0.5T (0.06×) – again noting that domain-specific multilingual data is included within different categories.
19

Source family

Unique tokens (T)

Training tokens (T)

Mix Percentage (%)

Avg. Epochs

Code
STEM
Math
Books and journals
PDFs
Web text
Multilingual (other)

7.4
2.2
0.3
0.6
2.7
8.1
8.1

16.4
4.7
1.6
0.9
1.4
4.5
0.5

54.6
15.8
5.4
3.1
4.7
14.9
1.6

2.22×
2.17×
5.28×
1.65×
0.53×
0.55×
0.06×

Total

29.2

30.0

100.0

1.03×

Table 5. MAI-Base-1 pre-training data composition. Unique tokens is the deduplicated token count per source
family. Training tokens is the number of tokens consumed from that family over the full run. Avg. Epochs is the
ratio of training tokens to unique tokens; values above 1× indicate repeated sampling.

We continue to iterate on our data-mixing objective, the NLL-based evaluations that compose it, and the
algorithms used to propose new candidate mixtures, as each of these components has a substantial impact
on the final datamix. Understanding end-to-end scaling behavior – and identifying the metrics that most
reliably predict downstream performance during pre-training – remains a fundamental open challenge, one
for which we believe significant headroom still exists.
2.5.4 Mid‐training Data Mixture
After pre-training, MAI-Base-1 is mid-trained in two sequential stages as described in 2.6.1. The mid-training
data is drawn entirely from the pre-training corpus (Sec. 2.4); no new or synthetic sources are introduced.
We instead curate a higher-quality subset by filtering and re-weighting the existing mixture, then re-pack
the result at longer sequence lengths for context extension.
Overall, we further bias the mixture towards STEM, math, and code to build a strong foundation for
reasoning RL climbs (Wang et al., 2025b). Starting from the pre-training mixture, we increase the proportion of STEM/math data to 35%, keep code at 55%, and assign the remaining 10% to background sources.
Within each category, we locally tune weights according to single-source microanneals (Team OLMo et al.,
2024), optimizing the same NLL-based objective used during the pre-training mixture search, augmented
with long-context NLL tasks (Sec. C.2) for context extension. Additionally, we apply quality filtering to a
select set of STEM and code sources as described below.
STEM reasoning data. To improve performance on reasoning tasks, we filter documents primarily from
the pre-training PDF corpus using the content quality taxonomy introduced in (Essential AI et al., 2025). We
define a Bloom Analyze heuristic that keeps documents with high technical correctness, at least intermediate
reasoning depth, and a Bloom cognitive processing level at or above Analyze (Anderson and Krathwohl, 2001).
We also remove documents with extraction artifacts or missing primary content. This filter keeps documents
with structured reasoning and analysis, rather than simple factual statements.
Code data. Code data undergoes two additional steps for mid-training. First, we perform file extension
filtering on a per-quality-bin basis, where repositories are grouped into three tiers by a repo-level quality metric. For example, common web assets (HTML, CSS, SVG) are retained in top-tier repositories where they
typically belong to larger frontend projects, but are removed from lower-tier repositories where they are predominantly low-quality standalone pages. Second, we introduce file-level document formatting alongside
the existing repo-level format from pre-training, treating repository understanding and individual file understanding as complementary tasks, which improves generalization on internal file-local NLL benchmarks.

20

Memorization‐aware epoch capping. In addition to filtering for quality, we cap data source exposure
during mid-training to avoid overfitting sources that appear highly memorized by the end of pre-training.
We estimate this using a per-source validation proxy: the fraction of validation loss improvement between
two pre-training checkpoints that comes from tokens predicted with near-certainty (NLL < 0.01). A higher
fraction indicates significant NLL reduction due to memorization or highly repeated structure. We assign
stricter epoch caps during mid-training for such sources while allowing proportionally more exposure to
those with smaller values.
Long context data mixture. Mid-training introduces two stages for extending the context window of
MAI-Base-1 to 64k and then 256k as described in Appendix C. In both phases, we re-pack the data at the
longer sequence length without modifying mixture weights. Doing so allows us to minimize distribution
shift while significantly reducing truncation of existing high quality long context documents (e.g., instructional or academic texts).

2.6 Training Recipe
MAI-Base-1 was trained in three phases with progressively increasing sequence lengths: pre-training, midtraining phase 1, and mid-training phase 2. We describe their training recipes below.
2.6.1 Training Phases
Tab. 6 shows the number of tokens drawn from the data mixes described in Sec. 2.5.3, context length and
the number of GPUs used for different phases. We use expert parallelism 64 with ZeRO-2 for pre-training
and mid-training 1, and we enable ZeRO-3 (FSDP) for mid-training phase 2. Context parallelism is used for
the mid-training phases. The training uses our in-house large-scale training framework (Sec. 2.8).
Phase
Pre-training

Tokens

Context length

GB200 GPUs

30 T

16,384

8,192

Mid-training 1

3.4 T

65,536

8,192

Mid-training 2

150 B

262,144

4,096

Table 6. Training specifications across phases for MAI-Base-1.

2.6.2 Hyperparameters
MAI-Base-1 is optimized with AdamW (Loshchilov and Hutter, 2017) (β1 = 0.95, β2 = 0.925, ε = 10−8 )
and a constant weight decay of 0.1, with reduced weight decay on attention weights (0.01) and embedding
weights (0.005) to limit regularization on parameters that benefit less from it. The global gradient norm is
clipped to 1.0. The learning rate follows a linear warmup of approximately 12 B tokens, then decays along a
cosine schedule from a peak of 2 × 10−4 to a minimum of 2 × 10−5 —a final-to-peak ratio of 0.1× rather than
the more common 0.01× as we found that decaying the LR less improved post-RL results. We apply dropout
0.15 at each layer’s output before the residual add. While high dropout is not standard practice to our knowledge, we find it provides complementary regularization effect alongside weight decay, and observe that it
improves performance on evaluation tasks measured by the scaling ladder. By default the model weights are
initialized from a zero-mean normal distribution with a standard deviation of 0.02, and the output projection weights preceding residual additions are scaled down by the inverse square root of the total number of
residual connections in the model (Radford et al., 2019).

21

1
2

RMSNorm(x0 + F)
router input

Violation rate
Violation rate

Token index

128
255

0

100

200

0

100

200

0

100

max=2.98
min=-1.00

2
0

200

0

25

50

0

Violation rate

0

F(RMSNorm(x0))
attention contribution

0

Token index

Activation

1

(b) ATTN zero init (a) ATTN random init

2

RMSNorm(x0)
attention input

128
255

0

100

200

Hidden dim index

0

100

200

Hidden dim index

0

100

200

Hidden dim index

75

100

max=0.59
min=-0.53

2
0
0

25

50

Expert index

75

100

Figure 8. (a) With random initialization, the attention layer initially produces collapsed representation by essentially performing causal mean pooling across the sequence dimension. High correlations between different
rows can be observed in attention’s contribution, which reduces diversity in token representations and leads to
high imbalance of the subsequent MoE layer. (b) With attention layer’s output initialized as zero the token distribution in MoE layers is better behaved. The violation rate for an expert is its fractional deviation from the mean
token count across experts.

All phases use a global batch size of 134M tokens. The mid-training phases inherit the pre-training hyperparameter setup unless otherwise specified. Mid-training phase 1 uses a cosine decay learning rate schedule
with a peak learning rate of 2 × 10−5 and a minimum of 1 × 10−5 , without warmup. Mid-training phase 2
uses a constant learning rate of 1 × 10−6 , also without warmup.
Attention initialization. Upon initialization, the attention softmax is close to uniform, which effectively
performs average pooling over tokens subject to the causal constraint, as illustrated in Fig. 8. This behavior
reduces the diversity in token representations and can lead to highly imbalanced routing in subsequent MoE
layers, increasingly so with depth. To address this, we initialize the attention output to zero, achieved by
setting the output RMSNorm gains to zero. This means the model initially behaves like a stack of feedforward layers applied to individual tokens, while the cross-token interactions captured by the attention layers
gradually kick in over the course of training. We confirmed that the significant reduction in initial peak
imbalance achieved through this method translates to quality gains as measured by EG (see Sec. 2.2.2).
2.6.3 Numerical Precision
For model training our default weight and activation data type is BF16. We use FP8 E4M3 for GEMMs in
the forward pass, FP8 E5M2 for the data-gradient, and BF16 for the compute of the weight-gradient with
FP32 gradient accumulation (Micikevicius et al., 2017, 2022). All FP8 operations use delayed scaling with a
1024-step history of the absolute maximum value.
We use FP32 in a number of numerically sensitive locations. For activations, this covers any pre-softmax
activations (attention scores, MoE router logits, and the final output logits), MoE combine, and the entire
residual stream all the way from the input embedding to the output. For parameters, this includes the embedding weights, RMSNorm weights, and router weights. The main parameters and the momentum buffers
in the optimizer are kept in FP32, as is all the AdamW computation. The data-parallel all-reduce and the
micro-batch gradient accumulation buffers run in FP32. The MoE routing and the final vocabulary weight
GeMMs are also both kept in FP32.

22

Training Loss

2.5

2

1.5

1

0

5T

10T

15T

20T

25T

30T

Tokens

Figure 9. Pre-training loss curve for MAI-Base-1 (35B active / 1T total parameters) over 30T tokens, shown
without smoothing. Loss recovered quickly from several early-stage spikes. No training batches were skipped,
and no manual interventions were made to the training configuration mid-run.

We fuse casts with adjacent operations (e.g., RMSNorms) where possible. Stochastic rounding (Zamirai
et al., 2020; Ozkara et al., 2025) is applied when gradients flow from higher to lower precision. This occurs because the computation precision within a layer is lower than that of the residual stream, so gradient
downcasts are required in the backward pass.
2.6.4 Training Loss Curve
The training loss curve of MAI-Base-1 is presented in Fig. 9, without smoothing. Several spikes appeared
early in training, but the loss value recovered quickly in each case and we continued the run without interventions. From runtime logging we identified that the spikes predominantly affected coding datasets and
correlated with high expert imbalance under dropless routing: a disproportionate concentration of tokens
in a few experts.

2.7 Evaluation and Comparison with Contemporaneous Models
In this section we compare MAI-Base-1 with contemporaneous base models available, over a subset of the
same NLL evaluations that we use for development, as discussed in Sec. 2.3. One of them is based on the
source code for our internal training stack (Sec. 2.8); the others were commissioned from vendors, so we
are confident that they were not in the training set of any models. We do not use multilingual benchmarks
described on Tab. 3 which are drawn from public sources that we excluded from our own training, but are
unable to make a reliable comparison with those.
We focus on pre-training base models in this comparison and report bits-per-byte (BPB) values which are
invariant across tokenizers. NLL evaluation is not possible through most model APIs, so we have focused on
open-weight models hosted on huggingface.co: DeepSeek v3.2 (DeepSeek-AI et al., 2025b)3 , DeepSeek
v4 Pro (DeepSeek-AI, 2026)4 , Kimi-K2 (Kimi Team et al., 2026)5 and Gemma4-31B (Gemma Team, 2026)6 .
In addition, we include one of our previous-generation 23B models that was also trained for 30T, allowing
us to quantify our progress.
The results are summarized in Fig. 10. MAI-Base-1 shows a clear advantage over models with a similar number of active parameters, achieving lower bits-per-byte across all four held-out tasks. DeepSeek-v4
achieves the best results, with 1.4× active parameters and 1.6× total parameters relative to MAI-Base-1. Our
3 deepseek-ai/DeepSeek-V3.2-Exp-Base

4 deepseek-ai/DeepSeek-V4-Pro
5 moonshotai/Kimi-K2-Base

6 google/gemma-4-31B

23

Held-Out Code (MAI's YOLO repo)

0.25

0.2483 0.2478
0.2441
0.2401

0.24

ma4B)

Gem (31

.2
S-V3 B)

D B/685

(37

MB/61

(23

Bits per byte

0.4038

0.40

0.3978

0.3939

G

(3

0.4459

0.4421
0.4344

ma4B) -V3.2B) I L66B) mi-K2T) ase-1T) 4-ProT)
Gem (31 D7SB/685 M3AB/612 K(i32B/1 MAI-B(35B/1 DS-9VB/1.6
(4
(3
(2

Held-Out Math
0.4280

0.42
0.41
0.40
0.39
0.37

2
L66 )
i-K2 )
-Pro )
se-1 )
V3. )
DSB-/685B MAB/I612B Ki3m2B/1T AI-B3a5B/1T DS-VB4/1.6T
M (
(
(49
(37
(23

0.4511

0.44

0.38

0.39

a4 )
emm 1B

0.45

0.43

0.4149 0.4133

0.41

0.4549

0.44

0.43
0.42

0.46

0.43

i-K2 )
-Pro )
se-1 )
Ki3m2B/1T AI-B3a5B/1T DS-VB4/1.6T
M (
9
(
(4

0.4386

0.44

Bits per byte

66
AI L 2B)

Held-Out STEM

0.45
(lower is better)

Bits per byte

0.2505

(lower is better)

Bits per byte

(lower is better)

0.4627
(lower is better)

0.2594

0.26

Held-Out QA

0.47

0.4075
0.3937
0.3853 0.3844

0.3788

ma4B) -V3.2B) I L66B) mi-K2T) ase-1T) 4-ProT)
Gem (31 D7SB/685 M3AB/612 K(i32B/1 MAI-B(35B/1 DS-9VB/1.6
(4
(3
(2

Figure 10. Bits-per-byte (BPB) comparison of base pre-trained models across four held-out evaluation tasks
(lower is better). MAI models are illustrated in yellow. We also provide an additional data point with 23B (L66
from an older version of our ladder 2.2.1), a prior run of ours trained over the same number of tokens (30T) with
the MAI-Base-1. The internal held-out evaluation tasks used are described in Sec. 2.7.

23B model outperforms the DeepSeek v3.2 base model while using only 62% of its active parameters and a
comparable number of total parameters.

2.8 YOLO: Distributed Training at Scale
You Only Launch Once (YOLO) is MAI’s in-house framework for large-scale training used throughout the
development cycle of MAI-Thinking-1. YOLO is built on top of PyTorch (Paszke et al., 2019) and sits inside
the scheduling and runtime stack described in Sec. L.3.
YOLO is designed to support all phases of large-scale model training, including pre-training, midtraining, supervised fine-tuning, and (the training aspect of) reinforcement learning. It implements the
core training loop including our model definition, sharding, optimizer, dataloading and checkpointing.
We built YOLO from scratch to give us full end-to-end control over the training stack: from kernels to
parallelism to scheduling. YOLO draws from the experience of large-scale training frameworks such as
Megatron-Core (Yan et al., 2026), DeepSpeed (Rasley et al., 2020), and TorchTitan (Liang et al., 2024) and
is co-designed and deeply integrated with the rest of our compute infrastructure and model training. This
allows us to equally prioritize training speed, goodput, determinism, flexibility, and developer agility as
the compute environment and model architecture evolve. The following section describes YOLO’s main

24

components and how they enable optimization with our design principles.
2.8.1 System Overview
YOLO consists of a set of building blocks that implement the Transformer model, as well as the training loop
and any supplementary components such as dataloaders, checkpointing, logging and observability.
Kernels. To efficiently support the numerical recipe at scale (2.6.3), YOLO includes a suite of custom kernels written in Triton, CUDA, CuteDSL, and CUTLASS. These comprise FP8 GEMM kernels optimized
for the forward and data-gradient computations with support for FP8 delayed scaling; grouped GEMMs for
MoE that improve efficiency when each GPU hosts multiple experts—typically 8 in our pre-training runs
(512 experts with expert parallelism size 64)—and support all mixed-precision execution modes, including
FP8 delayed scaling; and fused quantization kernels that quantize both the original and transposed tensors
needed for the backward pass while applying scale-factor swizzling for memory efficiency, with casts adjacent to RMSNorm layers fused into the normalization kernels where possible to reduce overhead. In addition, the non-grouped quantization kernels support Cluster Launch Control (CLC), a Blackwell-specific
feature for dynamic kernel load balancing.
Tensor sharding. YOLO uses combinations of different forms of parallelism, depending on the model
size and cluster infrastructure for individual training runs. To enable fine-grained control over how individual tensors in the model are sharded, YOLO implements a set of custom sharding annotations, similar to
JAX (Bradbury et al., 2018) or PyTorch’s DTensor (Paszke et al., 2019). Sharding annotations describe how
tensors are partitioned or replicated across n-dimensional cartesian meshes and can be used to group tensors
by their sharding type. The underlying mesh onto which each tensor is partitioned sits on top of a PyTorch
communicator that exposes the collective- and point-to-point communication primitives for that tensor. We
deliberately keep annotations purely descriptive, meaning they do not automatically insert communication
primitives into the computational graph to avoid creating accidental synchronization points.
YOLO’s distributed tensors give us the flexibility to define the sharding for each parameter in the model
independently. This allows flexible tensor-parallelisms within our model. For example, we use tensorparallelism for embedding, loss, and attention weights, but not for MLP and MoE weights. Another example
is that we can use varying degrees of data parallelism between tensors that belong to an MoE or non-MoE
layer (referred to as parallel folding (Yan et al., 2026)).
Parallelism. Based on the distributed tensor, YOLO implements all commonly used forms of parallelism: data parallelism, tensor and context/sequence parallelism, expert parallelism, and pipeline parallelism (Huang et al., 2019; Qi et al., 2023).
• Data parallelism. YOLO uses custom versions of ZeRO stages 1-3 (Rajbhandari et al., 2020) built from
scratch to work with our optimizer and performance optimizations. The implementation groups parameters by their unique shardings, data types, and configurable ZeRO-units, and combines all parameters
and gradients into contiguous buffers. This minimizes the total number of collectives required for gradient reduction and ZeRO 1-3. Furthermore, our ZeRO implementation breaks parameters into multidimensional chunks so that they remain compatible with slicing for distributed checkpointing and to avoid
reordering before and after executing collectives. YOLO’s ZeRO implementation always stores parameters
in sharded form, regardless of the ZeRO stage. This simplifies the implementation of distributed AdamW,
as the optimizer state is always automatically sharded as well. The main difference between the ZeRO
stages is when and how often the buffers for gathered parameters or gradients are cleared. E.g., for ZeRO1, parameters are all-gathered during the first forward pass and only cleared after the final micro-batch,
whereas for ZeRO-3 (FSDP), parameters are cleared right after their usage.

25

• Tensor parallelism in YOLO is implemented via column-parallel and row-parallel GEMMs, in which both
activations and weight tensors are sharded across the same number of ranks (commonly referred to as
sequence parallelism) (Shoeybi et al., 2019; Korthikanti et al., 2023). Any additional sharding of activations
tensors beyond the degree of the weight sharding is treated as context parallelism in the attention layer and
as data-parallelism otherwise.
• Context parallelism. YOLO uses Ulysses-style context parallelism (Jacobs et al., 2023), in which activation
tensors are re-partitioned via a parallel matrix-transpose (all-to-all) to move the sharding of the sequence
dimension to the attention-head (hidden) dimension. For MAI-Base-1, context parallelism was only used
for long-context mid-training, whereas tensor/sequence parallelism was used for all training stages.
• Expert parallelism. Initially, YOLO’s implementation of expert parallelism was similar to GShard (Lepikhin et al., 2020) which uses all-to-all communication with static tensor shapes and a pre-defined capacity
factor. In later runs, we switched to a dropless MoE implementation that routes every token to its selected
experts using variable-size all-to-all communication. All pre-training runs use expert-parallelism within
the NVLink domain (with tensor-parallelism of size one) and data-parallelism across racks.
Activation checkpointing and offloading. When training MAI-Base-1 with ZeRO data parallelism, activations consumed the majority of the available high-bandwidth device memory (HBM). To reduce the memory footprint and enable expert parallelism within a single NVLink domain, YOLO supports both activation
checkpointing and offloading activations to host memory. Similar to frameworks such as Megatron-Core, activation checkpointing can be configured at different granularities, ranging from recomputing one or more
full transformer layers to fine-grained recomputation of intermediate activations within a layer (e.g., recomputing the output of the activation function). Across all training phases of MAI-Base-1, we use a combination of transformer-layer checkpointing and fine-grained recomputation. Since the memory required to
store activations for checkpointing scales linearly with the number of transformer layers, YOLO also implements activation offloading. Activation offloading complements checkpointing and introduces minimal
overhead as device-to-host transfers are executed asynchronously on dedicated CUDA streams using pinned
host memory.
Mixture of experts. Our MoE layer balances research flexibility with training efficiency. It supports
both dropless and capacity-capped modes, multiple load-balancing strategies (including global-batch load
balancing loss (Qiu et al., 2025; Yang et al., 2025) and loss-free (Wang et al., 2024a)), configurable top-k
scoring, fine-grained telemetry, and router replay for RL rollouts. For expert parallelism, we partition local
experts into groups of configurable size and pipeline the dispatch → compute → collect phases across
groups, so that all but the first dispatch and last collect overlap with expert computation; the remaining exposed communication is overlapped with global load-balance computation and, optionally, shared experts.
To prevent imbalance-induced memory swings, fragmentation, and OOMs in dropless mode, we support
a static-memory dropless mode that runs multiple capped dispatch → compute → collect rounds per
group, each processing up to a fixed capacity of tokens. In the backward pass, we then perform per-expertper-round fine-grained recompute in order to avoid storing imbalanced activations. For performance, we
use custom Grouped GEMM and quantization kernels supporting all numerics recipes with low overhead,
and custom CuTe DSL symmetric-memory kernels for device-initiated, variably-sized, high-throughput allto-all communication over NVLink.
2.8.2 Determinism and Correctness
We enforce determinism in training for reasons including scientific reproducibility, developer agility, and
debugging system health, even at the cost of reduced training efficiency (e.g., MFU). For a fixed hardware
topology, model configuration, and software version, we ensure bitwise reproducibility in the pre-training
26

process. In short, two training runs with the same hardware resources and configurations will produce
bitwise identical models. Determinism requires careful attention at several levels of the training stack:
• Data pipelines. The ordering of training micro-batches is fixed for a given configuration of data-parallel
workers. While these workers asynchronously prefetch batches to hide I/O latencies, we ensure that the
queue of pending batches is consistent across runs and restarts.
• Training checkpoints. We store all stateful data including model weights, optimizer state, FP8 scaling
history, dataloader progress, and random-number generators.
• GPU kernels. Floating-point accumulation is non-associative, so reproducible reductions require control
over the order in which values are combined. Our training stack performs deterministic accumulations in
prescribed orders, rather than relying on unordered GPU atomics whose accumulation order is schedulerdependent. For example, RMSNorm backpropagation accumulates gradients using a two-stage tiled reduction: the first kernel materializes per-tile partial sums, and a finalization kernel reduces those partials
in a fixed order. Another example is the top-k selection for MoE routing: our kernel uses a stable sort to
avoid non-deterministic tie-breaking.
• Network collective communications. Similar to floating-point reductions within GPU kernels, collectives
such as all-reduce and reduce-scatter must be deterministic. We disable NVLink SHARP (Graham et al.,
2020) to ensure that the collective operations are deterministic at the cost of reduced performance. We
also enforce consistent NCCL topologies run-to-run so that intra-rack reductions always use the same accumulation order.
We also leverage determinism to build confidence in our numerical correctness as YOLO evolves. Our
tests track “golden” model configurations and compare for exactness against all training metrics (e.g., loss,
gradient norms, and weight tensor checksums). This does not mean that we disallow any changes to numerics
that result in a different training result; changes are expected when we make changes that affect floatingpoint behavior (e.g., upgrade system software or GPU kernels). This gives us an explicit history of expected
numerical changes in our software history.
2.8.3 Fault Tolerance
Large-scale training must tolerate frequent hardware failures with minimal effect on training efficiency.
YOLO’s fault-tolerance approach combines distributed checkpointing and fast-failover to hot standbys to
minimize lost training progress and downtime during failures.
Distributed checkpoint format. We build on PyTorch’s distributed checkpointing library (DCP), which
deduplicates replicated state across ranks and supports tensor resharding at load time. We rewrote DCP’s
metadata creation and serialization paths to lower CPU memory overhead, reduce Python garbage collection
pressure, and accelerate serialization/deserialization. Collectively, these optimizations reduced both CPU
memory overhead and checkpoint save time by more than 10×. In our implementation, only the public
APIs and the core logic for mapping tensor shards to storage – the save plan – remain from the original
library. We also pre-compute DCP save plans and cache them in persistent storage, removing this expensive
computation from the critical path.
Asynchronous checkpointing. To minimize training downtime when saving checkpoints, we first copy
checkpoint tensors from device to host directly in the training processes, then offload the remaining work to a
separate checkpointing process while training proceeds. The checkpointing process writes data to persistent
storage via the frontend network and handles cross-rank coordination to atomically commit the checkpoint.
To support our scale, we replaced the standard CPU collective backend with a custom coordination layer
built on a shared key-value store. We further employ an opportunistic admission-control mechanism that
polls for completion of in-flight checkpoints and initiates the next one as soon as possible, while ensuring at

27

most one checkpoint is in flight at a time. This approach, combined with careful host memory management,
allows us to checkpoint frequently while minimizing impact on training MFU.
Storage infrastructure. Our training data center has local Azure Blob Storage (Calder et al., 2011) that
provides low-latency, high-bandwidth access. This enables us to rely directly on checkpointing for fault tolerance without the need for intermediate node-local caches or cross-rank state replication. To avoid storage
hotspots at scale during checkpoint load when many ranks require the same replicated state, we load replicated state once from storage and broadcast it via NCCL, eliminating single-blob fan-in hotspots that can
overload a single storage server.
Rapid job recovery. We achieve fast recovery through in-job restarts using Ray (Moritz et al., 2018)
actors with hot standbys, eliminating the overhead of pod recreation. On GB200 systems, we explicitly clear
OS caches during actor restarts to prevent crash loops caused by out-of-memory errors when GPUs hold on
to residual memory from previous runs. Finally, we validate determinism after restarts by comparing to
historical loss metrics for recomputed steps.
2.8.4 Co‐optimizing Performance with Model Architecture
The final architecture of MAI-Base-1 was the result of a continuous co-design process spanning five major
generations of the model (v1–v5). Each generation pursued two complementary objectives. First, we sought
to improve the efficiency gain and modeling capability of the architecture through changes to the model design, routing strategy, and training recipe. Second, we continuously improved training efficiency by identifying performance bottlenecks and incorporating new infrastructure, kernel, communication, and memorymanagement optimizations. As architectural changes altered the computational characteristics of the model,
they frequently introduced new system bottlenecks, requiring corresponding improvements throughout the
training stack.
We describe the architecture and infrastructure evolution of our models to highlight our approach towards building large scale models. The two metrics that were tracked across each evolution are:
• Model FLOP Utilization (MFU) (Chowdhery et al., 2023), defined as FLOP/(tstep ·FLOPspec ) which quantifies training efficiency in practice. Here FLOP denotes the total number of floating point operations from
all leading-order compute kernels, including GEMMs and attention, but excluding memory-bound operations such as RMSNorm and activation functions. tstep is the end-to-end training step time, including
data loading, forward and backward passes, communication, and optimizer updates. Although training
uses a mixture of FP8, BF16, and FP32 operations, we normalize MFU using the FP16/BF16 tensor core
throughput reported by NVIDIA (FLOPsspec = 2.5 × 1015 FLOPS per GB200 GPU for dense operations).
Operations introduced by activation checkpointing are not included in the FLOP count.
• Efficiency Gain: Defined in Sec. 2.2.2, which captures the theoretical improvement in model efficiency
for achieving a given quality.
Tab. 7 summarizes the key architectural changes across model generations. Fig. 11 reports both the initial
MFU obtained when running the new architecture with the optimization stack from the previous generation
and the final MFU achieved after applying version-specific performance improvements. Across the development of MAI-Base-1, more than twenty infrastructure and kernel optimizations were introduced, enabling
each generation to sustain an MFU above 20% despite substantial increases in model scale and architectural
complexity. Generations v0 and v1 were early prototypes trained on H100 systems and are therefore excluded from Fig. 11.
Beginning with Version 2, all major training runs were conducted on GB200 NVL72 clusters. Version 2
of MAI-Base-1 (23B active parameters) was the first model version trained on a GB200 NVL72 cluster, using
4,096 GPUs in total. To improve system robustness, we used 64 GPUs per rack (NVL64), reserving spare
capacity to tolerate node failures and unhealthy devices. Version 2 adopts a deeper and narrower design
than earlier versions while maintaining a 23B active parameter budget, leading to relatively smaller hidden
28

Model version

v2

v3

v4

v5 (MAI-Base-1)

Active/Total params
Layers
Hidden
FFN
Down-proj Dim
Expert FFN
Expert capacity factor
Top-k/Experts

23B/600B
54
4352
34816
–
17408
2
4/192

23B/600B
54
4352
34816
–
17408
∞
4/192

23B/611B
66
5632
11264
2560
9216
∞
8/512

35B/1T
78
6656
13312
3072
10240
∞
8/512

Table 7. Architecture evolution during the development of MAI-Base-1. Here we report the target architectures
for large-scale infrastructure testing instead of the ladder models.

dimension. To maximize GEMM efficiency we selected an expert parallelism (EP) degree of 64 and tensor
parallelism (TP) degree of 1, ensuring that all expert all-to-all (A2A) communication remained within the
NVL64 domain. This configuration achieved an initial MFU of 18%. We used cross-rack InfiniBand (IB)
for data parallel (DP) communications (e.g., all-gather of parameters and reduce-scatter of gradients). We
maintained the same setup across subsequent versions.
Profiling revealed three primary bottlenecks: DP communication, deterministic attention kernels, and
expert routing overhead. Enabling GPU Direct RDMA support improved overlap between communication and compute and reduced end-to-end training time by approximately 1.1×. Due to the inefficiency
of FlashAttention-2’s (FA2) deterministic mode on GB200 and lack of availability of FA4, we developed a
custom block-sparse attention backend that improved step time by an additional 1.06×. Given the singlemicro-batch training configuration, we adopted ZeRO-2 optimizer sharding, which reduced gradient memory consumption without introducing additional communication relative to ZeRO-1. This allowed us to disable additional activation recomputation and further improve performance by 1.03×. Finally, we replaced a
memory-bound PyTorch expert encode kernel, which utilized only 10% of available HBM bandwidth, with a
custom Triton implementation that achieved approximately 80% HBM utilization and improved end-to-end
performance by an additional 1.03×. Collectively, these optimizations increased MFU from 18% to 22%.
Version 3 retained the same overall model architecture but switched from capacity-constrained routing
to dropless MoE routing. From the efficiency gain point of view, this allowed us to use a better MoE load balancing policy. This also had a positive impact on MFU by eliminating expert-capacity padding, thus reducing both communication volume and expert GEMM computation. However, dropless routing introduced
new synchronization overheads because expert token counts and tensor shapes must be communicated dynamically during execution. To mitigate these costs, we overlapped token-count communication with other
runtime operations and moved synchronization points to dedicated streams. These changes allowed us to
realize the efficiency benefits of dropless routing while maintaining an MFU comparable to Version 2.
Version 4 introduced three significant architectural changes: the number of experts increased from 192 to
512, routing expanded from top-4 to top-8 expert selection and use of LatentMoEs. Increasing the number
of experts helped increase the learning capacity of the model, while latentMoE helped manage the A2A
communication cost with the increased number of experts. At the same time, the training job was scaled from
4,096 to 8,192 GPUs. LatentMoEs reduced expert GEMM sizes, making CPU launch overhead and kernel
efficiency substantially more important. As a result, the initial MFU dropped from 22% to approximately
16%. Use of FA4 deterministic kernels, (1.14× over block-sparse attention backend) combined with several
improvements aimed at reducing CPU overhead and increasing runtime batching efficiency, boosted the
MFU from 16% to 20%.
Version 5 increased the active parameter count from 23B to 35B and total parameters from 600B to
1T. The larger model significantly increased both parameter and activation memory requirements. Initial

29

Before MFU optimization
28
26

4K GB200s
22%

MFU (%)

24

After MFU optimization
8K GB200s

22%

22%
20%

22
20

18%

20%
18%

16%

18
16
14
12

EG over v2

10
1.75
1.5
1.25
1

1.69×

1.69×

v4
Chips, sparsity, granularity ↑

v5
Model size ↑

1.40×
1.00×

v2
First GB200 baseline

v3
Dropless MoE

Figure 11. Evolution of MFU and EG across pre-training configurations trained on GB200s. From v2 onward,
each model change improves EG but initially degrades MFU when running with the previous configuration before deploying optimizations. In total, we added 20+ optimizations to surpass an MFU of 20% for each pretraining run. Note here we only list model changes with notable infrastructure implications—they are not the
only changes between the model versions that have contributed to the improved EG.

deployments therefore relied on ZeRO-3 optimizer sharding, but profiling showed that the additional parameter all-gather operations caused the backward pass to become communication bound. To address this
issue, we reduced GPU memory pressure through activation offloading, allowing the training system to revert to ZeRO-2 sharding. Eliminating the ZeRO-3 parameter all-gather operations restored overlap between
communication and computation and improved overall training efficiency, enabling the final Version 5 configuration to sustain an MFU of approximately 20%.

