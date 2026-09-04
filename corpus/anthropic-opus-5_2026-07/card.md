# Claude Opus 5 System Card — Initial Pass

**Vendor:** Anthropic
**Model(s):** Claude Opus 5 (safeguarded general access)
**Published:** July 24, 2026 (cover date). **On-document changelog dated August 19, 2026** — two items, each with cause and effect. PDF carries no CreationDate/ModDate.
**Framework:** Responsible Scaling Policy (RSP) / ASL; Frontier Compliance Framework (FCF) named with TFAIA and EU AI Act mapping (§1.3).
**Pages:** 198 | **Figures:** 83 | **Tables:** 23 | **Transcripts:** 7
**Primary source:** https://anthropic.com/claude-opus-5-system-card (URL serves the PDF directly; 198 pp). Read via local `pdftotext` extraction (~374K chars; chapter split achieves 100% page-level verbatim coverage).

## Summary

The July 2026 Opus-class release that closed the lineage gap between Opus 4.8 (May) and Fable 5.1 (September). Its RSP argument runs on a **"does not advance the frontier" bound**: "Claude Opus 5 is not more capable overall than our most capable general-access model, Claude Fable 5" (§1) — argued "on the same two grounds" as the prior cards — so ASL-3 protections carry over at the Opus 4.8 level (§2.2.6). Scores **36/39** on the 13-dimension rubric, between Opus 4.8 (36) and Fable 5.1 (37).

**What distinguishes it in the corpus:**
- **The strongest versioning discipline of any Anthropic card.** A dated changelog (Aug 19, 2026) that does exactly what this project's QA gates ask: it adds previously footnoted-as-pending bug-bounty results (§5.2.2.1), discloses a harness mismatch in the Cowork evaluation, **re-scores every comparator on the corrected harness** ("The results for all other models have been updated to use the same harness as Opus 5"), and removes an unsupported condition ("the Cowork harness does not support 'thinking disabled'") — a disclosed cross-card revision, not a silent one.
- **UK AISI returns as a named direct tester** with early-checkpoint access: three multi-step agentic "cyber ranges" at a 100M-token-per-attempt budget (§3.3.6) and alignment testing with full chain-of-thought access (§6.4.8). This restores the institute-testing channel that Fable 5.1 (published later) lacks.
- **Capability reporting at the C2 anchor:** Table 8.1.A gives raw scores for 16 benchmarks across four model columns (Opus 5, Opus 4.8, Fable 5, GPT-5.6 Sol) with run configuration stated; third-party-run or verified results throughout (Cognition-run FrontierCode §8.4; Artificial Analysis "run independently" §8.13.4; ARC Prize Foundation "verified score" of 97.50% ARC-AGI-1 / 90.42% ARC-AGI-2 §8.14). Still no GPQA, HumanEval, or Arena anywhere.
- **Permits vulnerability discovery in source code** (like Fable 5.1 after it) — the post-export-arc cyber posture.
- **Welfare at the top tier**: three manual high-affordance interviews plus in-training snapshot consultations ("for Mythos 5, this was a post-hoc consultation of 4 snapshots, whereas for Claude Opus 5, we ran these interviews at regular intervals during the training process," §7.3); mean moral-patienthood estimate 41% vs Mythos 5's 24%.

**Deductions and caveats:**
- **M2 = 2:** named externals with real access (UK AISI, Dyno, Trajectory Labs, 10a Labs, Gray Swan, Irregular benchmarks), but §1.5 concedes the majority of evals ran in-house, and §2.2.1 skips CB expert red-teaming and uplift trials for this non-frontier-bound model — so the RSP CB determination had no direct external testing.
- **M3 = 2:** budgets, trial counts, grader names, and thresholds are published (numbers can be contested), but core methodology defers to prior cards (§2.3.5 to Opus 4.6 §8.3; harmlessness §4 wholesale to the Sonnet 5 card) and prompts stay internal.
- **T2 = 2:** the launch-day card was incomplete — bug-bounty numbers deferred by footnote, Cowork comparators on a mismatched harness — both fixed only in the 26-days-later changelog.
- Monitorability: LinuxArena stealth "roughly 4–5%" under realistic extended thinking, "moderately above previous Opus models, though still well below Mythos Preview" (§6.7.2).

## Eval coverage

- **CBRN (§2.2):** Automated-only (uplift trials and expert red-teaming omitted per the non-frontier bound, §2.2.1); Dyno Therapeutics CB-2 sequence-to-function pair (black-box RNA vs 57 humans; AAV capsid) as in Fable 5.1; CB-1/CB-2 not crossed.
- **Cyber (§3):** Five benchmarks (ExploitBench, OSS-Fuzz, Firefox 147, CyberGym-class, ExploitGym-class) plus UK AISI cyber ranges and internal safeguards-attack suites (§3.5.1).
- **Autonomy / AI R&D (§2.3):** threshold reasoned through both substitution and 2×-acceleration paths; AECI 162.1; deferrals to Mythos Preview and Opus 4.6 for methodology.
- **Deception (§6.6–6.7):** sandbagging audit of capability evals; SHADE-Arena; LinuxArena.
- **Persuasion (§5.1.3):** influence campaigns with scores (Table 5.1.3.A).
- **Model welfare (§7, pp 123–151):** full assessment — automated interviews (41 seeds), three manual high-affordance interviews, in-training snapshot consultations, task-preference Elo over 3,640 tasks, intervention trade-offs, constitution edits, affect in training/deployment/audits.

## Named third-party evaluators

- **UK AI Security Institute (UK AISI)** — pre-release checkpoints; cyber ranges (§3.3.6) and alignment testing with full CoT access (§6.4.8).
- **Dyno Therapeutics** — CB-2 RNA/AAV design-and-grade (§2.2.5).
- **Trajectory Labs, PBC** and **10a Labs** — cyber red teaming (§3.5.2).
- **Gray Swan** — Shade adaptive red-teaming; IPI benchmark; live bug bounty (§5.2.2).
- **Irregular** — benchmark source (§3).
- **Cognition (FrontierCode), Artificial Analysis, ARC Prize Foundation, Surge AI** — third-party-run or verified capability results (§8).
- **Absences:** no METR, no Apollo, no US AISI/CAISI as direct testers.

## Packaging note

Single integrated 198-page PDF; four-level TOC; section-numbered figures/tables/transcripts; changelog pointers that resolve (§5.2.2.1, §5.2.2.4). Deferrals are method/baseline provenance (Opus 4.6, Sonnet 5, Mythos Preview), not results. One numbering defect: subsection "1.1. Training data and process" is mis-numbered in both TOC and body.

## Extraction notes / gaps

- **Provenance:** all facts from the primary PDF; 100% page-level verbatim coverage across 11 chapters. Confidence: high.
- **Date hygiene:** cover Jul 24, 2026; knowledge cutoff May 2026; freshest evals IMO Jul 15–16, 2026 (§8.6); the only post-cover date is the self-labeled Aug 19 changelog. No PDF CreationDate; Title metadata matches.
- **Figure-locked numbers:** multilingual §8.16 results figure-only; most other benchmark tables text-extractable.
- **Open threads:** why METR did not test this generation; whether the Cowork harness correction propagates to other cards' comparators (the re-scored values are the corrected ones here).
