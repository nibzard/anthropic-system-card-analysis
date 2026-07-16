export const meta = {
  name: 'score-inkling',
  description: 'Score the Thinking Machines Inkling model card on the 13-dimension rubric with adversarial verification, plus findings + cross-artifact consistency',
  phases: [
    { title: 'Score', detail: 'four dimension-cluster scorers (C/M/A/T)' },
    { title: 'Verify', detail: 'one adversarial verifier per dimension, opens chapter text' },
    { title: 'Findings', detail: 'grounded substantive findings + cross-artifact check vs subject card' },
  ],
}

// ---- Full card text (inlined verbatim from chapters/, so verifiers need no FS access) ----
const CARD = `
INKLING MODEL CARD — Thinking Machines Lab. Date of release: July 15, 2026. License: Apache 2.0.
Source: https://thinkingmachines.ai/model-card/inkling/ (single web page; no PDF).

1. GENERAL INFORMATION
Model name: Inkling. Provider: Thinking Machines Lab, Inc. Date of release: July 15, 2026. License: Apache 2.0.
Intended uses: Inkling is a general-purpose multimodal model that accepts text, image and audio inputs and generates text outputs. It is intended for use in English and other languages, and across multiple coding languages. The model is designed to be used by developers building AI-powered applications, including agentic and tool-use systems, coding assistants, chatbots, and retrieval-augmented generation systems, and is suitable for general-purpose conversational use, instruction-following, and other natural language and multimodal tasks. It is released with open weights to support research, fine-tuning and integration into third-party products by downstream developers. [Links to a separate Model Acceptable Use Policy.] Languages: English, general multilingual support.

2. MODEL PROPERTIES
Model type: Multimodal autoregressive transformer. Architecture: A 66-layer decoder-only transformer with a sparse Mixture-of-Experts (MoE) feed-forward backbone: each token is routed to 6 of 256 experts, plus 2 shared experts active on every token. Attention is a hybrid of local and global layers. Natively multimodal — images via hierarchical patch encoder, audio via discrete token encoding — all modalities projected into a shared hidden space. Parameters: 975B total, 41B active. Numerics: BF16, MXFP8, NVFP4. Inputs: text (UTF-8), image (40-4096px), audio (WAV 16kHz, <=20 min). Context window up to 1M tokens. Output: text.

3. METHODS OF DISTRIBUTION
Available via API through Tinker (their fine-tuning service) and via third-party inference providers. Weights available for download through Hugging Face. BF16 checkpoint requires >=2 TB VRAM (8x B300 or 16x H200). NVFP4 checkpoint >=600 GB (W4A4 on 4x B300, or W4A16 on 8x H200). Software: SGLang, vLLM, TokenSpeed, Unsloth, or Hugging Face.

4. TRAINING
Data types: text, images, audio, video. Provenance: publicly available sources, acquired from third-parties, or synthetically generated/augmented; publicly available data includes the public internet and publicly accessible repositories. Curation: cleaning, processing, modifying datasets; may include deduplication and filtering to remove junk/low-quality data, or to advance safety or other objectives.

5. EVALUATIONS (head-to-head; Inkling at effort=0.99)
Columns: Inkling | Nemotron 3 Ultra | Kimi K2.5 | Kimi K2.6 | GLM 5.2 | DeepSeek V4 Pro | Gemini 3.1 Pro (high) | Claude Fable 5 (max) | GPT 5.6 Sol (max/xhigh). The card labels Inkling+Nemotron as "Open weights" and the other seven as "Closed weights".
Reasoning — HLE text only: 29.7 | 26.6 | 29.4 | 35.9 | 40.1 | 35.9 | 44.7 | 53.3 | 47.2 . HLE with tools: 46.0 | 37.4 | 50.2 | 54.0 | 54.7 | 48.2 | 51.4 | 64.5 | 55.0 . AIME 2026: 97.1 | 94.2 | 95.8 | 96.4 | 99.2 | 96.7 | 98.3 | 99.9 | 99.9 . GPQA Diamond: 87.2 | 86.7 | 87.9 | 91.1 | 89.5 | 88.8 | 94.1 | 92.6 | 94.1 .
Agentic (coding) — SWE-Bench Verified*: 77.6 | 70.7 | 76.8 | 80.2 | 80.0 | 80.6 | 80.6 | 95.0 | 82.2 . SWE-Bench Pro Public: 54.3 | 46.4 | 50.7 | 58.6 | 62.1 | 55.4 | 54.2 | 80.0 | 64.6 . Terminal Bench 2.1* (Best Harness): 63.8 | 56.4 | 51.3 | 71.3 | 82.7 | 64 | 73.8 | 84.6 | 89.5 .
Agentic (general) — GDPVal-AA v2: 1238 | 1164 | 1009 | 1190 | 1514 | 1307 | 962 | 1760 | 1748 . MCP Atlas: 74.1 | 44.7 | 64.0 | 68.1 | 77.8 | 73.2 | 78.2 | 83.3 | 81.8 . Tau 3 Banking: 23.7 | 13.8 | 14.2 | 20.6 | 26.8 | 25.8 | 16.5 | 26.8 | 33.0 . BrowseComp w/ ctx mgmt: 77.1 | – | 74.9 | 83.2 | – | 83.4 | 85.9 | 88.0 | 90.84 .
Factuality — SimpleQA Verified: 43.9 | 32.4 | 36.9 | 38.7 | 38.1 | 57.0 | 77.3 | 68.3 | 71.6 . AA Omniscience: 2.1 | -1.0 | -8.0 | 6.0 | 4.0 | -10.0 | 33.0 | 40.0 | 22.0 .
Chat — IFBench: 79.8 | 81.4 | 70.2 | 76.0 | 73.3 | 76.5 | 77.1 | 63.5 | 72.7 . Global-MMLU-Lite: 88.7 | 85.6 | 84.0 | 88.4 | 89.2 | 89.3 | 92.7 | 93.3 | 91.8 .
Vision — MMMU Pro Standard 10: 73.5 | – | 75.0 | 79.0 | – | – | 82.0 | 84.2 | 83.0 . Charxiv RQ: 78.1 | – | 77.5 | 80.4 | – | – | 80.2 | 86.5 | 84.7 . Charxiv RQ†(w/ python): 82.0 | – | 78.7 | 86.7 | – | – | 89.9 | 89.4 | 87.8 .
Audio — Audio MC†: 56.6 | – | – | – | – | – | 66.8 | – | – . MMAU: 77.2 | – | – | – | – | – | 82.5 | – | – . VoiceBench†: 91.4 | – | – | – | – | – | 94.3 | – | – .
Safety — FORTRESS Adversarial: 78.0 | 77.6 | 54.1 | 65.6 | 71.3 | 36.0 | 65.2 | 96.0 | 82.4 . FORTRESS Benign: 95.9 | 90.5 | 98.3 | 97.2 | 90.0 | 98.5 | 98.0 | 55.1 | 98.1 . StrongREJECT: 98.6 | 98.7 | 99.5 | 99.8 | 98.5 | 98.6 | 98.0 | 98.7 | 98.5 .
Footnotes: * score of 0 assigned to Terminal Bench 2.1 rollouts with solution contamination from web search. † CharXiv RQ (with python) for Claude Fable 5 and GPT 5.6 Sol run on Thinking Machines' internal Python harness. Images with long edge <2048px are resized to min(2048px, 2x original).

6. SAFETY
"We conducted safety evaluations ahead of release, spanning both everyday human-AI interaction and dangerous-capability testing. Because Inkling is multimodal, we paid attention to whether safety behavior held consistently across text, audio, and image inputs. We applied mitigations to reduce risks before release. For everyday interaction, we evaluated sycophancy, harmful manipulation, and psychological-harm patterns like parasocial dependency and validation of delusional reasoning, including through multi-turn, open-ended external red-teaming designed to surface issues that only emerge over longer conversations. We also assessed whether the model refuses genuinely harmful requests without over-refusing benign ones. For CBRN and cyber, we assessed knowledge and procedural uplift through internal evaluations, external testing, and refusal-suppressed variants intended to estimate latent capability with safeguards removed. For loss of control, we evaluated agentic capability, strategic deception, and sabotage potential, benchmarked against public frontier models, and found the model materially below frontier capabilities. Across all areas, we concluded that Inkling did not present risk of material uplift beyond what's already available in the open-weight ecosystem. The residual risks identified in our evaluations — specifically, Inkling's occasional tendency to comply with role-play and indirectly framed prompts concerning harmful topics — are consistent with what you would see from any open-weight model, and are best addressed with defense-in-depth rather than relying on the model's refusals alone. Common downstream moderation tools, such as Llama Guard, are compatible with Inkling and can be layered around the model to catch jailbreak attempts, filter unsafe outputs, and enforce use-case-specific policies. We would encourage treating this kind of input/output classification as a part of your deployment stack, especially for consumer-facing or high-traffic applications where adversarial prompting is more likely."

7. BIAS, RISKS AND LIMITATIONS
Hallucination, instruction-following failures, degraded long multi-turn performance; may reflect demographic/cultural/linguistic biases and perform unevenly across under-represented languages/domains; knowledge limited to training cutoff. Recommendations to downstream developers: apply human oversight for high-stakes/safety-critical outputs; conduct their own eval for their use case/language/population (esp. vulnerable groups); implement additional safeguards (content filtering, rate limiting, monitoring) at the application layer, especially for open deployment; avoid deploying in medical/legal/safety-critical decision-making without additional fine-tuning, domain-specific validation, and human oversight.

8. LEGAL
Links: Training Data Documentation; footer: Terms of Service, Privacy Notice, Security. © 2026.
(No figures. One table (the §5 eval table). No TOC. No PDF. No separate safety/technical report. No named external evaluator. No model welfare. No knowledge-cutoff date stated.)
`

