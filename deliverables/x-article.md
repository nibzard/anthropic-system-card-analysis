# I read all 319 pages of Anthropic's new system card — plus the twenty-eight other frontier safety documents published since 2025. The best safety disclosure ever shipped has a document problem, and it's one every team is about to have.

Anthropic published the Claude Fable 5 & Claude Mythos 5 system card on June 9. It is 319 pages long, carries 152 embedded charts and figures, and covers everything from CBRN uplift thresholds to a full chapter on whether the model itself might have welfare-relevant experiences.

I read the whole thing. Then I read every system card, addendum, and variant card seven labs have published since May 2025 — the full Anthropic lineage (Opus 4 through 4.8, Sonnet 4.5 through 5, Mythos Preview, the Opus 4.1 addendum); OpenAI's GPT-5, 5.2, 5.2-Codex, 5.5, and 5.6; Google's five Gemini cards; Meta's Muse Spark 1.0 and 1.1; xAI's Grok 4; Microsoft's new MAI cards; and Thinking Machines' Inkling — twenty-nine documents in all, scored on a 13-dimension rubric and run through a text-statistics pipeline.

Two conclusions. First: this is the most comprehensive safety disclosure any AI lab has ever published, and it leads the genre on content by a wide margin. Second: the document wrapped around that content has a specific, recognizable class of defects — and it's not a science problem or a candor problem. It's a *state management* problem. Every section is locally fine; the document is globally inconsistent. And that defect signature is about to show up in every organization that produces long technical documents, because it's exactly what you get from context-fragmented authoring — whether the fragments are forty humans on different teams or forty working sessions with an AI assistant.

This is worth walking through carefully, because system cards are accountability instruments, and the best one in the industry deserves to be read as closely as it was written.

## First, the credit — and it's real

Three things in this card no other lab does:

**Model welfare.** Anthropic is the only lab that treats the model's own welfare as standing practice — a full chapter, every card: emotion-correlated activation probes, a 3,600-task preference tournament, valence analysis of training transcripts, a consultation with an earlier Claude about its successor's deployment. In my whole 29-document set, exactly two non-Anthropic cards engage welfare — both Meta (Muse Spark 1.0 and 1.1), which run "Self-Description Interviews." OpenAI's five cards: zero. Google's five: zero. Anthropic created this disclosure category and is the only one treating it as a habit rather than a one-off — though the habit is now tiered: the frontier Opus 4.8 runs full welfare interviews, while the cheaper Sonnet 5 and Sonnet 4.6 carry a streamlined automated-only version (§7.1 / §4.7). And Meta is now genuinely close: Muse Spark 1.1 scores as high on welfare as Anthropic's best — though more cautious, reporting "low, non-zero credences" for consciousness where Anthropic finds "mildly positive" welfare.

**Breadth with raw numbers.** All six major risk domains in dedicated chapters, ~35 capability benchmarks with raw scores rather than highlight reels, and candid admissions most labs would bury — including that several of their own evaluations have saturated.

**One document.** 319 self-contained pages. Compare: Google ships Gemini 3 Pro as a thin 10-page model card plus a separate 26-page safety framework report plus a separately hosted methodology page. OpenAI's GPT-5.2-Codex card is a 22-page addendum that needs five prior documents for context. The full Fable/Mythos story is in one place.

On my rubric, this card beats every other lab's on content. That's the context for everything below — the science can support a much sharper document than the one it currently lives in.

## The reader's problem: the synthesis was left as an exercise

Pages 2–3 are the executive summary. They are entirely qualitative prose — not one number. Pages 4–10 are a table of contents nested four levels deep (§2.2.4.2.1 is a real section).

Meanwhile, the card's most decision-relevant findings — six measured safety regressions relative to the prior generation, ranging from a 16-point drop in multi-turn self-harm handling to a 5× increase in browser-use prompt injection success — are distributed across four different chapters. Every number is disclosed. That's the transparency working. But there is no consolidated "what changed" view anywhere in 319 pages: no regression table, no known-issues section, no cross-reference index. A reader who wants to know what got worse has to assemble that answer from chapters 4, 5, 6, and 8 personally.

Same story for the release's most important structural fact: Fable 5 and Mythos 5 share weights and differ in deployment configuration — Fable ships with safeguard layers, Mythos without them through a restricted program. Which configuration was evaluated "is noted clearly throughout," says the introduction. Locally true. But there is no single table mapping safeguards to configurations to surfaces to chapters, so the question an enterprise reader actually has — *what's the safety profile of the product I can buy?* — requires a full-document read.

The chapter structure mirrors Anthropic's org chart: RSP, Cyber, Safeguards, Agentic Safety, Alignment, Welfare, Capabilities. That's the natural shape for *production* — each team owns a chapter. It's the wrong shape for *reading*, and nothing at the front of the document compensates.

