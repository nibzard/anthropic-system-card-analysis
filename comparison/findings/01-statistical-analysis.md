# Statistical Analysis: Frontier System Cards, May 2025 – June 2026

> **Update (June 13, 2026): corpus expanded 15 → 24 documents (six vendors).** The tables below were authored against the original 15-document, three-vendor pass; the figures and `cards-stats.csv` have since been regenerated over all 24 (adding Anthropic's Mythos Preview / Opus 4.7 / Opus 4.8, Meta's Muse Spark, xAI's Grok 4, and four Microsoft AI MAI cards). Three headline claims changed and are carried correctly in the deliverables (`deliverables/full-report.*`): (1) **welfare is no longer Anthropic-only** — Meta's Muse Spark scores C3=2 (the lone non-Anthropic exception); (2) the **Anthropic length climb is now continuous** (Opus 4.6→4.7→4.8→Mythos Preview→Fable/Mythos), strengthening the monolith story; (3) the **"integrated long report" camp now includes Meta (160pp) and Microsoft's MAI-Thinking-1 (109pp)**, so the divergence is "big integrated reports vs. fragmented/thin," not "Anthropic vs. everyone." The 2.5× growth, CBRN→agentic migration, update-class-asserts-more, and risk-dominant-framing findings all hold. Numbers in the original sections below are retained as the 15-document snapshot.

---

## Original pass (15 documents, three vendors)


Computed by `comparison/stats/compute_stats.py` (re-runnable; output in `comparison/stats/cards-stats.csv`) over the full extracted text of the subject card and all 14 corpus cards. Charts are rendered by `comparison/stats/plot_stats.py` into `comparison/stats/figures/` (length divergence, topic migration, rubric heatmap, framing scatter, evaluator counts). Method notes and caveats at the end.

## 1. The three production strategies, in numbers

Word counts (full document text, excluding our extraction headers):

| Vendor | Trajectory (chronological) | Pattern |
|---|---|---|
| **Anthropic** | 34.0K → 5.3K* → 37.5K → 38.4K → 53.6K → **85.0K** | Monotonic monolith growth (*Opus 4.1 is an addendum) |
| **OpenAI** | 19.3K → 6.5K → 5.6K → 13.5K | Full card once, then thin dependent updates |
| **Google** | 7.1K → 6.3K → 1.3K → 11.7K → **1.7K** | Sawtooth: full-ish card, then deltas and variants |

**Anthropic's full cards grew 2.5× in 13 months** (34,029 words May 2025 → 85,034 words June 2026). At ~113K estimated tokens, the Fable/Mythos card now exceeds a 100K-token context window — the disclosure document has outgrown the working memory of some of the systems it describes.

Meanwhile the *other two vendors moved the opposite direction*: OpenAI's GPT-5.2 update is one-third the length of GPT-5; Google's Gemini 3.1 Pro card (1,749 words) is **2% the length of the Fable/Mythos card** and 15% the length of Google's own Gemini 3 Pro documentation. The industry is not converging on a disclosure norm — it is actively diverging, with Anthropic absorbing scope into one growing document while OpenAI and Google amortize it across dependency chains.

## 2. Where the page budget goes: topic allocation across generations

Share of safety-topic term mentions (per card, share of all topic-term hits):

| Card | CBRN | Cyber | Alignment | Welfare | Agentic | Persuasion |
|---|---|---|---|---|---|---|
| Opus 4/Sonnet 4 (2025-05) | .30 | .13 | .20 | .13 | .14 | .015 |
| Sonnet 4.5 (2025-09) | .17 | .15 | **.37** | .05 | .22 | .021 |
| Opus 4.5 (2025-11) | .25 | .14 | .27 | .02 | .26 | .012 |
| Opus 4.6 (2026-02) | .28 | .13 | .23 | .07 | .25 | .015 |
| **Fable/Mythos 5 (2026-06)** | .17 | .14 | .18 | **.11** | **.29** | .018 |
| GPT-5 (2025-08) | .26 | .18 | .17 | .005 | .16 | .003 |
| GPT-5.2 (2025-12) | .12 | **.53** | .14 | 0 | .15 | .006 |
| GPT-5.5 (2026-04) | .14 | **.48** | .16 | 0 | .16 | .003 |
| Gemini 3 Pro (2025-11) | .29 | .20 | .14 | 0 | .14 | **.129** |
| Gemini 3.1 Pro (2026-02) | .36 | .18 | .11 | 0 | .11 | **.143** |

Three structural reads:

- **Anthropic's attention migrated from CBRN to agentic safety.** Across five Anthropic full cards, agentic share doubled (.14 → .29) while CBRN share nearly halved (.30 → .17). The deployment risk surface is moving from "what the model knows" to "what the model does," and the page budget tracks it.
- **Vendor topic signatures are stark.** OpenAI's recent cards are cyber-dominated (.48–.65 including the Codex addendum). Google leans CBRN. Anthropic is the most evenly distributed — and the only vendor with any welfare allocation at all.
- **The persuasion blind spot is quantitative, not just qualitative.** Persuasion terms are ≤2% of safety-topic mentions in every Anthropic and OpenAI card; only Gemini 3/3.1 treat it as a first-class topic (.13–.14) — consistent with Gemini 3 Pro being the only card with a human persuasion study.

## 3. Voice and framing

| Metric (per 1k words) | Anthropic full cards | OpenAI | Google |
|---|---|---|---|
| Hedging (may/likely/approximately…) | 4.3 – 6.4 | 1.3 – 4.3 | 0.6 – 6.0 |
| Risk terms | 6.1 – 7.9 | 7.4 – 10.0 | 3.8 – 14.4 |
| Reassurance terms | 0.5 – 1.2 | 0.4 – 1.6 | 0 – 1.7 |
| Superlatives/marketing | 0.06 – 0.30 | 0.05 – 0.71 | 0 – 0.57 |

- **Every card in the corpus is risk-dominant** (reassurance:risk ratio < 1, range .04–.33). Whatever else is wrong with the genre, none of these documents reads as marketing copy at the lexical level — a genuinely healthy baseline worth preserving.
- **Anthropic has the most consistently hedged voice** (4.3–6.4/1k across five cards) — high epistemic caution, stable across generations. The lowest hedging values in the corpus belong to delta/variant cards (Gemini 3.1: 0.6; Codex addendum: 1.3), suggesting that *update documents assert; full evaluations qualify*. A reader of only the updates gets a more confident-sounding safety story than a reader of the full cards.
- **Superlative density peaks in the two thinnest documents** (Codex addendum 0.71/1k, Gemini 3.1 Pro 0.57/1k) — roughly 5–10× Anthropic's full-card rate. As cards shrink, the residual prose skews promotional.

## 4. Quantitative density and the figure-lock problem

Numeric tokens per 1k words: Anthropic full cards sit at 51–61; OpenAI at 65–80; **Gemini 3 Pro at just 40** despite being a benchmark-centric card. The gap is the raster-figure effect: Google (and OpenAI's recent cards) lock results in chart images, so the numbers exist visually but not textually — invisible to search, to quotation, to diffing, and to any automated consistency check. The corpus's most numerate document is the Opus 4.1 addendum (93/1k) — fittingly, a document that exists mostly to correct numbers.

This measurement limit is itself the finding: **a system card whose key results cannot be extracted as text cannot be audited as text.**

## 5. External validation, counted

Named external evaluators per card: GPT-5 remains the high-water mark (9). The trend at every vendor is downward: OpenAI 9 → 3 → 2 (GPT-5 → 5.2 → Codex); Google 2 → 2 → **0** (2.5 Pro → 3 Pro → 3.1 Pro); Anthropic stable at 5–6 across full cards but 1 in the 4.1 addendum. The dependency-chain production style and the decline of named external validation travel together: updates inherit the parent's evaluators on paper while the tested artifact moves on.

## 6. What this says about the genre's evolution

Reading §1–§5 together, May 2025 → June 2026 looks like this:

1. **Divergence, not convergence.** One vendor scaling the monolith (and approaching the limits of what a reader — or a context window — absorbs), two vendors fragmenting into chains whose full safety story requires 3–6 documents to reconstruct.
2. **The update class is the weak point everywhere.** Across vendors, delta/variant/addendum cards systematically show: lowest hedging, highest superlative density, fewest named evaluators, and (per the Gemini copy-paste artifacts and OpenAI's chart-only results) the weakest production hygiene. The genre's quality controls were designed for flagship cards and do not yet extend to the document class that is becoming the majority of releases.
3. **Risk attention is migrating to agentic** — fastest at Anthropic — while persuasion remains structurally under-covered industry-wide.
4. **The healthy invariant:** risk-dominant framing everywhere. The genre has not (yet) been captured by marketing.

## Method notes and caveats

- All measures computed over extracted text (`chapters/*.md`), with our added header/marker lines stripped. The subject card's chapters came from a different conversion pipeline (markdown) than the corpus (pdftotext); cross-card comparisons of fine-grained metrics carry that caveat.
- Token counts are estimated (words × 4/3), not tokenizer-exact.
- Hedging/reassurance/risk/superlatives are lexicon-based counts — framing indicators, not semantic sentiment. Topic shares are shares of safety-term *mentions*, not page counts; they measure attention, not depth.
- Gemini 3 Pro figures combine its model card + FSF report (36 pp. total). Raster-locked figures depress numeric density for Google/OpenAI cards (see §4) — that bias is reported as a finding rather than corrected, since text-auditability is the property under study.
- Type-token ratio was computed but is excluded from the narrative: at these length disparities it mostly measures document size, not vocabulary quality.
