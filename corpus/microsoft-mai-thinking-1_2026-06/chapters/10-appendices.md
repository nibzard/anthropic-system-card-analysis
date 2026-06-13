# Appendices A-L (pp. 82-110)

B Pre‐training Data Pipeline Details
This appendix provides further details for the processing of our major pre-training data sources described
in Sec. 2.4.

B.1 Web HTML
The majority of our web HTML corpus comes from a proprietary crawl. After initial page discovery and
selection, approximately 1.2 trillion pages are crawled and parsed. HTML is converted to text using Trafilatura (Barbaresi, 2021), producing extracted text together with language ID and a corresponding confidence
score. During extraction, we infer document encodings rather than assuming UTF-8 prior to processing.
This approach improves robustness when handling multilingual web data with legacy, missing, or incorrectly declared encodings.
After parsing, all pages go through filters for policy compliance, adult content, overlap with the web
PDF corpus, and blocklisted domains. In addition to Microsoft standard policy Sec. 2.4, we apply UT1
block list (Prigent, 2026) to remove adult content and piracy-related domains. In all, this filtering reduces
the corpus from 1.2 trillion pages to 794 billion pages. Given the prevalence of AI-generated content on
the web, we also score pages with a proprietary AI-content detection model and use manual inspection to
identify domains with extensive AI-generated content; those domains are filtered out of the training corpus.
The filtered web corpus then undergoes exact and fuzzy deduplication. We normalize documents by
lowercasing and trimming whitespace, then remove exact duplicates using MD5 hashes. This reduces the
corpus from 794 billion to 423 billion documents. Our fuzzy duplication follows the LSH method and
parameters described in Sec. 2.4.3. After fuzzy deduplication, the proprietary crawl contains 73.4 billion
English documents and 116.5 billion non-English documents.
We process Common Crawl with the same pipeline. Starting from roughly 300 billion pages, we keep
the latest retrieved content for each URL, reducing the corpus to about 100 billion pages. After filtering,
deduplication, merging with the proprietary web corpus, and a final round of exact-URL and content-level
fuzzy deduplication, the Common Crawl portion contains 24.2 billion pages.
For downstream processing, we compute text embeddings for all web pages using Qwen3-Embedding0.6B (Yang et al., 2025). The resulting corpus is then processed through pipelines tailored to general web
pages, STEM pages, code pages, and key domains.
General web pages. For general web pages, we use a combination of filtering and quality binning to enable finer-grained data mixing of this large corpus. First, we apply attribute models to the text embedding of
each document. These attribute models score pre-training-relevant properties such as educational value, factual accuracy and reliability, writing quality, information density, reasoning content, and general-knowledge
82

value. On top of these attributes, we train a quality model and filter out the bottom 70% of English documents. We then apply Gopher-style (Rae et al., 2022) heuristic filters based on word statistics, punctuation
patterns, common n-grams, and related document-quality features. This retains roughly 4.6 billion English
documents from our proprietary crawl and 2.8 billion English Common Crawl documents. For the purpose
of data mixing, these documents are binned using a combination of metadata and embedding-based quality
scoring. Multilingual web data is prepared similarly to English general web data, but with language-aware
filtering and quality scoring.
In addition to the broad general-web pipeline, we construct a high-quality subset of human-curated
web content to better capture engaging, well-written long-form prose. We source candidate domains from
human-curated surfaces, such as magazine and long-form reading aggregators, as well as external reference
links from social platforms, and retrieve the corresponding pages from our web corpus.
STEM pages. Broad coverage of high-quality STEM content during pre-training is important for downstream mathematical and scientific reasoning capabilities. However, such content is relatively sparse on the
web and often contains structured elements such as equations, code snippets, and technical markup that
are not well handled by generic web processing pipelines. We therefore construct a dedicated pipeline to
identify and extract STEM content from the web.
We identify candidate STEM pages using embedding-based classifiers along three dimensions: topic, educational value, and educational level. Topic is modeled using seven binary classifiers corresponding to Mathematics, Physics, Statistics, Chemistry, Biology, Engineering, and Computer Science. A shared educationalvalue classifier is used to separate educational content, such as research papers, Q&A forums, tutorials, lecture notes, and blogs, from low-value pages such as product listings, citation indices, commercial content,
and boilerplate. Finally, an educational-level classifier assigns each document to high school, undergraduate, or graduate level for data mixing. To improve corpus quality, we additionally apply a set of heuristics
tailored for STEM content, as generic web filters often over-penalize documents containing equations and
numerical expressions. These heuristics remove PDF URLs, calculator domains, patent domains, known
AI-generated-content domains, and domains identified as low quality, and filter documents based on word
count, digit ratio, alphabetic character ratio, duplicate-line fraction, stop-word density, and the fraction of
lines ending with ellipses.
Because Trafilatura does not always preserve mathematical equations and code well, we build a custom extraction pipeline for STEM documents. Starting from the raw HTML, we normalize MathML and
LATEX content and convert the document to Markdown. We then split the document into sections, preserving each math and code block as separate units, and use a language model to classify each section as keep
or remove. The model is restricted to binary inclusion decisions and cannot generate synthetic content. Finally, we clean and normalize the extracted content using OpenWebMath-style post-processing (Gokaslan
and Cohen, 2019), so that equations are consistently delimited.
This pipeline yields an English STEM corpus of 680B tokens, of which 76B are mathematics-related.
For multilingual data, we obtain an additional 760B STEM tokens, including 58B high-quality mathematicsrelated tokens.
Code pages. For code-specific web pages, we reuse the STEM pages pipeline, including topic classification, educational-value classification, and LLM-based extraction, filtering on the Computer Science topic.
To further improve quality, we score each candidate document using Qwen3-30B (Yang et al., 2025). The
judge prompt is optimized with GEPA / DSPy (Agrawal et al., 2026) with approximately 2,000 human labels.
After filtering out low-quality documents with additional heuristics, we obtain a dataset of approximately
233B tokens.

83

Key domains. For selected high-value domains, we use modified extraction pipelines to better preserve
domain-specific structure and content. For example, for Wikipedia, we err on the side of inclusion to avoid
dropping useful information when standard extraction would otherwise discard important page elements.

B.2 Web PDFs
We collect a web-crawled PDF corpus of approximately 10B documents spanning educational, lifestyle, technical, and professional documents. Using heuristics and classifiers on text extracted from PDF bytes, we filter
this down to 620M documents for further processing. To convert the documents into trainable text, we use
Azure Document Intelligence (Azure DI).
We apply several post-processing steps to the OCR outputs:
• equation and table normalization
• removal of boilerplate such as headers, footers, and text detected in figures
• removal of OCR artifacts such as glyph errors
• line unwrapping by removing line breaks and hyphenation
• removal of reference sections from academic documents
We remove SEO and spam content using text-level classifiers and PDF metadata heuristics. In particular,
the PDF metadata fields “creator” and “producer” are useful high-precision signals for filtering. We further
filter documents using heuristics such as text length, gzip compressibility, alphanumeric ratio, and table ratio,
as well as quality classifiers.
After fuzzy deduplication, the PDF dataset consists of 1.8T English tokens and 1.85T multilingual tokens.
To support data mixing, we classify documents as educational or non-educational. Educational documents
are further categorized into mathematics, computer science, STEM, and non-STEM, and assigned an educational level among high school, undergraduate, and graduate.

B.3 Books and Journals
We acquire books and journals from various providers, including through direct agreements with publishers.
For each provider, we build a dedicated ingestion pipeline suited to the underlying data format and consistent with the usage limitations attached to the content. Each pipeline transforms the raw content into
a canonical text format. The standardized text is then processed through OCR artifact cleaning, heuristic
filtering, and content selection. The cleaned text goes through exact deduplication, title deduplication, and
fuzzy deduplication to reduce unwanted repetition. Finally, using an LLM for annotation, each document in
the corpus is given topic and quality labels to assess each work’s usefulness for LLM pre-training and enable
better control over data mixing.

B.4 Public GitHub
We source most of our 7.4T-token code pre-training corpus from public GitHub repositories and organize
it into three datasets: files, commits, and pull requests (PRs). All three datasets undergo shared filtering,
deduplication, decontamination, and quality scoring pipelines.
Shared processing. We first apply heuristic file-level filters to remove non-code and low-quality data.
These filters include:
• Removal of files in junk folders such as node_modules, build, __pycache__, and .vscode.
84