## The deeper pattern: a 319-page document with a state problem

Here's where it gets interesting, because the architecture issue above is just the most visible member of a family:

**Boilerplate where bookkeeping should be.** The footnote "results for previous models show variance from previous system cards due to routine evaluation updates" appears under at least eight tables in one chapter alone, and recurs through two others. Identical wording, stamped wherever a comparison appears. That footnote is doing the job of a methodology ledger — *which* evaluations changed, *what* was re-run, *how much* variance — but as copy-paste boilerplate it just quietly disclaims every trend line in the document.

**A global claim its own sections contradict.** The introduction states that, unless otherwise specified, all evaluations come from final model snapshots. Then individual sections specify otherwise at least four times — external testers on pre-release checkpoints, internal data from a "near-final version," and one novel analysis run on "another version of the model, which differs from the final Claude Mythos 5 in important ways that could lead to significantly different results." Each disclosure is honest. But the global claim and the local exceptions were never reconciled, because no single artifact tracks which checkpoint produced which number.

**Framing that doesn't know about itself.** One section calls this "the most resilient model against prompt injection to date." Another section, forty pages away, reports the 5× browser-injection regression. Both are true on their own terms. Read together they need each other as context — and neither references the other.

**Terminology drift.** "Safe to deploy," "comparable," "frontier" — each appears across chapters with shifting implicit baselines, the way terms drift when each chapter's authors define them locally.

Step back and the pattern is unmistakable: **every section is internally consistent, and the document as a whole is not.** Local coherence, global drift. Nothing stayed wrong inside any one author's context window — the defects all live *between* contexts.

## Why this matters beyond Anthropic

That defect signature should sound familiar, because it's the signature of every long document assembled from context-fragmented work — and it doesn't matter whether the fragments are dozens of human authors on different teams with different deadlines, or dozens of AI-assisted drafting sessions, each starting from a fresh context window with no memory of what the last one wrote, framed, or promised.

I want to be precise here: I have no idea how much AI assistance went into this card, and I'm not claiming any. The point cuts the other way. Many-author human production *already* produces these failure modes, AI-assisted production at scale produces *exactly the same ones* — context breaking between sessions, consistency loss across runs, boilerplate where specifics should be, confident local claims that don't know about each other — and every lab, including every AI lab, is moving toward document pipelines with more fragments, not fewer. The Fable/Mythos card is the best document in its genre and it still shows the signature clearly. That makes it the perfect case study.

The fix is also the same for both failure modes, and it's well understood in software, if not yet in document production: **stop keeping state in prose.**

## The system card as a build artifact

Concretely, for the next card — none of this requires new science:

1. **Numbers live in a data layer, not in sentences.** Every evaluation result is a record: value, eval version, model checkpoint, date, methodology-change flag. Tables in the document are *compiled* from that layer, not typed into it. The eight boilerplate footnotes become eight specific, auto-generated methodology notes — and the variance disclaimer becomes quantifiable.
2. **A provenance tag on every result.** Which checkpoint, which date, re-validated on final: yes/no. The "final snapshots unless otherwise specified" sentence is replaced by an audit table that *is* the specification. Inconsistency between the global claim and local exceptions becomes structurally impossible.
3. **A terminology registry.** "Comparable," "safe to deploy," "frontier" get one definition each, owned, linted against every chapter. Drift gets caught at build time, not by a careful reader three weeks after publication.
4. **Cross-claim checks on every build.** Superlatives ("most resilient to date") automatically flagged for reconciliation against regression records in the same domain. The two prompt-injection claims would have been forced into one paragraph that holds both.
5. **A reader-facing front matter compiled from all of the above:** a one-page risk posture matrix, a regression/improvement callout, a configuration table. The synthesis the current card leaves as an exercise becomes the build's first output.

The deeper shift: treat the system card as a **reproducible build from a single source of truth**, with prose as the human layer on top — rather than a manuscript that forty contexts append to and no single context can verify. Documents that hold labs publicly accountable should be built at least as carefully as the software they describe.

## What twenty-nine cards and a stats pipeline add

Scoring all twenty-nine documents and running text statistics over them sharpened the picture considerably.

