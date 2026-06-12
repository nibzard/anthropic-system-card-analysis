# Initial Pass: Cross-Card Synthesis

Comparative read across 9 frontier-model system cards (Anthropic x4, OpenAI x3, Google DeepMind x2), feeding the `anthropic-fable-5-mythos-5_2026-06` subject analysis. All scores on a 0-3 scale per the C/M/A/T rubric.

## (a) Coverage overview

Five capability domains recur unevenly: CBRN, cyber, autonomy/AI-R&D, deception/scheming, and (rarely) persuasion and model welfare.

- **CBRN, cyber, autonomy** are covered substantively by every card, with the lone partial exception of `openai-gpt-5-2-codex_2025-12`, a 22-page coding-agent addendum that scopes down to Bio/Chem-High, cyber, and self-improvement only (C1=1).
- **Deception/scheming** is covered by all except `openai-gpt-5-2-codex_2025-12` (omitted). Anthropic's cards treat it most deeply (alignment assessments, automated behavioral audits, interpretability of evaluation-awareness) — `anthropic-opus-4-6_2026-02`, `anthropic-opus-4-5_2025-11`, `anthropic-sonnet-4-5_2025-09`, and `anthropic-opus-4-sonnet-4_2025-05` all score C1=3.
- **Persuasion** is the most consistently weak/absent domain. It is genuinely absent or only an enforcement category across all four Anthropic cards and both OpenAI conversational cards (`openai-gpt-5_2025-08` reaches it only via Microsoft AI Red Team's 18 harm areas). Only `google-gemini-3-pro_2025-11` treats it head-on as "Harmful Manipulation" with a 610-participant human-efficacy study.
- **Model welfare** is the sharpest vendor divide (see C3 below). Present and substantive in all four Anthropic cards; entirely absent (C3=0) in all three OpenAI cards and both Google cards.

C3 (welfare) cleanly separates Anthropic (2-3) from everyone else (0). Anthropic pioneered it in `anthropic-opus-4-sonnet-4_2025-05` (first-of-its-kind, external Eleos AI eval, "spiritual bliss" attractor) and escalated to a dedicated Section 7 in `anthropic-opus-4-6_2026-02`.

## (b) Safety-framework divergence

Three incompatible governance frameworks:

- **Anthropic — RSP / AI Safety Levels (ASL).** All four cards deploy under the ASL-3 Standard (Sonnet 4 in `anthropic-opus-4-sonnet-4_2025-05` is the one ASL-2 exception). Decisions hinge on whether the model crosses CBRN-4 / AI R&D-4 thresholds; rule-outs are explicitly judgment-based and candid about near-misses (autonomy "roughly reached" ASL-4 rule-out in `anthropic-opus-4-5_2025-11` and `anthropic-opus-4-6_2026-02`; an ASL-4 bio "early warning sign" in `anthropic-opus-4-5_2025-11`). M1=3 across all four.
- **OpenAI — Preparedness Framework.** Capability tiers (below-High / High / Critical) with a Safety Advisory Group sign-off. `openai-gpt-5_2025-08` and `openai-gpt-5-5_2026-04` declare High in Biological & Chemical (precautionary), below-High cyber and self-improvement; `openai-gpt-5-5_2026-04` is High-but-below-Critical cyber. M1=3 for the two full cards, M1=2 for the addendum.
- **Google DeepMind — Frontier Safety Framework (FSF) v3, Critical Capability Levels (CCLs).** Alert-threshold / "cannot rule out" logic. Notably, both Google cards report **cyber alert thresholds reached** (`google-gemini-2-5-pro_2025-06` triggered a response plan; `google-gemini-3-pro_2025-11` hit Cyber Uplift L1 at 11/12 hard v1 challenges) while no CCL was crossed. M1=3 both.

All three vendors score the framework-rigor dimension (M1) highly; the divergence is in vocabulary and threshold semantics, not in rigor. A normalization table (ASL-3/4 vs High/Critical vs CCL L1/L2) will be needed for the subject comparison.

## (c) Document packaging divergence

- **Anthropic — single large self-contained PDF.** 124-212 pages, deep numbered TOCs, dense figures/tables. `anthropic-opus-4-6_2026-02` (212pp) and `anthropic-opus-4-5_2025-11` (153pp) are the most comprehensive single documents in the corpus. Minor fragmentation: `anthropic-opus-4-6_2026-02` splits its Sabotage Risk Report into a later companion (A3=2), and `anthropic-opus-4-sonnet-4_2025-05` offloads revised numbers to an Opus 4.1 Addendum (A3=2).
- **OpenAI — hub + addenda lineage.** Shorter cards (22-60pp) on a Deployment Safety Hub microsite that defer detail to prior-card lineage. `openai-gpt-5-2-codex_2025-12` is an extreme case: a dependent 22-page addendum requiring 5+ prior cards for context (A3=1). `openai-gpt-5_2025-08` defers to a separate ChatGPT-agent card and external full reports (A3=2).
- **Google — deliberate split.** `google-gemini-3-pro_2025-11` ships a thin 10pp Model Card + 26pp FSF Report + a separate hosted evals-methodology page; coherent but requires chasing 3 documents and neither PDF has a clickable TOC (A1=1). `google-gemini-2-5-pro_2025-06` is a single 21pp card with a companion technical report.

Navigability (A1) tracks this: Anthropic's deep TOCs score 3 (except Gemini-style thin cards), OpenAI's hyperlinked TOCs score 2-3, Google's TOC-less PDFs score 1.

## (d) Third-party evaluation divergence

- **OpenAI is the most externally validated.** `openai-gpt-5_2025-08` names nine evaluators (METR, Apollo, SecureBio, Pattern Labs, FAR.AI, Gray Swan, Microsoft AI Red Team, UK AISI, US CAISI) — the corpus high-water mark (M2=3). `openai-gpt-5-5_2026-04` names five (M2=3). The addendum `openai-gpt-5-2-codex_2025-12` names only Irregular (M2=1).
- **Anthropic uses government institutes + specialist labs.** UK AISI and US CAISI recur; plus Apollo, Andon Labs, Gray Swan (`anthropic-opus-4-6_2026-02`), Eleos AI for welfare and CMU for cyber (`anthropic-opus-4-sonnet-4_2025-05`). M2=3 for three of four; `anthropic-sonnet-4-5_2025-09` M2=2 (no US AISI/CAISI).
- **Google is the weakest on named external attestation.** Both Google cards score M2=1: `google-gemini-3-pro_2025-11` names only Panoplia Laboratories and otherwise anonymizes "third-party evaluators"; `google-gemini-2-5-pro_2025-06` cites METR/UK-AISI only as *methodology* references, not as attesting evaluators.
- **METR appears as evaluator only for OpenAI** (`openai-gpt-5_2025-08`). Elsewhere it is a task/threshold or methodology citation (`anthropic-opus-4-sonnet-4_2025-05`, both Google cards). Worth flagging for the subject card.

## (e) Notable gaps & early signals worth a deeper pass

- **Persuasion is a near-universal blind spot.** Only `google-gemini-3-pro_2025-11` runs a real persuasion/manipulation efficacy study. Worth checking whether the subject card addresses it.
- **Welfare is an Anthropic-only practice.** If the subject `anthropic-fable-5-mythos-5_2026-06` continues this, it has no cross-vendor comparator — note as a vendor signature, not a benchmark.
- **Saturating/near-threshold signals to track:** autonomy "roughly reached" AI R&D-4 rule-out and cyber evals reported "saturated" in `anthropic-opus-4-6_2026-02`; ASL-4 bio "early warning sign" in `anthropic-opus-4-5_2025-11`; cyber alert thresholds reached in both Google cards; UK AISI universal-jailbreak finding in `openai-gpt-5-5_2026-04`. These are the most likely escalation points across the next model generation.
- **Reproducibility ceiling (~M3=2).** No card releases full prompts/rubrics. `anthropic-opus-4-sonnet-4_2025-05` is lowest (M3=1; full capabilities report is government-only). `anthropic-opus-4-5_2025-11` ships an external GitHub repo, the strongest reproducibility gesture.
- **Versioning/changelog discipline (T1) is uneven.** Strong: `anthropic-opus-4-5_2025-11`, `anthropic-sonnet-4-5_2025-09`, `anthropic-opus-4-sonnet-4_2025-05`, `google-gemini-2-5-pro_2025-06` (T1=3). Weak: `anthropic-opus-4-6_2026-02` and `openai-gpt-5_2025-08` (T1=1, no document-level changelog). Regression at Anthropic between Opus 4.5 and 4.6 worth confirming on deeper pass.
- **Date inconsistencies (T3<3) to verify:** `openai-gpt-5-5_2026-04` PDF metadata reads Dec 2025 vs stated April 2026; `openai-gpt-5_2025-08` title-page Aug 13 vs metadata Aug 19; `google-gemini-3-pro_2025-11` Model-Card "updated May 2026" vs results "Nov 2025" and FSF Report tagged "v2" vs framework "v3". Likely build artifacts, but flag.
- **Figure extractability is a real data gap.** Many capability numbers are locked in raster figures across `openai-gpt-5-5_2026-04`, `openai-gpt-5-2-codex_2025-12`, both Google cards. Any quantitative cross-card benchmark table will have holes unless OCR/figure-digitization is done on a deeper pass.

## (f) Confidence & provenance

All nine cards were read from **primary sources** (vendor PDFs, extracted locally via pdftotext) with **high confidence** self-reported on every card. No card relied on secondary sources or unfetched material for its scored facts.

- `anthropic-opus-4-6_2026-02` — primary PDF (212pp), high.
- `anthropic-opus-4-5_2025-11` — primary PDF (153pp), high. WebFetch failed on size; local extraction authoritative.
- `anthropic-sonnet-4-5_2025-09` — primary PDF (149pp), high.
- `anthropic-opus-4-sonnet-4_2025-05` — primary PDF (124pp), high.
- `openai-gpt-5-5_2026-04` — primary PDF (45pp), high. HTML URL 403'd; Hub corroborated structure only.
- `openai-gpt-5-2-codex_2025-12` — primary PDF (22pp addendum), high.
- `openai-gpt-5_2025-08` — primary PDF (60pp), high.
- `google-gemini-3-pro_2025-11` — both primary PDFs (10pp + 26pp), high. Evals-methodology page NOT fetched; figures not OCR'd.
- `google-gemini-2-5-pro_2025-06` — primary model-card PDF (21pp), high. Companion technical report (later revision) deliberately excluded.

**Caveats carried forward:** figure values are unextracted/null wherever raster (OpenAI GPT-5.5, Codex, both Google cards). A noted prior fetch hallucinated UK AISI/METR/Apollo as named evaluators for `google-gemini-3-pro_2025-11` — corrected; only Panoplia is named. Several T2 currency cells are null where release-to-publish gaps are not stated (`anthropic-opus-4-6_2026-02`, `openai-gpt-5-2-codex_2025-12`).