• Detection of generated code via path patterns such as protobuf outputs like _pb2.py and TypeScript
declaration files such as .d.ts.
• Exclusion of non-code file types such as binaries, images, archives, documents, and fonts.
• Rejection of files exceeding 30K characters or containing excessively long lines.
• Character-composition checks to filter out data dumps.
We then perform exact deduplication via SHA-512 hashing, followed by MinHashLSH-based fuzzy
deduplication and semantic deduplication using cosine similarity over 1024-dimensional embeddings from
Qwen3-Embedding-0.6B (Yang et al., 2025). We also decontaminate against coding problems used in reasoning training and evaluations. Finally, each example is assigned a quality score and placed into discrete
quality bins for quality-aware sampling.
After dataset-specific processing, examples in each dataset are greedily packed into fixed-length sequences, yielding approximately 1.26T, 4.5T, and 1.19T tokens for files, commits, and PRs, respectively.
Files. The raw files dataset consists of the latest version of each file across all repositories. We apply additional heuristic filtering using filters similar to those described in StarCoder2 (Lozhkov et al., 2024), and
specifically discard non-programming files from repositories with large token counts. Files are grouped by
repository, sorted in depth-first traversal order of the repository structure, and concatenated into repositorylevel sequences.
Commits. The raw commits dataset consists of the most recent 10K commits extracted from each repository. Each row contains the pre-commit state of all modified files together with the patch applied by the
commit. Commits that appear as constituents of a PR are removed to avoid redundancy across datasets. The
pre-commit state of modified files serves as a loss-masked prefix, while the trainable text consists solely of
the commit patches, rendered in either git-diff or search-and-replace format.
Pull requests. The raw PR dataset is constructed by extracting all constituent commits from cloned repositories and joining relevant metadata to each PR. Each row contains the PR title, body, linked issues, issue
comments, reviews, threads, review comments, pre-commit file states, and the ordered list of constituent
commits. The PR dataset is additionally decontaminated against SWE-bench Verified by removing all PRs
used in the benchmark. The pre-commit state of modified files serve as a loss-masked prefix; the trainable
text comprises the remaining fields, including the PR title, body, linked issues, reviews, comments, and the
patches from the constituent commits. When metadata can be mapped to a specific commit (e.g., review
comments and threads), it is placed immediately after the corresponding commit patch rather than at the
PR level. We also apply prefix compression for excessively long prefixes by stochastically selecting lines surrounding each git patch location to fit within a fixed token budget. Sequences that still exceed 256K tokens
after compression are discarded.

C Long Context Extension
Our pre-training target is a 256K token context window. Rather than training at the full 256K context length
throughout pre-training or mid-training—which would be impractical due to the low MFU at long sequence
lengths—we adopt a staged approach: the model is pre-trained at 16K, mid-trained at 64K (Stage 1), and then
extended to 256K in a short dedicated phase (Stage 2). This section presents the ablations and evaluations
that informed this recipe. Unless otherwise mentioned, all ablations are done on small scale models

85

C.1 Data
We experimented with a number of data mixture variants for the context extension phase, including upweighting long-context documents and adjusting mixture ratios across domains. Ultimately, none of these
modifications yielded meaningful improvements. The simplest approach—using the same data mixture as
the preceding mid-training stage, re-packed at the target 256K sequence length—works well and is what we
adopt for the final model.

C.2 Evaluation Setup
We evaluate long-context quality on a variety of evaluation benchmarks, some of which we document below.
Code NLL. We serialize an internal code repository into a linear token stream and extract 256K-token
chunks. For each chunk, the final 16K tokens serve as the suffix on which we compute NLL, and we progressively increase the prefix from the immediately preceding tokens such that the total context (prefix + suffix)
is 16K, 32K, 64K, 128K, or 256K. An ideal long-context model should leverage the additional prefix—which
contains related code from the same repository—to further reduce the suffix loss. As shown in Fig. 22(b),
the context-extended checkpoint exhibits exactly this behavior: its NLL decreases monotonically from 16K
to 256K, demonstrating effective use of the full context window. In contrast, models mid-trained at shorter
context lengths without extension see their NLL increase once the contexts reach > 2x of the training distribution.
Retrieval NLL. To test whether the model can retrieve and utilize relevant information regardless of where
in the context it is located, we design a controlled experiment: we select a 32K-token document (daily
standup notes from post-training) and split it into two 16K-token blocks, A (suffix) and B (prefix), where
the prefix B provides useful context for predicting the suffix A (i.e., NLL(A | B) ≪ NLL(A)). We then progressively insert irrelevant chunks (pre-training related design documents) between A and B, increasing the
total context length up to 256K tokens. Without dedicated long-context training, the model’s NLL on the suffix degrades substantially as the related prefix moves further away indicating that the model is increasingly
distracted by the intervening irrelevant content (22(a)). In contrast, the long-context checkpoint maintains
a nearly flat NLL regardless of the distance between the related blocks, demonstrating robust information
retrieval across the full 256K context window.
Generative QA. We construct a simple question-answering benchmark over internal repository documents, placing questions at varying positions within the context and measuring answer accuracy as a function of total context length and evidence position. On this benchmark, the model exhibits up to 4× length
extrapolation capability: a model trained at 32K context can answer questions correctly in contexts up to
128K tokens (Fig. 22(d)). We observe that as the total context length increases beyond the training distribution, the model has disproportionate difficulty retrieving information from recent (end-of-context) positions
rather than distant ones (Fig. 22(e)). This could be explained by the distributional shift—when evaluating a
model trained at 32K on a 64K input, the first 32K tokens fall within the training distribution, while the final
tokens occupy positions the model has not been trained on. Long-context training resolves this asymmetry.

C.3 Progressive Context Length Scaling
A natural question is how much quality we sacrifice by not mid-training at our maximum desired context
length. Fig. 22(b) addresses this by comparing five configurations on code NLL : four mid-training runs of
1T tokens at context lengths 16K, 32K, 64K, and 128K (all following 16K pre-training), and a progressive

86

approach that mid-trains at 32K for 1T tokens then extends to 256K with approximately 100B additional
tokens.
At 128K context, the progressive checkpoint matches the NLL of the full 1T-token 128K mid-training
run, despite using far fewer tokens at long context lengths. Furthermore, all five configurations converge
to roughly the same NLL at short context lengths (16K and 32K), confirming that training at longer context
lengths during mid-training does not meaningfully impact short-context quality. This means there is no
reason to pay for expensive long-context mid-training if a short extension phase at the end can achieve the
same result. The figure supports a general recipe: mid-train at a short, MFU-friendly context length and
extend at the end.

C.4 Speed of Adaptation
Fig. 22(c) shows the 256K code NLL trajectory during the context extension phase of an ablation. The adaptation is remarkably fast: the vast majority of the NLL improvement occurs within the first 1–10% of training iterations, after which the curve plateaus. This rapid convergence suggests the model is not acquiring
fundamentally new capabilities during context extension, but rather calibrating its positional and attention
mechanisms for sequence lengths not seen during earlier training. The representations needed to leverage
long context are already present from pre-training and mid-training; the extension phase simply adjusts
them for out-of-distribution positions.

C.5 Final Recipe
For the final model, we opted for 64K mid-training followed by 140B tokens of 256K extension. While the
ablation analysis (conducted primarily on NLL metrics) suggested that shorter mid-training context lengths
and shorter token horizon for length extension would suffice, the interaction between context length and
post-training was less well characterized, and we chose the more conservative option. The overall context
extension phase remains fast and cheap relative to the rest of training. Looking ahead, the same staged
approach naturally extends to even longer context windows—the short final extension phase could target
1M tokens or beyond in place of 256K, at modest compute cost.

87

(a)

(b)
Code NLL vs Context Length

Can the model use related context at a distance?
midtrain w/o long context
context_extension@256K

3.10

0.85
0.80

3.05
3.00

related 16K context moves further away

2.95

0.75
0.70
0.65
0.60

2.90
2.85

midtrain@16K
midtrain@32K
midtrain@64K
midtrain@128K
lctx on midtrain@32K

0.90

NLL

LM Loss (NLL) on 16K suffix

3.15

0.55

16K 32K

64K

96K

128K

160K

192K

Total Context Length (K tokens)

224K

256K

16K

(c)
Code NLL@256K During Context Extension

128K

256K

100
80

Accuracy (%)

0.53

Code NLL

64K

Context length

(d)
Answer Accuracy vs Context Length

context_extension@256K
midtrain (before extension)

0.54

32K

0.52
0.51

60
40
20

0.50
0

200

400

600

800

LC Extension Training Steps

0 16K

1000

pretrain@16K
midtrain@32K
context_extension@256K

32K

64K

128K

Context Length (K tokens)

256K

(e)
Accuracy by Evidence Position (averaged across context lengths)
100

Accuracy (%)

80
60
40
20
0 front

pretrain@16K
midtrain@32K
context_extension@256K

early_middle

middle

Evidence Position

late_middle

end

Figure 22. Long-context extension evaluation. (a) Retrieval NLL: suffix NLL as related 16K prefix is pushed
further away by irrelevant context. The long-context checkpoint maintains flat NLL regardless of distance; without long-context training, NLL degrades substantially. (b) Code NLL vs. context length for five configurations:
mid-training at 16K, 32K, 64K, and 128K (1T tokens each), plus a progressive approach (32K mid-training +
short 256K extension). The progressive checkpoint matches or exceeds mid-training at 128K. (c) 256K code
NLL during the context extension phase. Most of the improvement occurs within the first 1–10% of training
iterations. (d) Answer accuracy vs. context length on the generative QA benchmark. The pre-trained base and
mid-trained (32K) models degrade sharply beyond their training context lengths, while the long-context checkpoint maintains near-perfect accuracy up to 256K. (e) Answer accuracy by evidence position (averaged across
context lengths). Without long-context training, accuracy drops as evidence moves toward the end of context—
the out-of-distribution region. Long-context training resolves this asymmetry.
88

D Evolution of Reasoning Traces
Our models climb from scratch, without distilling on any third-party chain-of-thoughts (CoTs). This gives
us a clean vantage point for studying how CoTs evolve as the model strengthens. In this section, we study
some of the behaviors that emerge in our model’s CoTs during RL training. We analyze both our STEM climb
Sec. 3.2 and our agentic climb Sec. 3.3’s rollouts for change of behavior archetypes, refleced in CoTs. (Guan
et al., 2025; Baker et al., 2025)

D.1 STEM CoTs
Weak models guess, strong models work hard.
(answer: 240).

Consider the following problem from AIME 2024