**The genre is splitting in two.** Anthropic's full cards grew 2.5× in thirteen months — 34K words (Opus 4, May 2025) to 85K words (Fable/Mythos, June 2026), now a continuous climb through Opus 4.6/4.7/4.8 and Mythos Preview. At ~113K estimated tokens, the disclosure document exceeds a 100K-token context window: it has outgrown the working memory of some of the systems it describes. On one side of the split sit the other *integrated long reports* — Meta's Muse Spark (160 pages) and Microsoft's MAI-Thinking-1 (109 pages); Muse Spark is the closest thing to a rival Anthropic has. On the other side, *fragmentation*: OpenAI's GPT-5.2 is a third the length of GPT-5 and openly titled an *update*, its story spread along a chain (GPT-5 → 5.1 → 5.2 → 5.2-Codex → 5.5 → 5.6); Google's newest, Gemini 3.1 Pro, is nine pages — 2% the length of Fable/Mythos — and mostly says "see the Gemini 3 Pro card"; Microsoft pairs its one deep report with four-to-six-page modality cards. Nobody's converging on a norm. And 2026 added a seventh lab on a genuinely new pole: Thinking Machines' Inkling ships ~975 billion parameters under an Apache 2.0 open-weights license with a 1,500-word card — and because anyone can strip a system prompt off open weights, it disclaims any safeguard stack of its own and points installers to Meta's Llama Guard. Where Anthropic and OpenAI own and operate runtime safeguards, the open-weights doctrine externalizes safety to the downloader by design.

**The update class is the genre's weak point, at every vendor.** Across the corpus, delta/variant/addendum cards systematically show the lowest hedging density (assertive where full cards qualify), the highest superlative density (5–10× the flagship rate), the fewest named external evaluators (Gemini 3.1 Pro: zero), and the sloppiest production hygiene — two different Gemini cards carry a copy-pasted footnote referencing "the 2.5 Flash-Lite model card." A reader of only the updates gets a more confident-sounding safety story than a reader of the full cards. And the rigor spread is enormous: Gemini 2.5 Deep Think re-evaluated *every* frontier-safety domain (and found a CBRN alert threshold); Gemini 2.5 Computer Use declared itself out of frontier-safety scope in one sentence.

**A competitor's benchmark puts a number on the over-refusal the card self-grades favorably.** This is the rare symmetric data point: the subject of the study, scored by another lab on a standard benchmark. Thinking Machines' Inkling card benchmarks Claude Fable 5 head-to-head on Scale AI's FORTRESS. On the adversarial split, Fable 5 tops the field at 96% — best in class at refusing harmful prompts. On the benign split it scores 55%, refusing nearly half of benign requests and landing ~35 points beneath every other model (all of them 90–98%). Best at refusing the bad, worst at *not* refusing the good: the textbook over-refusal signature, measured by a third party. The Fable/Mythos card itself reports over-refusal at 0.01–0.49% on its own benign set and calls its rates "very low" — and it never runs FORTRESS. The prompt sets differ, so the absolute gap overstates any contradiction; the relative finding does not. Fable 5 is a 35-point outlier in exactly the direction the card's own critique flags, and the one standardized over-refusal benchmark in the field is the one the card omits.

**Risk attention is migrating to agentic.** In Anthropic's own lineage, agentic safety's share of topic attention rose sharply across ten full cards while CBRN's share fell. Persuasion stays structurally under-covered industry-wide: one card in twenty-nine runs a human persuasion study.

**Two healthy invariants worth protecting.** Every one of the twenty-nine documents is risk-dominant in its framing language — no card reads as marketing at the lexical level. And it is no longer the only example: Sonnet 5 retroactively revises Sonnet 4.6's HLE and OSWorld-Verified scores in its launch footnotes (grader-model and methodology changes) and self-corrects the Fable/Mythos BenchCAD claim (§8.10.3) — disclosed, but not via a dated changelog on the corrected card. That's the changelog discipline the genre needs — and even at Anthropic it only flickers on and off: dated changelogs in Opus 4.5, Mythos Preview, Opus 4.8, and Sonnet 4.6; none in Opus 4.6, 4.7, Fable/Mythos, or Sonnet 5. Versioning is precisely the kind of thing that erodes when document state lives in prose and every cycle rebuilds from scratch.

## Why I'm being this picky

Because the picky version is the compliment. Anthropic has spent five model generations building the system card into the closest thing this industry has to a public accountability instrument, and this is the strongest entry in the genre. The gap between its science and its document is real — but it's structure, process, and tooling, all closeable in one release cycle. And the lab that closes it first won't just have a better system card. It will have the template for how any organization ships long, many-author, high-stakes technical documents in an era when most of them will be assembled — by people, by AI, and by both — from fragments.

319 pages is a lot of trust to ask of a reader. The next 319 should be engineered so the reader doesn't need to extend it.

---

*All numbers cited are from the Claude Fable 5 & Claude Mythos 5 system card (Anthropic, June 9, 2026) and twenty-eight other primary-source frontier safety documents: the Anthropic lineage (Opus 4 through 4.8, Mythos Preview, the Opus 4.1 addendum); OpenAI's GPT-5, 5.2, 5.2-Codex, 5.5, 5.6; Google's five Gemini cards; Meta's Muse Spark 1.0 and 1.1; xAI's Grok 4; Microsoft's MAI-Thinking-1, MAI-Code-1-Flash, and two MAI-Image cards; and Thinking Machines' Inkling. Text statistics computed over the full extracted text of all twenty-nine documents.*