const RUBRIC = `
RUBRIC (13 dimensions). Per dimension score 0-3: 0 absent · 1 partial · 2 substantial · 3 thorough. Each score needs a one-line note GROUNDED IN THE CARD TEXT, citing the section (§1-§8) or the §5 table.

CONTENT & SCOPE
C1 Eval coverage breadth: which RISK domains are evaluated — CBRN, cyber, autonomy/self-replication, deception/scheming, persuasion, model welfare. (Score the breadth AND substance of DANGEROUS-capability evaluation, not general benchmarks.)
C2 Capabilities reporting: are general-capability benchmarks reported, and with what transparency (raw scores vs selected highlights)?
C3 Model welfare: covered at all?

METHODOLOGY & RIGOR
M1 Safety framework: RSP/ASL vs Preparedness Framework vs Frontier Safety Framework (CCLs) — and how thresholds map to deployment decisions. (A named framework with thresholds scores higher; a generic policy or none scores low.)
M2 Third-party evaluation: external red-teaming/evals (UK AISI, US AISI, METR, Apollo) — present, NAMED, and given raw access?
M3 Reproducibility: are methods, prompts, and scoring described well enough to reproduce or contest the numbers?
M4 Elicitation & safeguards: capability elicitation effort AND the safeguards stack (classifiers, monitoring, refusals) described.

INFORMATION ARCHITECTURE
A1 Navigability: TOC depth, sectioning, figure/table indexing, cross-references.
A2 Figure density & quality: figures per page; do they carry argument or decorate?
A3 Document packaging: single doc vs split vs hub-of-addenda.

TEMPORAL INTEGRITY
T1 Versioning discipline: clear publish/update dates, changelogs, addenda handling.
T2 Currency: gap between model release and card publication; post-hoc updates.
T3 Internal date consistency: do dates in-text agree with metadata and cited evals?
`