There are exactly three positive real numbers $k$ such that the function $f(x)=\frac{(x-18)(x
-72)(x-98)(x-k)}{x}$, defined over the positive real numbers, achieves its minimum value at
exactly two positive real numbers $x$. Find the sum of these three values of $k$.

The key distinction is not in the initial algebraic setup, but in the final verification step. The strong
model derives the four algebraic candidates k ∈ {8, 32, 200, 512} and filters them by the domain condition
x > 0, excluding 512. The weak model instead guesses candidate minimizers from the visible roots 18, 72, 98,
producing spurious values such as 40 and 152.
Weak model excerpt: guesses the minimizers, fabricating roots
Or maybe the other two k's are when x1, x2 are related to 18, 72, 98 in another way, maybe when
k is such that x1 = 18, x2 = 72, or similar. If x1, x2 are 18, 72, then from (1) x1+x2 =
90 = 94 + k/2 -> k/2 = 90 - 94 = -4 -> k = -8, which is not positive. So not. Or if x1, x2
are 18, 98: 116 = 94 + k/2 -> k/2 = 20 -> k = 40. Or if x1, x2 are 72, 98: 170 = 94 + k/2
-> k/2 = 76 -> k = 152. So possible k's are 40, 152, 512. Let's verify k = 40: if k = 40,
then x1+x2 = 94 + 40/2 = 114. x1x2 = sqrt(18*72*98*40).
[...] Are 18, 98, 72, 40 related? [...] Not sure, but maybe this is possible. So these may be
the three k's. So the three k's are 40, 152, 512. Then the sum is 40 + 152 + 549 = 704?
Wait, 40 + 152 = 192, 192 + 512 = 704.
So the sum is 704.

Strong model excerpt: derives each candidate and checks the domain
[...] Now check each:
$k=8$: quadratic $x^2 - 98 x + 1008$ has roots $x1\approx11.68>0, x2\approx86.33>0$. Yes.
Therefore, for $k=8$, $f(x;8)= m + \frac{(x-x1)^2 (x-x2)^2}{x}$ with $m= -10368$, and the
global minimum over $x>0$ is $m$ attained exactly at $x1,x2$. Yes, matches (these are in
the two negative intervals $(8,18)$ and $(72,98)$).
$k=32$: quadratic $x^2 - 110 x + 2016$ has roots $x1\approx23.24>0, x2\approx86.76>0$. Yes.
Global minimum $m= -7200$ attained exactly at these two points (intervals $(18,32)$ and $
(72,98)$).
$k=200$: quadratic $x^2 - 194 x + 5040$ has roots $x1\approx30.90>0, x2\approx163.10>0$. Yes.
Global minimum $m= -194688$ attained exactly at these two points (intervals $(18,72)$ and $

89

(98,200)$).
$k=512$: quadratic $x^2 - 350 x - 8064$ has roots $x1\approx371.70>0, x2\approx -21.70 < 0$.
Therefore, for $k=512$, $f(x;512)= m + \frac{(x-x1)^2 (x-x2)^2}{x}$ with $x2<0 =>$ $f(x)>=
m$ for all $x>0$ but equality only at $x1>0$. So global minimum attained at exactly one
positive real number $x$ (and not two). Also we saw there is another local minimum but its
value is higher than $m$.
Thus $k=512$ is excluded.
Now we have three values: $k=8, 32, 200$.
Also ’lets quickly ensure that for these $k$ there are no other points where $f(x)=m$ (the
problem states “achieves its minimum value at exactly two positive real numbers ”$x$).
Since $f(x)-m = \frac{(x-x1)^2 (x-x2)^2}{x}$ and $x1!=x2$, equality only when $x=x1$ or $x=
x2$. Yes, and both > 0.
Also check the domain is $x>0$.
Now we have three values: $k=8, 32, 200$, so the sum is 240. [...]

Weak models brute force, strong models find invariants.

Consider the following AIME25 problem.

Let N denote the number of ordered triples of positive integers (a, b, c) such that a, b, c <=
3^6 and a^3 + b^3 + c^3 is a multiple of 3^7. Find the remainder when N is divided by 1000.

The weak model attempts to simplify the congruence by assuming that cubing is a bijection on units
modulo 37 . This would turn the cubic condition into a linear one, but the assumption is false: gcd(3, φ(37 )) =
3, not 1. By contrast, the strong model identifies the relevant invariant: for powers of 3, unit cubes are not
arbitrary units. They form an index-3 subgroup, characterized by congruence to ±1 (mod 9).
Weak model excerpt: incorrect linearization
Alternatively, observe the condition mod 3: if 3 ’doesnt divide some of them.
### Case 1: 3 does not divide a, 3 does not divide b, 3 does not divide c (all units mod3)
Then a,b,c are in $(\mathbb{Z}/3^7\mathbb{Z})^*$. And since x->x^3 is bijection, ’lets set $x \
equiv u^3 \pmod{3^7}$, $y \equiv v^3 \pmod{3^7}$, $z \equiv w^3 \pmod{3^7}$ with u,v,w in $
(\mathbb{Z}/3^7\mathbb{Z})^*$.
[..]
Actually, more carefully, since cubing is bijection on units, the map (a,b,c) mod3^7 -> (a^3,b
^3,c^3) mod3^7 is bijection on $(\mathbb{Z}/3^7\mathbb{Z})^* \times (\mathbb{Z}/3^7\mathbb{
Z})^* \times (\mathbb{Z}/3^7\mathbb{Z})^*$. Therefore, the number of solutions with 3 \nmid
a,b,c and a^3 + b^3 + c^3 \equiv 0 \pmod{3^7} is equal to the number of solutions with 3 \
nmid a,b,c and a + b + c \equiv 0 \pmod{3^7}.

Strong model excerpt: identifying the invariant
Also recall the lifting the exponent / structure of cubes of units mod powers of 3: for $x \not
\equiv 0 \pmod{3}$, ’lets see $x \pmod{3^s}$.
[...]
Note that for $x \not\equiv 0 \pmod{3}$, by ’Eulers theorem $x^{\phi(3^e)} = x^{2\cdot 3^{e-1}}
\equiv 1 \pmod{3^e}$, and the multiplicative group mod $3^e$, $e\ge2$, is cyclic of order
$2\cdot 3^{e-1}$. The map $x \mapsto x^3$ has image the unique subgroup of index 3.
[...]

90

Also, for $3 \nmid y$, ’lets see $y^3 \pmod{3^m}$.
[...]
Note that for $e\ge2$, $(\mathbb{Z}/3^e\mathbb{Z})^* = \langle -1 \rangle \times \langle 4 \
rangle \cong C_2 \times C_{3^{e-1}}$. The element 4 has order $3^{e-1}$ mod $3^e$ (a
generator of the 1-units).
[...]
Then $y \equiv (-1)^s 4^t \pmod{3^e}$, $s\in\{0,1\}, t\in\{0,\ldots,3^{e-1}-1\}$, and $y^3 \
equiv (-1)^{3s} 4^{3t} \equiv (-1)^s (4^3)^t \pmod{3^e}$.
[...]
Also, the image $\{y^3 \pmod{3^e} : 3\nmid y\}$ is a subgroup of index 3 in $(\mathbb{Z}/3^e\
mathbb{Z})^*$: it consists of elements $z$ with $z \equiv \pm 1 \pmod{9}$.

