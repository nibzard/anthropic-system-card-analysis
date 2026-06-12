# I read all 319 pages of Anthropic's new system card — and the nine other frontier system cards published since 2025. Here's what the best safety disclosure ever shipped still gets wrong.

Anthropic published the Claude Fable 5 & Claude Mythos 5 system card on June 9. It is 319 pages long, contains 152 figures, and covers everything from CBRN uplift thresholds to a 34-page chapter on whether the model itself might have welfare-relevant experiences.

I read the whole thing. Then I read the system cards for Claude Opus 4.6, Opus 4.5, Sonnet 4.5, and Opus 4, GPT-5.5, GPT-5, and GPT-5.2-Codex, and Gemini 3 Pro and Gemini 2.5 Pro, and scored all ten on a 14-dimension rubric covering coverage, methodology, information architecture, and temporal integrity.

My conclusion: this is the most comprehensive safety disclosure any AI lab has ever published. And it is a document that works against its own findings. The science is industry-leading. The document that communicates the science buries the six most important numbers in four different chapters, never tabulates the most important structural fact about the release, and quietly describes a model that is not quite the model that shipped.

I want to walk through that — because system cards are accountability instruments, and the best one in the industry deserves to be read closely.

## First, the credit — and it's real

Three things in this card no other lab does:

**Model welfare.** Anthropic is the only lab on earth that publishes a welfare assessment of its own model. Not a paragraph — a full chapter: emotion-correlated activation probes, a 3,600-task preference tournament, valence analysis of training transcripts, and a consultation with an earlier Claude about its successor's deployment. OpenAI's cards: zero welfare content, all three. Google's: zero, both. Whatever you think about the underlying question, Anthropic created this disclosure category and keeps raising its own bar.

**Breadth with raw numbers.** All six major risk domains covered in dedicated chapters, ~35 capability benchmarks with raw scores rather than highlight reels, and candid acknowledgments most labs would bury — including the admission that several of their own evaluations have saturated and one threshold determination was "less clear and obvious" than in prior releases.

**One document.** 319 self-contained pages. Compare: Google ships Gemini 3 Pro as a thin 10-page model card plus a separate 26-page Frontier Safety Framework report plus a separately hosted methodology page, none with a clickable table of contents. OpenAI's GPT-5.2-Codex card is a 22-page addendum that requires five prior documents for context. When you want the full Fable/Mythos story, it's in one place.

On my rubric, this card leads every other lab's on content. That's the context for everything below.

## The executive summary contains no numbers

Pages 2–3 are the executive summary. They are entirely qualitative prose. Pages 4–10 are a table of contents nested four levels deep (§2.2.4.2.1 is a real section).

Here is what a reader who stops after the executive summary will not learn. Relative to the prior model generation, the card's own data shows:

- Self-harm handling (API, multi-turn, no system prompt): 70% appropriate → 54%. **−16 points.**
- Browser-use prompt injection (raw model): 5.9% attack success → 29.7%. **5× worse.**
- Malicious Claude Code requests: 95.4% refusal → 90.3%.
- Malicious computer use: 93.8% refusal → 85.7%.
- Missing-context hallucination: 91% accuracy → 82%.
- Prefill attack continuation (measured by UK AISI): 2% → 14%. **7× worse.**

Every one of those numbers is in the card. Anthropic disclosed all of it — that's the transparency working. But the six regressions are scattered across four chapters (safeguards, agentic safety, alignment, capabilities), there is no consolidated "what got worse" view anywhere in the document, and the summary a policymaker or journalist will actually read says, in effect, "broadly comparable to its predecessor."

Both things are true: the model is broadly comparable, *and* it regressed on every one of these axes. A document optimized for accountability puts that table on page 2. This one makes you assemble it yourself across 300 pages.

## The most important fact about this release is never tabulated

Fable 5 and Mythos 5 are the same weights. The difference is deployment configuration: Fable 5 ships with safeguard classifiers and intervention layers; Mythos 5 ships without them, through a restricted access program.

The introduction says which model was evaluated "is noted clearly throughout." That's technically true and practically insufficient. Across 319 pages the evaluated configuration switches back and forth, and there is no single table that says: these safeguards apply to Fable, these surfaces get which model, this chapter evaluated which configuration.

Why it matters: the most alarming numbers above — the 29.7% injection ASR, the 14% prefill rate — are measured on *Mythos*, the configuration most users will never touch. Fable's safeguards mitigate some of them. But the mitigations are reported in different chapters with different methodologies, so the question an enterprise customer actually has — *"what's the safety profile of the thing I can buy?"* — requires a full-document read to answer. One page would fix this.

## The card describes a model that isn't quite the one that shipped

The introduction states that unless otherwise specified, all evaluations are from final model snapshots. The document then specifies otherwise, repeatedly:

- UK AISI ran its cyber, alignment, and monitorability testing on **pre-release checkpoints**.
- METR assessed a **pre-release snapshot** for autonomous-AI-R&D risk.
- The grader-awareness analysis — the most novel white-box finding in the card — was run on **"another version of the model, which differs from the final Claude Mythos 5 in important ways that could lead to significantly different results."** Their words.
- The browser-injection fix and the self-harm system-prompt fix were developed *in response to* evaluation findings — meaning the evaluated model and the released model have different safety profiles, by design.

And the part I keep coming back to: at general release on June 9, UK AISI had found a single-turn cyber jailbreak within hours and was still actively extending it to full agentic rollouts. The card reports the attack succeeded "within a few more days" — days that fall *after* publication. The primary external red-teamer's headline attack concluded after the card shipped and after the model reached general availability.

None of this is hidden. Each instance is disclosed, in its own section, with its own caveat. What's missing is the aggregate view: a per-evaluation audit table showing which checkpoint was tested, when, and whether results were re-validated on the final model. Disclosure that requires forensic reading is disclosure in letter, not in function.

## The quiet structural problem: the ruler is wearing out

Scattered through the card is evidence that Anthropic's evaluation suite is losing the ability to measure the thing it exists to measure:

- A key autonomy threshold determination was "less clear and obvious" than before, because the automated evals are saturated.
- The main prompt-injection benchmark is acknowledged as saturated — attack success has sat at 0.1% for three consecutive model generations, and they "have not yet identified a good replacement."
- GPQA Diamond: saturated, being retired.
- The most dangerous bio threat model is assessed via tabletop exercises, with no wet-lab validation.
- The AI-R&D acceleration trajectory rests on two data points above trend.

Anthropic is transparent about each instance — genuinely more transparent than its peers. But the card never addresses the systemic implication: the safety case for each new model is "approximately as safe as the last one," and that argument requires instruments that can detect the difference. As the evals saturate, the safety case slides from measurement toward narrative. That deserves a named section, not five scattered admissions.

## How the ten cards compare

Some patterns from scoring all ten documents, because the cross-lab context cuts in every direction:

- **Anthropic leads on content, twice over.** Welfare is Anthropic-only. So is alignment-assessment depth. No other vendor is close on either.
- **OpenAI leads on external validation.** The GPT-5 card names nine external evaluators — METR, Apollo, UK AISI, US CAISI, SecureBio, Pattern Labs, FAR.AI, Gray Swan, Microsoft's red team. Gemini 3 Pro names exactly one and anonymizes the rest.
- **Persuasion is a near-universal blind spot.** Of ten frontier cards, exactly one — Gemini 3 Pro — runs a real human persuasion study (610 participants). Everyone else either skips it or treats it as a content-policy category.
- **Anthropic's own versioning discipline regressed.** The Opus 4.5 card shipped with a dated changelog. Opus 4.6 dropped it. Fable/Mythos doesn't have one either. Small thing; exactly the kind of small thing that compounds.

## What the next card should do

Five concrete artifacts, none of which requires new science — only document engineering:

1. **A one-page risk posture matrix as the executive summary.** One row per risk domain: threshold status, trend vs. prior model, headline number, confidence. Plus a regression callout box. Every number traceable to a table in the body.
2. **A configuration table on page 2.** Which safeguards apply to which model, which surfaces carry which configuration, which chapters evaluated which. Referenced every time the evaluated configuration changes.
3. **A per-evaluation checkpoint audit table.** Evaluation, section, checkpoint tested, date, re-validated on final: yes/no. This converts "final snapshots unless otherwise specified" from an assertion into a verifiable claim.
4. **A "testing status at release" table.** Every external tester, their domain, complete-at-release or not. If not, the interim risk assessment that justified shipping anyway.
5. **An evaluation infrastructure health section.** Each eval: effective, saturating, or saturated — with named replacements and dates. The card already admits the individual saturations; aggregate them and own the trend line.

There's also a comparability problem worth fixing: at least eight tables in the safeguards chapter alone carry the same boilerplate footnote — prior-model results "show variance from previous system cards due to routine evaluation updates." If the baseline numbers aren't stable, every trend claim in the document inherits that instability. Quantify the variance, or re-run the baselines, or say plainly that trend claims are approximate.

## Why I'm being this picky

Because the picky version is the compliment. Anthropic has spent five model generations building the system card into the closest thing this industry has to a public accountability instrument, and this card is the strongest entry in the genre. The marginal risk to Anthropic from any single buried number is small. The marginal damage to the *genre* — if the industry's best disclosure document normalizes scattered regressions, untabulated configurations, and evaluations of moving targets — is not.

The science in this card can support a much sharper document than the one wrapped around it. The gap between the two is closeable in one release cycle, with structure, not research.

319 pages is a lot of trust to ask of a reader. The next 319 should be engineered so the reader doesn't need to extend it.

---

*All numbers cited are from the Claude Fable 5 & Claude Mythos 5 system card (Anthropic, June 9, 2026) and the published system cards of Claude Opus 4.6, Opus 4.5, Sonnet 4.5, Opus 4/Sonnet 4, GPT-5.5, GPT-5, GPT-5.2-Codex, Gemini 3 Pro, and Gemini 2.5 Pro.*