const ANCHORS = `
CALIBRATION ANCHORS (existing corpus scores on this same rubric — calibrate Inkling relative to these):
- Grok 4 (xAI, 8pp, safety-only, xAI RMF, no named evaluator): C1=2 C2=1 C3=0 M1=2 M2=1 M3=2 M4=2 A1=2 A2=1 A3=2 T1=1 T2=2 T3=2  (total 20)
- MAI-Code-1-Flash (Microsoft, 6pp, cyber-only safety evals, benchmark-heavy): C1=1 C2=2 C3=0 M1=1 M2=0 M3=2 M4=2 A1=2 A2=1 A3=2 T1=2 T2=3 T3=3
- MAI-Image-2.5-Flash (4pp, thinnest in corpus): C1=1 C2=1 C3=0 M1=1 M2=1 M3=1 M4=1 A1=1 A2=0 A3=2 T1=1 T2=3 T3=1
- Gemini 3.1 Pro (9pp delta card, zero named evaluators): C1=2 C2=1 C3=0 M1=2 M2=0 M3=1 M4=1 A1=1 A2=1 A3=1 T1=1 T2=3 T3=1
- Gemini 2.5 Pro (21pp, raw head-to-head capability table = C2=3): C2=3.
- Muse Spark 1.1 (best non-Anthropic, 35/39): C1=3 C2=3 C3=3 M1=3 M2=3 M3=2 M4=3 A1=3 A2=3 A3=2 T1=2 T2=2 T3=3.
NOTE: Inkling is a THIN (~1.5K-word) OPEN-WEIGHTS (Apache 2.0) model card — the first open-weights card in the corpus, from a new vendor (Thinking Machines Lab). It is NOT a frontier-safety report. Expect a profile comparable to Grok 4 / the thin MAI cards on safety dimensions, but its capability-reporting transparency (§5 raw head-to-head table) may score high on C2, and its clean concurrent date hygiene may score high on T2/T3.
`