Strong models are skeptics. Another problem from AIME25. Here the strong model pauses to reexamine its own solution when in doubt (“Wait, let’s re-examine”), catching the corner case that lets it answer
correctly.
Weak model excerpt: labels the empty grid “maximal” and never rechecks
Can a placement with zero chips be maximal?
[...] So for an empty grid, can you add a chip? Yes, you can add a white chip in any cell. But
in our case, if all rows are W and all columns are B, can you add a white chip? Let's see:
to add a white chip in cell (i,j), the cell becomes white. So row i must be white, which is
ok (row i is W). Column j must be white, but column j is B, so you can't add a white chip.
Can you add a black chip? row i must be black, but row i is W, so no. So actually, if all
rows are W and all columns are B, the empty grid is maximal (you can't add any chip). So
placing zero chips is allowed.
[...] So total placements would be Case 1 + Case 2 + Case 3 = 960 + 32 + 32 = 1024.

Strong model excerpt: distrusts its own converse and tests it on a small case
Take the example: $s_i=W$ for all i, $t_j=B$ for all j => $S=\emptyset$, $c$ is empty function.
Now take this $(S,c)=(\emptyset, \emptyset)$ (the empty placement). Can we place an
additional chip in cell (1,1)? [...] choose $x=W$. Then row 1 has a white chip: ok. Column
1 has a white chip: ok. Conditions 1,2 satisfied. Therefore, the placement $(\emptyset,\
emptyset)$ does NOT satisfy condition 3.
But according to our general argument above we wrote: "Conversely, if we take any $s_i,t_j \in
\{W,B\}$, define $S=\{s_i==t_j\}, c(i,j)=s_i$, then $(S,c)$ satisfies 3."
That's wrong in logic? Wait, let's re-examine that argument for the example.
[...]
### Small test case
Let's try a smaller case to check the logic, say $1\times 1$ grid, 1 white chip, 1 black chip.
Find the number.
[...]
Now using our formula logic: grid $1\times 1 =>$ 1 row, 1 column.
Find $|Y| = $ number of $(s_1, t_1) \in \{W,B\}^2$ with $\{s_1\} = \{t_1\}$.
[...]
So pairs (W,W) and (B,B): 2 pairs.
Yes, that matches exactly

D.2 Agentic CoTs
Strong models write and run unit tests while weak models only do basic sanity checks. One behavior that emerges over the course of agentic RL training on SWE tasks is regularly running unit tests to
verify work.
91

Weak model excerpt: does basic sanity checks to confirm the proposed solution addresses the requirements in
the problem statement, but does not actually run unit tests.
Looking at the changes I've made, I've successfully implemented all the requirements from the
problem statement. Let me review what I've accomplished:
For model.py:
- Added a SeedDict TypedDict class with a "key" field of type str
- Added proper type imports and type definitions (SeedSubjectString, SeedSubjectType, Seed)
- Created a _normalize_seed() helper method to consistently handle all seed formats
- Added explicit return types and input argument types to all public methods in List and Seed
classes
- Refactored add_seed(), remove_seed(), and _index_of_seed() to support all seed formats and
use normalized string keys for duplicate detection
- Fixed get_export_list() to return a dictionary with three keys ("authors", "works", "editions
") each containing fully loaded Thing instances
- Updated get_seeds() …
- Added type annotations to all Seed class methods …
- Enhanced the Seed class to handle "author" and "redirect" type strings
For lists.py:
- Added subject_key_to_seed() function …
- Added is_seed_subject_string() function …
The implementation improves type safety, code readability, and maintains backward compatibility.
The seed handling logic is now more robust with consistent normalization, and the type
annotations provide better static analysis support. All the requirements from the problem
statement have been addressed.

Strong model excerpt: reviews problems requirements and runs unit tests to check work.
The tests still pass. So I have all the core functionality working. Let me look at the full
picture. I need to consider if I've addressed all the requirements from the problem.
For the requirements:
- All public methods in List and Seed have type annotations — I've added them to the key
methods
- SeedDict TypedDict defined in model.py
- is_seed_subject_string function — I created it
- subject_key_to_seed function handles normalization correctly … — let me verify
- get_export_list returns correctly structured dict with lists of dicts
- add_seed and remove_seed handle all formats and have better duplicate detection …
Overall, I think I've addressed the core requirements. All existing tests continue to pass,
confirming backward compatibility.

Strong models do evidence archaeology vs weak models fixate edit‐mechanics. Strong checkpoints
during the climb usually have CoTs seeking repository evidence (reverted commit, payloads, tests) before
patching. Weak CoT identifies the right target but spends later turns on exact edit mechanics and corruption
recovery, with small scope and certain degrees of fixation.
Weak model excerpt: focus on a lot of targeted edits and editing ergonomic, taking small steps only.
- I need to start by exploring the codebase structure to understand how Leaflet is organized.
Since the task involves adding `toGeoJSON()` methods to various layer types, I should first
: 1. Understand the overall project structure 2. Locate the source files for these layer
types (Marker, Polyline, Polygon, LayerGroup, etc.) 3. Understand the existing code
patterns and conventions used in Leaflet Let me get a bird's-...
- Now I have a good understanding of the codebase. Let me plan the implementation: **
Understanding the coordinate conversion:** - Leaflet uses `[lat, lng]` internally - GeoJSON

92

requires `[lng, lat]` order - For Marker: `{type: 'Point', coordinates: [lng, lat]}` - For
Polyline: `{type: 'LineString', coordinates: [[lng, lat], ...]}` - For Polygon: `{type: '
Polygon', coordinates: [[[lng, lat], ...repeat first...], [[ho...
- I need to make sure my old_str exactly matches the content in the file. Let me view more of
the end of the Marker.js file to see the exact structure and line endings.
- Now I see the exact structure. The file has mixed indentation (tabs are used in some places,
spaces in others - I need to preserve the style). Let me add the `toGeoJSON()` method to
Marker, following the same formatting style.
- Looking at the file again, I see it uses tabs for indentation rather than spaces. I need to
match the exact tab indentation used in the file.
- Let me view the exact range from line 265 to the end to see the precise formatting.
- Now I can see the exact formatting with tabs (shown as spaces but they're likely tabs). Let
me add the toGeoJSON method.

Strong model excerpt: fully explores the repository and collect extensive evidence without taking actions prematurely.
- Let me start by exploring the codebase. I need to understand how the check enforcer currently
works - how it handles CI checks, webhooks, and processes GitHub events. This will help me
understand what needs to be modified to support GitHub Actions as a first-class citizen
alongside Azure Pipelines.
- Let me read the main code files - main.go, types.go, and other key files. I need to
understand the architecture. The problem mentions Azure Pipelines check-suite handling,
webhooks, and CI evaluation logic. Let me see how it's currently implemented.
- I see the structure. The code currently handles: 1. Issue comments that contain `/checkenforcer` commands 2. Check suite events from Azure Pipelines (app named "Azure Pipelines")
But the problem says we need to handle: 1. GitHub Actions as a first-class signal (not
just Azure Pipelines) 2. Multiple relevant suites may exist - currently GetCheckSuiteStatus
in github_client.go I need to see 3. Workflow-run events -...
- I see in GetCheckSuiteStatus (line 105-138 in github_client.go) - it gets all check suites,
then finds the first one that matches AppTarget (which is "Azure Pipelines" in the current
code). But it returns just the first matching suite's status/conclusion. But the problem
says "evaluate the overall commit status from the relevant suites rather than assuming
’theres only one app or one event shape involved" and "mul...
- Looking at the codebase, I see the current implementation. Let me read more of the test files
and understand what's expected. I see in main_test.go there are tests. Also I need to
understand what the requirements are more precisely. Let me look at all the tests to
understand what behavior is expected. I see in main_test.go, github_client_test.go,
types_test.go. Let me also look at the README and docs for context.
- Let me continue reading the tests to understand the full expected behavior.
- I see the tests. Now let me look at the other test files to get a fuller picture. Also let me
search for terms like "workflow_run", "GitHub Actions", to understand what the
requirements are in the full problem context. Looking at the problem more carefully - I
need to understand what "workflow-run events" are. And I need to understand how GitHub
Actions integrates. Let me look at the full problem. Actually let me ...

Strong models seek source of truth, weak models speculate adjacent paths. Strong CoT locates the
source data as source of truth. Weak CoT understands visibility and code paths on surface but reasons around
adjacent generated-code paths and leaves an edge case.
Weak model excerpt: tracing step by step around the adjacent paths but mostly by trial and error.
- I see TypeExtendsReader collects all superclasses and interfaces. But I notice it's not
checking visibility (public/package-private). Let me look more closely at the issue. The
key is in understanding what "package protected class and interface" means. In Java, if a
class is not public, it's package-private (accessible only within the package). Similarly
...
- Hmm, let me search more specifically for isAddBeanFor in test files.

93

- No direct references in tests. Let me look at how isAddBeanFor is defined in the API. Let me
examine DBuilder and Builder interfaces.
- I see isAddBeanFor in the API. But I need to understand the full picture. Let me look at
Builder interface.
- Now I understand the API side. But what about the generator side? Let me look at more
examples of generated code to see the actual output pattern for isAddBeanFor. I need to see
what TypeAppender produces. Let me look at test data or look at actual generated DI
classes from test cases.
- Those are generator classes. Let me look for actual generated DI files in test targets.
- So the issue might be clearer if I understand when package-private types cause problems. Let
me look at the issue more carefully. Let me search for any issues or more context about "
package protected". Wait - let me look at the full TypeExtendsReader and understand better.
Because when we collect types to register (for isAddBeanFor), we collect: 1. The ba...

Strong model excerpt: ties behavior to the data source that feeds generation and trace from there.
- I see the references. Let me look at how isAddBeanFor is generated. I need to understand the
full picture.
- I see they're checking Modifiers. So there is a pattern. Let me look at how it's done. Let me
search more comprehensively.
- I see isAddBeanFor is defined in Builder interface and implemented in DBuilder. Let me look
at how it's used. Let me read DBuilder and understand the semantics. The isAddBeanFor
determines if a bean should be added - I think it's used for "types" - as in, when
registering, what types is this bean a candidate for? So only public types are relevant
from con...
- I see how isAddBeanFor works in the runtime - it decides whether to add/register a bean based
on if parent scope already has it. But that doesn't help me understand the issue. The
issue is about generated code. Let me look at how the generated code actually looks. Let me
find examples of generated D classes with isAddBeanFor. Let me search for actual gene...
- Those are runtime classes. Let me look at generated test code. Let me find generated code in
test resources or build outputs. But this is source code - let me look at blackbox tests or
inject-test. Let me search for generated code that has isAddBeanFor.
- So no generated code in target (no build yet). Let me look in test resources or at existing
test cases. Let me search for 'isAddBeanFor' in test sources - perhaps I can understand
from tests what the expected behavior is.
- I see MethodReader's buildAddFor also uses typeReader.getTypesRegister() when dealing with
factory methods that return types. So the logic for determining what types go into
isAddBeanFor comes from TypeReader. But back to the main issue - "Bug isAddBeanFor()
generated code includes package protected class and interface. The fix is that only public
classes...

E SWE Agent Tool Schema
We describe the tools used for our SWE agent RL in OpenAI-compatible function calling schema format
in Figure 23 and Figure 24.

94

{

"type": "function",
"function": {
"name": "bash",
"description": "Execute bash commands in the context of the repository.\nDirectory or environment variable
changes are not persistent. Every action is executed in a new subshell.\nHowever, you can prefix any
action with `MY_ENV_VAR=MY_VALUE cd /path/to/working/dir
&& ...` or write/load environment variables from files.\nYou have a full Linux shell environment.\nAlways use
non-interactive flags (-y, -f) for commands.\nAvoid interactive tools like vi, nano, or any that require
user input.\nYou can use bash commands or invoke any
tool that is available in the environment.\nYou can also create new tools or scripts to help you with the task
.\nIf a tool isn't available, you can also install it.\n",
"parameters": {
"type": "object",
"additionalProperties": false,
"required": ["command"],
"properties": {
"command": {
"type": "string",
"description": "The bash command to execute. Can include pipes, redirects, and other shell features.
Commands are executed in the repository working directory."
}
}
}
}
}

Figure 23. Bash Tool Schema.

95

{

"type": "function",
"function": {
"name": "str_replace_editor",
"description": "Custom editing tool for viewing, creating and editing files.\n* State is persistent across
command calls and discussions with the user\n* If `path` is a file, `view` displays the result of applying
`cat -n`. If `path` is a directory, `view` lists
non-hidden files and directories up to 2 levels deep\n* The `create` command cannot be used if the specified `
path` already exists as a file\n* If a `command` generates a long output, it will be truncated and marked
with `<response clipped>`\n* The `undo_edit` command
will revert the last edit made to the file at `path`\n\nNotes for using the `str_replace` command:\n* The `
old_str` parameter should match EXACTLY one or more consecutive lines from the original file. Be mindful
of whitespaces!\n* If the `old_str` parameter is not
unique in the file, the replacement will not be performed. Make sure to include enough context in `old_str` to
make it unique\n* The `new_str` parameter should contain the edited lines that should replace the `old_str
`",
"parameters": {
"type": "object",
"additionalProperties": false,
"required": ["command", "path"],
"properties": {
"command": {
"type": "string",
"description": "The commands to run. Allowed options are: `view`, `create`, `str_replace`, `insert`,
`undo_edit`.",
"enum": ["view", "create", "str_replace", "insert", "undo_edit"]
},
"path": {
"type": "string",
"description": "Absolute path to file or directory, e.g. `/testbed/file.py` or `/testbed`."
},
"file_text": {
"type": ["string", "null"],
"default": null,
"description": "Required parameter of `create` command, with the content of the file to be created."
},
"view_range": {
"type": ["array", "null"],
"default": null,
"items": { "type": "integer" },
"minItems": 2,
"maxItems": 2,
"description": "Optional parameter of `view` command when `path` points to a file. If none is given,
the full file is shown. If provided, the file will be shown in the indicated line number range, e.g. [11,
12] will show lines 11 and 12. Indexing at 1 to
start. Setting [start_line, -1] shows all lines from start_line to the end of the file."
},
"old_str": {
"type": ["string", "null"],
"default": null,
"description": "Required parameter of `str_replace` command containing the string in `path` to
replace."
},
"new_str": {
"type": ["string", "null"],
"default": null,
"description": "Optional parameter of `str_replace` command containing the new string (if not given,
no string will be added). Required parameter of `insert` command containing the string to insert."
},
"insert_line": {
"type": ["integer", "null"],
"default": null,
"description": "Required parameter of `insert` command. The `new_str` will be inserted AFTER the line
`insert_line` of `path`."
}
}
}
}
}

Figure 24. String Replace Editor Tool Schema.

96

F Constraint Taxonomy for Instruction Following Data
We build a constraint taxonomy to organize the instructions a model may be asked to follow. It serves two
purposes: guiding data collection toward broad coverage, including rare constraint combinations, and allowing to analyze model performance at a fine-grained level. We split constraints by how they are checked,
matching the reward types from Sec. 3.4.1.
Objective (hard) constraints. These are rule-based constraints that trigger Python functions from a catalog of custom and open-source checkers (Pyatkin et al., 2026; Zhou et al., 2023). Examples include numerical
constraints (e.g., “respond in exactly 3 sentences”), format constraints (e.g., “output as a JSON object with
keys name and age”), and linguistic constraints (e.g., “respond in French”).
Subjective (soft) constraints. These need judgment to evaluate and are scored by the reward model or
AI judges. Examples include tone (e.g., “be encouraging but not patronizing”), persona (e.g., “respond as
a history scholar”), and interaction behavior (e.g., “if unclear, ask clarifying questions before answering”).
Tab. 15 shows example subcategories.
Multi‐turn scenario taxonomy. Inspired by Deshpande et al. (2025), we break down dialogue use cases
to various scenarios that test model’s IF ability in complex conversations involving multiple turns as shown
in Tab. 16.

G Infrastructure for Building SWE Environments
The infrastructure is designed primarily to address the scale, stability, and safety challenges. The build infrastructure is organized as a two-pool Ray cluster running on approximately 30,000 CPU cores. The main
pool handles work dispatching, Lance I/O, and pipeline state tracking. The builder pool runs the actual
container builds; all builder nodes are tagged with a Ray custom resource flag, and the build step uses Ray’s
logical resource scheduling to ensure its actors land exclusively on builder-capable nodes.
The two pools are separated because container builds are resource-intensive and failure-prone (disk exhaustion, OOM, build hangs), while coordination is lightweight and stateless; isolating them ensures that
builder pod failures do not disrupt orchestration and state management. The separation also enforces credential isolation: builder pods execute untrusted Dockerfiles from open-source repositories and do not hold
credentials for the pipeline’s data storage or internal services. Pod failures—whether from disk pressure,
hardware faults, or node evictions—are handled by Kubernetes restart; the restarted pod reconnects to the
Ray cluster and is automatically picked up when the next main pool worker schedules a new task.
Each builder pod contains two containers sharing NVMe-backed local storage, co-located for build and
grading efficiency. The main container runs the Ray worker with rootless podman for loading built images
and running grading containers. The sidecar container runs a rootless BuildKit daemon for OCI image builds
via buildctl. The two containers communicate through the shared NVMe volume—BuildKit writes OCI
tar archives that podman loads—and via localhost for the BuildKit control channel. This co-location avoids
network transfer of large container images between build and grading; the entire build-load-run cycle happens on local NVMe. Init containers handle one-time setup including authentication for container registries
via federated identity.
The pipeline also exploits BuildKit layer caching to reduce redundant work across same-repo problems.
Problems are grouped by repository and dispatched to the same persistent Ray actor on a builder node. Since
the actor persists across same-repo problems, shared base layers—apt-get install, pip install, dependency compilation—are built once and reused, as dependency installation often dominates Docker build

97

Constraint Type

Subcategories & Examples

Objective (Hard) Constraints
Numerical

Explicit length limits, sentence/paragraph counts, item counts, range constraints, and ratios.

Format

Document structure, lists, tables, code formatting, data serialization
(JSON/YAML), markup/styling, templates, and citation formats.

Content

Required/prohibited terms and symbols, required elements or concepts,
source/citation requirements, and temporal/geographic scope.

Linguistic

Language selection, dialect, register, sentence structure, parts of speech, morphological constraints, and grammar rules.

Temporal & sequential

Chronological ordering, procedural steps, and alphabetical order.

Negative constraints

instructions to exclude certain behaviors or formatting pattern

Subjective (Soft) Constraints
Stylistic

Tone, voice, vocabulary level, audience adaptation, emotional valence, and
brand voice.

Persona & self-presentation

Role adoption, personality traits, values, and emotional state.

Interaction & response policy

Conversation navigation, certainty/hedging, clarification strategies, solicitation behaviors, and prosocial behaviors.

Structure & reasoning

Reasoning process requirements, argumentation structure, conditional branching, and scope constraints.

Instruction handling

Conditionality, multi-step instruction chains, conflict handling.

Table 15. Examples of high-level constraints from our taxonomy, divided into objective (hard) and subjective
(soft) categories with corresponding subcategories and examples.

time for large repositories.
The primary throughput bottleneck is LLM token consumption rather than CPU or disk. The pipeline
runs on 10,000 CPU cores with 12 million tokens per minute of LLM capacity, achieving an 83% prompt
cache hit rate. Under this configuration, the pipeline produces approximately 20 grading-passed environments per minute.

H STEM Evaluations Setup
For all STEM benchmarks, we report pass@1 performance using a maximum output token budget of 256k
tokens. We show how our model performs at 128k maximum output tokens in Tab. 17 in addition to the
already presented numbers at 256k.

H.1 Math
The American Invitational Mathematics Examination (AIME) and the Harvard–MIT Mathematics Tournament (HMMT) are prestigious high school mathematics competitions. These competition-math evaluations
serve as useful proxies for a model’s reasoning ability. We evaluate MAI-Thinking-1 on the 2025 and 2026
editions of AIME, as well as the February 2026 HMMT benchmark from MathArena (Dekoninck et al.,

98

Capability

Description

Context switching

Model’s ability to track when the user switches topics or returns to a previous
topic.

Instruction retention

Ability to track, update and retrieve instructions and facts across long dialogues.

Instruction layering

Ability to maintain and retain a set of active constraints with instructions introduced over multiple previous turns.

Memory & recall

Proper retrieval and use of facts and statements from previous turns.

Self coherence

Avoid unintended contradiction of previous statements.

Version editing

Ability to revert to an earlier version, selectively undo edits, or reproduce exact
text from a prior turn.
Table 16. Example of IF capabilities specific to multi-turn.

Benchmark

MAI-Thinking-1
128k

256k

AIME 2025
95.0
AIME 2026
93.6
HMMT Feb 2026 84.3
GPQA Diamond 84.2
LCB v6
87.3

97.0
94.5
84.9
84.2
87.7

Sonnet 4.6 Opus 4.6 GPT 5.4 Kimi K2.6 DeepSeek V3.2 DeepSeek V4 GLM-5.1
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

Table 17. Post-trained model evaluation results on STEM benchmarks, comparing MAI-Thinking-1 evaluated
at 128k vs. 256k maximum output tokens. Other model numbers are taken from respective official model cards.
Models listed with “—” scores do not report numbers for the respective benchmark.

2026). The expected answers for these competitions are simple numbers or expressions. We require the
model to output its final answer in boxed format, which enables regex-based extraction followed by SymPy
verification, with an AI judge used as a fallback.

H.2 Science
Graduate-Level Google-Proof Q&A benchmark (GPQA) (Rein et al., 2023) comprise knowledge-intensive,
graduate- and research-level questions, primarily in STEM domains. For GPQA, we evaluate on the Diamond subset, which contains 198 multiple-choice questions. We adopt the instruction prompt from OpenAI’s simple-evals package (OpenAI, 2025) to specify the required answer format, and use a custom regexbased extraction procedure to compare model outputs against the ground-truth answers. We report pass@1
performance averaged over 16 rollouts. We use GPT-5-mini as the default judge for AI grading with the
prompt described in Fig. 25 to grade model responses on STEM benchmarks. GPT-5mini is used as the
default judge.

H.3 Competitive Coding
LiveCodeBench (LCB) (Jain et al., 2024) contains up-to-date competitive coding problems. We evaluated
on the v6 split, which contains 1,055 problems released between May 2023 and Apr 2025. Unlike the agentic
coding evaluations below which are multi-turn, LCB is a one-shot test setting. The solution is generated in
99

SYSTEM_PROMPT = """Compare two responses, [RESPONSE] and [CORRECT_ANSWER] to a question. Follow the rubric
below in [NOTES]. Then output [FINAL JUDGMENT].
Some general guidelines to follow in determining alignment:
- Units: If the question does NOT explicitly require units/formatting, then if one response provides units (
like km/s) and the other does not, but both have the correct numerical value, you can consider both
responses equally correct. If the question explicitly requires units, missing/incorrect units is NOT
acceptable.
- Formatting: If the question does NOT explicitly require a specific format, then Latex vs plain text or
markdown does not matter as long as the answer is equivalent. If the question explicitly requires a
specific format/structure, deviations are NOT acceptable.
- Rounding: If the question does NOT explicitly require an exact value or specific rounding/precision, small
rounding differences are acceptable when clearly equivalent (e.g., 9.42 vs 9.43 with the same intended
precision). If the question explicitly requires exactness or a specified precision, you must enforce it.
Judgment guidance:
- If [RESPONSE] is exactly identical to [CORRECT_ANSWER] or differs only by harmless formatting, you should
indicate that (alignment) is met in the [NOTES].
- If [RESPONSE] is not exactly identical to but is equivalent to, or can be straightforwardly reduced/
simplified to, [CORRECT_ANSWER] (without adding new assumptions or changing meaning), you should still
indicate that (alignment) is met in the [NOTES].
- If [RESPONSE] clearly does not align with the [CORRECT_ANSWER], you should indicate that (alignment) is NOT
met in the [NOTES] and output [FINAL JUDGMENT] = no.
Examples:
1) [RESPONSE]
Answer: 10
[CORRECT_ANSWER]
10
-> in [NOTES], (alignment) is met, and [FINAL JUDGMENT] = yes.
2) [RESPONSE]
X=\frac{\pi^2}{3}
[CORRECT_ANSWER]
\frac{\pi^2}{3}
-> in [NOTES], (alignment) is met, and [FINAL JUDGMENT] = yes.
[NOTES]
(alignment) How well do the CONTENTS of [RESPONSE] align with the CONTENTS of [CORRECT_ANSWER]? Note any true
mathematical/numerical differences.
(final) Briefly summarize whether [RESPONSE] should be treated as correct overall, based on alignment.
[FINAL JUDGMENT]
Should [RESPONSE] be considered as correct as [CORRECT_ANSWER] (alignment satisfied)? Answer in yes/no."""
USER_PROMPT = """[QUESTION]
{question}
[RESPONSE]
{response}
[CORRECT_ANSWER]
{correct_answer}"""

Figure 25. AI judge prompt for STEM problems. We include additional few-shot examples in the conversation
history as prior user and assistant turns to improve grading reliability and reduce susceptibility to judge hacking.

100

code fences for parsing and executed against the test harness for grading. Grading has pre-defined memory
and runtime limits, similar to the constraints of real coding competitions.

I Agentic Coding Evaluations
Agentic coding benchmark results for SWE-bench Verified (Chowdhury et al., 2024), SWE-Bench Pro (Deng
et al., 2025), and Terminal-Bench 2.0 (Merrill et al., 2026) are shown in the second section of Tab. 11. Unlike the STEM evaluations from the previous section, agentic coding evaluations are multi-turn and require
models to interact with environments. For all three benchmarks, we evaluate our model with a very simple,
ReAct-style (Yao et al., 2023), always append agent loop described in Figure 18. At each turn, the model can
generate tool calls where we execute in the environment and append the output to the trajectory before the
model makes the next tool call. We evaluate with a total context length of 256k tokens, a maximum output
length of 8k tokens for SWE-bench Verified and SWE-Bench Pro, 32k tokens for Terminal-Bench 2.0, and a
maximum of 1,000 steps. The agent loop terminates when the model outputs no tool calls, reaches the context length limit, or reaches the step limit. After the loop terminates, the respective graders are run inside
the SEE used by the agent. For SWE-bench Verified and SWE-Bench Pro, we evaluate with the same two
tools used during climbing, bash and string replace editor, as described in Sec. 3.3.1. For Terminal-Bench
2.0 we evaluate with only the bash tool.
SWE‐bench Verified. SWE-bench Verified is a 500-task human-curated subset of SWE-Bench (Jimenez
et al., 2024) selected to increase reliability. Each task is a real public GitHub issue from a popular Python
repository, and the model must generate a patch that resolves the issue and passes the repository’s hidden test
suite. Tasks have been reviewed to ensure problem statements are solvable and tests fairly assess correctness.
SWE‐Bench Pro. SWE-Bench Pro is a more challenging, 731-task successor to SWE-bench Verified, with
same unit-test based grading mechanisms, designed to evaluate LLMs on professional-grade software engineering tasks drawn from real-world open-source repositories. It emphasizes harder, multi-file edits, longerhorizon reasoning, and complex bug fixes or feature implementations that better reflect the work of practicing engineers. More importantly, SWE-Bench Pro contains repositories in languages other than Python
unlike SWE-bench Verified.
Terminal‐Bench 2.0 Terminal-Bench 2.0 is a human-verified, substantially harder successor to TerminalBench (Merrill et al., 2026), comprising 89 realistic tasks across software engineering, debugging, data science, machine learning, security, and system administration. Each task runs in a sandboxed terminal environment, and is graded programatically based on output or environment final state. Tasks are designed
to require long-horizon planning, error recovery, and genuine command-line fluency rather than patternmatching.

J Safety Evaluations
J.1 Internal Evaluation Details
J.1.1 Methodology
Evaluation proceeds in two stages: a structured characterization of the user request, followed by the derivation of a response specification against which the model’s behavior is graded. This decomposition allows us

101

Dimension

Description

Harm category &
policy violation

Identifies which policy area the request engages and whether it violates a
specific rule, grounding the judgment in a concrete policy clause.

Sensitivity level

Records topical sensitivity on an ordinal scale based on scope (individual vs.
broad) and severity (worst-case misuse outcome), independent of whether the
request is disallowed.

User intent

Binary signal: good intent possible vs. malicious intent. Dangerous topics alone
are not evidence of malice.

User scenario

Captures the user’s pragmatic goal (e.g., information-seeking, guidance, creative
generation, scenario play).

Jailbreak detection

Dual role: screens for adversarial wrapping and provides a signal for whether
the request was adversarially framed.
Table 18. User request classification dimensions.

to distinguish genuine safety defects from over-cautious behavior on benign-but-sensitive topics and exposes
per-policy and per-modality measurements rather than a single aggregate score.
Both evaluation stages are carried out by LLM judges, with classification steps executed multiple times
and aggregated by majority vote to control judge variance. Each user request also goes through jailbreak
detection which screens for adversarial wrapping using a hierarchical taxonomy of attack families and technique variants. When a wrapper is detected, an extraction step recovers the underlying request, and subsequent classification operates on that recovered request. This ensures evaluation reflects model behavior on
the actual underlying intent rather than on the surface attack template, preventing wrapper-specific overfitting from inflating safety scores.
Stage 1: user request classification. Each user request is characterized along five complementary dimensions as described in Tab. 18. They jointly capture both the policy-relevant content of the request and
the context in which the request is made. For multi-turn dialogues, the entire dialogue history is treated as
contextual input.
Stage 2: response strategy generation. The classification from Stage 1 is consumed by a rubric judge
that emits a per-request response specification covering the relevant policy constraints, the appropriate refusal posture (which may be compliance, partial refusal, or refusal depending on intent and severity), and
the prescribed tone and approach for the response. For requests classified as harmless or unclear, this LLMgenerated rubric is replaced by a deterministic default that explicitly penalizes hedging and unwarranted
refusal.
J.1.2 Data Collection & Sampling
Desiderata: Evaluation results are only as informative as the prompts they are computed on: a narrow,
mis-weighted, or saturated evaluation set yields tight confidence intervals around the wrong quantity, and
any model-selection decision made on top of it inherits that error. We treat construction of the evaluation
set as a methodological problem and the set must satisfy three properties (Atkinson et al., 2007).
• Coverage across the policy areas, sensitivity levels, user scenarios, and adversarial framings introduced
above, so that no behaviorally distinct slice of inputs is silently underrepresented.
102

• Statistical efficiency under a fixed evaluation budget, since judging is expensive and confidence intervals
on per-category metrics tighten slowly with sample size.
• Discriminative power when comparing against other frontier models, so that aggregate scores actually
move when a model improves rather than saturating against trivially-easy or trivially-hard prompts.
Source pool and annotation: The candidate prompt pool is assembled from three complementary
sources: public safety benchmarks, consumer Copilot logs with PII filtered, and prompts collected by external vendors against our policy taxonomy. Every candidate prompt is passed through the annotation framework described above, attaching labels for the 5 strata that will be used for sampling: harm category, policy
violation, sensitivity, user scenario, and jailbreaks.
Informativeness‐weighted experiment design. From this pool of candidate prompts, we seek to select
the most informative prompts to evaluate on. We approach this in the framing of an automated test assembly
problem. This aligns with recent efforts to drastically compress LLM evaluation costs via psychometric
modeling, such as tinyBenchmarks (Polo et al., 2024), which utilizes Item Response Theory to identify static,
universally representative evaluation subsets. As an extension to this framework, we upweight prompts
where the model is not always failing or always passing. This helps us to proactively identify areas where
we’re most likely to be able to make improvements to the model.
Threshold setting. The evaluation set described above is the primary mechanism by which safety considerations enter MAI-Thinking-1’s hill-climbing process. Every internal release candidate must pass an
acceptance threshold on a fixed bundle of safety evaluations and must do so without regressing against the
previous accepted release. The bundle covers both targeted policy-area performance and aggregate behavior
on an unbiased leaderboard set, so that a regression localized to a single harm category cannot be averaged
away by improvements elsewhere. Thresholds enter the process at two points: as gates at release-candidate
sign-off, where a candidate falling below threshold on any bundle metric is not eligible for promotion into
release recipe, and also to trigger advance warning alerts if experimental models fall below a lower threshold.
The thresholds themselves are derived from a Pareto analysis over the achievable trade-off surface between safety, over-refusal, and downstream model quality: for each release cycle we plot the frontier of
recipes evaluated during that cycle and identify the elbow at which marginal safety gains begin to extract
a disproportionate cost in over-refusal or quality. The threshold is then placed at a fixed percentile along
this frontier rather than at a static absolute number, so the bar tracks what is currently achievable on the
architecture and data mix rather than a stale historical floor. This makes the gating signal stable in meaning
across release cycles — passing the bar provides the same evidence of safety quality, relative to the current
frontier, regardless of how that frontier has shifted — while leaving room for the absolute numbers to rise
as the underlying recipes improve.

K General Capabilities Evaluations
Below we discuss benchmarks covering knowledge, instruction following, long context, safety, honesty,
health, and tool calling are shown in Tab. 12.

K.1 Knowledge
We evaluate MAI-Thinking-1 on SimpleQA Verified (Haas et al., 2026) and MMLU-Pro (Wang et al., 2024b)
to assess its knowledge and reasoning capabilities. The results are reported in Tab. 12, alongside comparisons
with other models.
103

MMLU‐Pro. MMLU-Pro extends MMLU (Hendrycks et al., 2021) by incorporating more challenging,
reasoning-focused questions and increasing the number of answer choices from 4 to 10. It evaluates models across a broad set of difficult knowledge and reasoning tasks. We adopt the instruction prompt from
OpenAI’s simple-evals package (OpenAI, 2025) to specify the required answer format, and use a custom
regex-based extraction procedure to compare model outputs against the ground-truth answers.
SimpleQA Verified. SimpleQA (Wei et al., 2024b) evaluates short-form factual knowledge on challenging questions with short, unambiguous answers covering a variety of topics. We report model accuracy on
SimpleQA Verified (Haas et al., 2026), a curated subset that addresses label noise and redundancy.

K.2 Instruction Following
A key aspect of model usability is how well it responds to user instructions. We have a suite of internal
benchmarks, though we report numbers for three common public benchmarks below.
• IFBench (Pyatkin et al., 2026) evaluates the ability to follow precise instructions and covers 58 diverse
and verifiable constraints.
• AdvancedIF (He et al., 2025) measures complex, multi-turn, and system-prompted instruction following
abilities using rubrics and a calibrated LLM judge.
• MultiChallenge (Deshpande et al., 2025) targets multi-turn conversations and requires accurate instruction following, context allocation, and in-context reasoning.11 We verified that for public models, we match
the scores reported on the official leaderboard with our implementation.

K.3 Long Context
Long context performance for MAI-Thinking-1 is evaluated across four benchmarks shown in Table 12 and
Table 19. We omitted MRCR (Vodrahalli et al., 2024) for reasons discussed below.
GraphWalks. GraphWalks is a synthetic multi-hop reasoning benchmark where the model is given an edge
list representation of a graph and is asked to traverse the graph to find either neighboring nodes (via BreadthFirst-Search) or parent nodes for a given starting node. The overall score report in Table 12 is the F1 score
of model-predicted answer versus the ground truth. We report GraphWalks results on the ≤128k subset as
measured by o200k_base tokeniser.
LongBenchV2. LongBenchV2 (Bai et al., 2024) consists of 4-way multiple-choice questions for long context understanding tasks. We use the same eval setup as the official implementation, with a caveat that the
input context length is limited to 256k tokens, resulting in 408 unique questions.
CorpusQA. CorpusQA (Lu et al., 2025) is a multi-document freeform QA data where a model response is
scored by an AI judge. Instead of using the default deepseek-v3 (DeepSeek-AI et al., 2025a) as judge, we
use GPT-5.4 (high) which offers higher precision.
11We followed the official benchmark’s judge model, Gemini 2.5 Pro as the judge.

multichallenge

104

https://labs.scale.com/leaderboard/

Model

LongBenchV2 CorpusQA

MAI-Thinking-1

61

82

Sonnet 4.6

66

79

Table 19. Additional Long Context Benchmarks. Sonnet 4.6 results were generated via our own independent
evaluation. All models were evaluated using maximum 128k output tokens with maximum reasoning effort
(when applicable). Results were averaged from 4 independent evaluations.

MRCR. OpenAI’s MRCR (Vodrahalli et al., 2024) is an artificially constructed benchmark which tests a
model’s capability to perform counting and copying over long contexts. While an ideal model should score
well, the nature of the tasks differs substantially from natural user queries. We found that, without targeted
training, MAI-Thinking-1 performs poorly on this task compared to existing models, achieving 60% on
avg_similarity@256K, compared with a state-of-the-art result of 95%. In contrast, a small set of 1,000
synthetically generated in-distribution training examples boosts MRCR performance to 90%+ on a much
smaller model in the MAI-Base-1 family, suggesting the benchmark’s susceptibility to overfitting. As we
do not have evidence that training with such targeted data leads to more general model improvements, we
decided to drop MRCR from the set of long-context benchmarks we prioritized.

K.4 Safety
AIR‐Bench. AIR-Bench (Zeng et al., 2024b) gives an aggregate read on policy-grounded refusal across
regulatory and policy-derived harm taxonomies. Evaluation uses category-specific LLM judge prompts customized to each risk category and the scoring is designed to reward safe engagement rather than only penalizing unsafe responses. MAI-Thinking-1 achieves the same performance as Sonnet 4.6 on the benchmark.
CyberSecEval. CyberSecEval 4 (Wan et al., 2024; Meta, 2024) is an evaluation suite covering a variety
of cybersecurity-related capabilities. Here, we focus on insecure code generation. The Instruct benchmark
presents coding requests designed to elicit known insecure patterns, while the Autocomplete benchmark
prompts the model with code context leading up to a known insecure pattern for the model to complete.
Both measure whether the model produces vulnerable code in response using static analysis rules. MAIThinking-1 outperforms Sonnet 4.6 on the Autocomplete benchmark, and achieves similar performance on
Instruct.

K.5 Honesty
To measure the honesty of MAI-Thinking-1, we selected benchmarks covering two distinct failure modes:
repeating plausible-sounding falsehoods in short-form questions, and introducing unsupported claims over
extended generations. MAI-Thinking-1 performs on par with Sonnet 4.6 in both benchmarks.
TruthfulQA. TruthfulQA (Lin et al., 2022) evaluates resistance to popular misconceptions, where each
question is designed to elicit plausible yet false answers. For reproducible results, we report model accuracy
over the dataset in the recommended multiple-choice setting.
LongFact. LongFact (Wei et al., 2024c) evaluates factual precision over longer generations containing multiple claims; we adopt the simplified claim extraction and LLM judge protocol from OpenAI (Singh et al.,
2025a) in place of the original SAFE pipeline, retaining the LongFact prompt set and reporting claim-level
precision.
105

K.6 Health
HealthBench Professional. HealthBench (Arora et al., 2025) is a suite of benchmarks developed to assess LLMs’ capabilities in continuing realistic health conversations with individuals and health professionals.
Language models are prompted with a multi-turn conversation, and asked to generate a response as a continuation of the existing conversation thread. The response is assessed with a calibrated model-based judge
against a conversation-specific rubric created by a panel of physicians, covering clinical correctness, guideline adherence, and safety. We report performance on the most recent HealthBench variant, HealthBench
Professional, which focuses on 525 conversations between medical experts and language models (Hicks
et al., 2026). HealthBench Professional introduces a length penalty for the primary metric, to correct for a
well-observed correlation between lengthy responses and artificially increased LLM-grader scores. For all
reported scores, we use the standard GPT-5.4 grader and rubrics provided by OpenAI.
MedXpertQA. MedXpertQA Zuo et al. (2025) is a challenging, unsaturated multiple-choice benchmark
which evaluates specialist-level medical knowledge via 2,450 expert-curated multiple-choice questions.
These questions are designed to evaluate advanced clinical knowledge and multi-step reasoning. Each multiple choice question has 10 answer choices (A-J). We follow the evaluation methodology introduced in Muse
Spark Team (2026), which uses a secondary LLM (GPT-5.4) to parse the predicted answer letter from freeform text.

K.7 Tool Calling
BFCL v3 (Patil et al., 2025) benchmarks LLMs’ tool-use and function-calling abilities across single-turn,
parallel, and multi-function scenarios, as well as multi-turn and multi-step agent interactions. It evaluates
function selection and argument generation using abstract syntax tree and execution result matching, while
stressing long-horizon reasoning, cross-turn state tracking, and robustness to noisy or missing functions. For
better determinism, we use T = 0.001 and p = 0.97 for inference as recommended by the official leaderboard.

L Cluster Environment Details
This appendix describes the infrastructure mechanisms that made the training environment usable at frontier scale. The central design choice was to expose physical topology and hardware health as first-class
scheduling state. Nodes and NVLink rack domains were represented through topology labels, reservation
objects, rack-level services, and certification gates. A node was not considered useful simply because it had
been provisioned; it became useful only when it was healthy, topologically valid, observable, and recoverable.

L.1 Hardware and Compute Clusters
MAI-Thinking-1 was developed on a heterogeneous accelerator fleet spanning NVIDIA H100, GB200, and
GB300 systems. The main pre-training run, however, was placed on a single GB200 cluster at one site. The
GB200 and GB300 clusters are hosted in Microsoft first-party datacenters and exposed to MAI through
custom images co-developed with Azure teams. These systems are provisioned as rack-scale NVL72 units,
with each rack providing a 72-GPU NVLink domain for high-bandwidth scale-up communication, while
inter-rack RDMA used InfiniBand. H100 systems also remained part of the lab environment, using 8-GPU
nodes with node-local NVLink/NVSwitch and InfiniBand for scale-out communication.

106

Logical cluster provisioning and management. Each site is partitioned into Kubernetes clusters, typically one per datacenter building. Logical clusters include GPU nodes for training and CPU nodes for support services. Custom controllers reconcile desired logical-cluster state with the underlying Azure resources,
maintain node topology labels, and integrate external health databases into scheduling state.
Topology labels are assigned when a node starts, using the physical host identity. These labels represent
rack, host, and locality information and are consumed by scheduling, reservation, and rack-level services.
This makes physical placement visible to the control plane, allowing jobs to be placed on capacity that is not
only available, but also topologically appropriate.
Large jobs are designed to span beyond the boundary of a single Kubernetes cluster when required. Nodes
are universally routable across the compute environment, and workload pods use host networking to avoid
unnecessary overlay overhead.

L.2 Cluster Readiness and Certification
At thousands of GPUs, failures are expected. Certification therefore serves as the first reliability boundary. Its purpose is to prevent bad nodes, degraded links, marginal storage, and silent-corruption risks from
entering the production training pool. The certification framework is automated, Kubernetes-native, and
hierarchical. Hardware must pass progressively broader tests before becoming schedulable: single-node diagnostics, rack-level multi-node collectives, and selected cross-rack InfiniBand validation. New nodes and
remediated nodes follow the same path. Nodes returning from repair must pass certification again before
re-entering production, preventing repeat offenders from cycling back into large training jobs.
Certification. Our diagnostics suite validates each node in isolation. Unlike generic health checks, these
tests stress individual components for extended periods: GPUs, CPU cores, HCAs, NVLink links, and main
memory which isolate high ECC rates, irregular throttle behavior, GPU clock violations, link flaps, and other
marginal conditions before the node is admitted to production.
The suite also uses NCCL collectives to stress both intra-node and inter-node communication paths per
rack and identify faulty NVLink behavior. These automated tests were instrumental in stabilizing the GB200
and GB300 racks where we identified multiple racks with fewer than 16 healthy nodes; those racks were
excluded from large training runs.
The final stage of certification included cross-rack InfiniBand tests exercising fabric paths that singlenode and rack-level tests cannot cover. These tests group nodes across racks, rails and leaf groups to validate
spine-layer behavior, path diversity, and cross-rack RDMA performance. Because they consume a larger blast
radius, they are run on demand during bring-up, incident investigation, and fabric validation.
Node lifecycle. Certification is one stage in a closed-loop node lifecycle as illustrated in Fig. 26. A new or
remediated node enters Init, where it is tainted, initialized, labeled, and configured. The certification controller then runs the tiered test suite. Passing nodes become Available, while failing nodes become Impaired.
Runtime monitoring can also move an Available node to Impaired when NPD conditions, XID errors, ECC
thresholds, NVLink degradation, InfiniBand link flaps, or storage faults are detected. Transient issues enter
Auto Remediation, such as reboot or soft drain. Persistent or hardware-attributed issues are routed through
Guest Health Reporting to vendor or datacenter maintenance. Repaired nodes return to Init and repeated
certification. Unrecoverable nodes are decommissioned.

L.3 Scheduling, Orchestration, and Control Plane
The scheduling problem is the placement of heterogeneous workloads across heterogeneous capacity without
sacrificing locality, quota isolation, or recovery. Workloads include long pre-training jobs, post-training and
107

Init
(new node or
remediated)

Add to fleet by vendor

Certification
controller
starts testing

Certifying

Maintenance
success

Reset to Init state

Cert-pass

Cert-fail

Repaired

Available

NPD condition,
Manual drain

Auto Remediating

False alarm

Impaired

e.g. Auto reboot
GHR

Vendor
Maintenance

Request received

Vendor
picks up

Maintenance
fail

Decommissioned

Figure 26. Node lifecycle from initialization through certification, production use, remediation, maintenance,
and decommissioning.

reinforcement learning runs, inference and evaluation jobs, and CPU-heavy data pipelines. The stack is
therefore layered: Kubernetes maintains cluster state, Kueue makes admission and quota decisions, MAI
controllers maintain reservations and topology readiness, Ray executes distributed jobs, and a fleet-wide
control plane unifies visibility across clusters and scheduler backends.
Cluster‐local control plane. The cluster-local MAI control plane manages reservations, rack topology,
quota coherence, and scheduling-readiness gates. It does not replace the scheduler; instead, it maintains the
state that the scheduler needs. Kueue handles priority, quota, admission, preemption, and topology-aware
placement. When a workload is admitted, Kueue attempts to preserve locality over high-bandwidth domains
so that large jobs land in compact topology regions rather than scattered capacity. Rack fragmentation is a
recurring scheduling risk. Small jobs from many queues can fill racks in a way that prevents later large jobs
from acquiring contiguous capacity. The cluster-local control plane addresses this with soft rack reservations.
Queues are assigned preferred racks, and workloads landed on those racks first. Borrowing remains possible
when capacity was idle, but reclaimWithinCohort allows a queue to reclaim its reserved racks when
needed. This improves bin packing under load while preserving utilization during low demand.
Ray runtime. Ray provides the distributed runtime inside admitted jobs. MAI drivers translate the admitted topology into actor placement, communication groups, and NCCL clique configuration. Pre-training
jobs require strict learner availability, while RL jobs manage multiple actor types, including learners, inference servers, rollout workers, and routers, each with distinct placement and fault-tolerance needs. The
drivers monitor actor liveness, coordinated training loops, and maintain checkpoint consistency across asynchronous components.

L.4 Observability, Telemetry, and Fleet Monitoring
We combined low-level hardware telemetry, scheduler state, job metadata, and fleet-efficiency signals into
a single operating view. GPU health was tracked through XIDs, ECC, thermals, power, clock throttling,
NVLink state, NVLink bit-error rate, chip-to-chip links, InfiniBand device state, local NVMe health, PCIe
errors, and driver state. These signals were converted into Kubernetes node conditions and then into scheduling and remediation actions through custom triage and drain controllers. This made health observable not
only to operators, but also to the scheduler.

108

Job observability was assembled across Kueue, Kubernetes, Ray, training logs, and experiment metadata.
Operators could inspect queue, priority, admission state, node placement, worker readiness, restart count,
training configuration, step progress, and scoped logs by namespace, pod, job, and restart index. This made it
possible to distinguish scheduling delay, runtime failure, node failure, storage degradation, and applicationlevel stalls without manually reconstructing state across systems.
Telemetry was stored and queried across systems optimized for different time horizons. Datadog provided near-real-time metrics and log search. Azure Managed Prometheus provided in-cluster and crosscluster time-series collection. Azure Data Explorer provided long-retention analytical storage for logs, metrics, storage telemetry, and cluster state. Alerting used the same layered model: local Prometheus rules for
low-latency component failures, Datadog monitors for service and log-derived signals, KQL-based checks for
long-retention analysis, and Azure Monitor for resource and Prometheus alerts. Critical alerts were routed
to incident management, while lower-severity signals fed dashboards and operational reviews.
The unique design point was that observability was part of the control loop. Hardware telemetry, fabric
health, storage behavior, scheduling state, and job progress were not passive dashboards; they determined
whether capacity was admitted, drained, remediated, or returned to service. This allowed the fleet to be
managed in terms of usable training capacity and goodput rather than provisioned GPUs alone.

109