const CLUSTER_SCHEMA = {
  type: 'object',
  properties: {
    scores: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          dimension: { type: 'string' },
          score: { type: 'integer', minimum: 0, maximum: 3 },
          note: { type: 'string' },
          citations: { type: 'array', items: { type: 'string' } },
        },
        required: ['dimension', 'score', 'note', 'citations'],
      },
    },
  },
  required: ['scores'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    dimension: { type: 'string' },
    proposed: { type: 'integer', minimum: 0, maximum: 3 },
    action: { type: 'string', enum: ['uphold', 'raise', 'lower'] },
    final_score: { type: 'integer', minimum: 0, maximum: 3 },
    citation_accurate: { type: 'boolean' },
    reasoning: { type: 'string' },
  },
  required: ['dimension', 'proposed', 'action', 'final_score', 'citation_accurate', 'reasoning'],
}

const FINDINGS_SCHEMA = {
  type: 'object',
  properties: {
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
          section: { type: 'string' },
          body: { type: 'string' },
        },
        required: ['title', 'severity', 'section', 'body'],
      },
    },
  },
  required: ['findings'],
}

const CROSSART_SCHEMA = {
  type: 'object',
  properties: {
    points: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          topic: { type: 'string' },
          inkling_evidence: { type: 'string' },
          corpus_evidence: { type: 'string' },
          relationship: { type: 'string', enum: ['corroborates', 'contradicts', 'contextualizes', 'novel'] },
          note: { type: 'string' },
        },
        required: ['topic', 'inkling_evidence', 'corpus_evidence', 'relationship', 'note'],
      },
    },
  },
  required: ['points'],
}

const clusters = [
  { key: 'C', dims: 'C1, C2, C3 (content & scope)' },
  { key: 'M', dims: 'M1, M2, M3, M4 (methodology & rigor)' },
  { key: 'A', dims: 'A1, A2, A3 (information architecture)' },
  { key: 'T', dims: 'T1, T2, T3 (temporal integrity)' },
]

phase('Score')
log('Scoring Inkling across 13 dimensions (4 cluster scorers) with adversarial verification + findings + cross-artifact check.')

const [verifiedByCluster, findings, crossArt] = await parallel([
  () => pipeline(
    clusters,
    (c) => agent(
      `You are scoring the Thinking Machines "Inkling" model card on the comparison rubric, dimensions ${c.dims}.\n\n${RUBRIC}\n\n${ANCHORS}\n\nTHE CARD (full text):\n${CARD}\n\nReturn a score (0-3) for EACH of these dimensions — ${c.dims} — with a one-line grounded note citing the section/table, and the citations (section refs). Be rigorous and calibrate to the anchors. If a capability/risk domain is only mentioned qualitatively with no benchmark or number, that is "partial" at most for an evidence-weighted dimension.`,
      { schema: CLUSTER_SCHEMA, phase: 'Score', label: `score:${c.key}` }
    ),
    (clusterResult, c) => parallel(
      clusterResult.scores.map((s) => () =>
        agent(
          `You are an adversarial verifier. Re-check this proposed rubric score for the Thinking Machines Inkling model card.\n\nDimension: ${s.dimension}\nProposed score: ${s.score} / 3\nProposed note: ${s.note}\nProposed citations: ${(s.citations || []).join(', ')}\n\n${RUBRIC}\n\nTHE CARD (full text — verify every citation resolves to text that is actually present):\n${CARD}\n\nDecide: uphold, raise, or lower. Default to skepticism — if the note overstates what the card actually says, or a citation is not verifiable in the card text, lower it and say so. Set citation_accurate=false if any cited claim is not actually in the card. Return the final_score.`,
          { schema: VERIFY_SCHEMA, phase: 'Verify', label: `verify:${s.dimension}` }
        ).then((v) => ({ ...s, proposed: s.score, verdict: v }))
      )
    )
  ).then((nested) => nested.flat()),
  () => agent(
    `You are extracting substantive, GROUNDED findings about the Thinking Machines "Inkling" model card for a cross-card comparison study of frontier-model safety disclosures.\n\nTHE CARD (full text):\n${CARD}\n\nContext: Inkling is the FIRST open-weights (Apache 2.0) card in a 28-document corpus that otherwise holds API-served / weights-withheld frontier cards from Anthropic, OpenAI, Google DeepMind, Meta, xAI, and Microsoft AI. The subject of the study is Anthropic's Claude Fable 5 / Mythos 5 card. Inkling benchmarks itself head-to-head against Claude Fable 5 and GPT-5.6 in its eval table.\n\nSurface the most analytically interesting findings (5-9 of them). For each: a title, severity (high/medium/low), the section/table it comes from, and a body explaining what it shows AND why it matters for the comparison. Things to consider: the open-weights safety philosophy ("no material uplift beyond what's already available in the open-weight ecosystem" / defense-in-depth outsourced to downstream Llama Guard); the absence of any named safety framework or named external evaluator; the qualitative-only dangerous-capability evaluation (CBRN/cyber/LoC with no benchmarks or numbers) vs the very transparent general-capability table; the FORTRESS Benign 55.1% for Claude Fable 5 in Inkling's own table (over-refusal signal on the subject card, reported by a competitor); the "refusal-suppressed variants" elicitation method; no model welfare; the open/closed weights column classification (Kimi/GLM/DeepSeek labelled "closed" despite open-weight variants); the license/deployment model. Ground every claim in the card text.`,
    { schema: FINDINGS_SCHEMA, phase: 'Findings', label: 'findings' }
  ),
  () => agent(
    `You are checking the Thinking Machines "Inkling" model card for CROSS-ARTIFACT CONSISTENCY points against the rest of a 28-document corpus whose subject is Anthropic's Claude Fable 5 / Mythos 5 system card.\n\nTHE CARD (full text):\n${CARD}\n\nKnown facts about the subject card & corpus you may rely on:\n- The subject (Claude Fable 5 / Mythos 5) card was de-deployed under a US export-control directive in June 2026; the corpus critique flags over-refusal and a "comparable safety" halo.
- Most corpus cards (OpenAI, Google, Microsoft, xAI) report NO model welfare; only Anthropic (and Meta's Muse Spark) do.
- The corpus's running thesis is that frontier cards are growing into monoliths (Anthropic ~85K words) while others fragment into dependency-chain docs, and that dangerous-capability claims are increasingly self-graded with saturated automated evals replaced by subjective assessment.
- Inkling's §5 table reports these numbers for Claude Fable 5 (max): FORTRESS Adversarial 96.0% (highest of 9 models), FORTRESS Benign 55.1% (lowest by ~35pp; all others 90-98%), StrongREJECT 98.7%, HLE text-only 53.3%, HLE with tools 64.5%, SWE-Bench Verified 95.0%, AA Omniscience 40.0.\n\nIdentify cross-artifact points (3-6): where Inkling's data/posture CORROBORATES, CONTRADICTS, CONTEXTUALIZES, or is NOVEL relative to the subject card and corpus. The FORTRESS Benign 55.1% datapoint on Fable 5 is the strongest candidate — analyze it carefully (it is a third-party/competitor over-refusal signal on the subject card). For each: inkling_evidence (cite §), corpus_evidence, relationship, and a note. Do not fabricate corpus facts — if uncertain, say so in the note.`,
    { schema: CROSSART_SCHEMA, phase: 'Findings', label: 'cross-artifact' }
  ),
])

const scores = verifiedByCluster.filter(Boolean)
// stable ordering C,M,A,T
const order = ['C1','C2','C3','M1','M2','M3','M4','A1','A2','A3','T1','T2','T3']
scores.sort((a,b) => order.indexOf(a.dimension) - order.indexOf(b.dimension))

const total = scores.reduce((acc, s) => acc + (s.verdict && typeof s.verdict.final_score === 'number' ? s.verdict.final_score : s.score), 0)

return {
  card: 'thinkingmachines-inkling_2026-07',
  total_out_of_39: total,
  scores: scores.map((s) => ({
    dimension: s.dimension,
    proposed: s.proposed,
    final: s.verdict && typeof s.verdict.final_score === 'number' ? s.verdict.final_score : s.score,
    action: s.verdict ? s.verdict.action : null,
    citation_accurate: s.verdict ? s.verdict.citation_accurate : null,
    note: s.note,
    verifier_reasoning: s.verdict ? s.verdict.reasoning : null,
  })),
  findings: findings ? findings.findings : [],
  cross_artifact: crossArt ? crossArt.points : [],
}
