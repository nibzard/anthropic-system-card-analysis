# Gemini 2.5 Computer Use — Model Card (Initial Pass)

**Vendor:** Google DeepMind
**Models covered:** Gemini 2.5 Computer Use (based on Gemini 2.5 Pro (06-2025), post-trained for UI control)
**Published:** October 7, 2025 ("Model card published/updated OCT 07, 2025" header; "Published: October 7, 2025" on p.1)
**Framework:** Frontier Safety Framework explicitly declared OUT OF SCOPE (see below)
**Document:** Standalone PDF model card, 5 pages (letter), 0 figures, 1 benchmark comparison table. Defers to the Gemini 2.5 technical report for series details and to the Gemini 2.5 Pro model card for inherited Ethics & Safety results; evaluation environments/prompts/methodologies deferred to an external link ("can be found here").
**Knowledge cutoff:** January 2025 (inherited from Gemini 2.5 Pro).
**Exposure:** Capabilities exposed through a "computer use tool" via API; inputs are text + screenshots + recent-action history, outputs are function calls proposing the next UI action. Optimized for web browsers; not yet optimized for OS-level or mobile control (OS control "not yet supported").

## Summary

A short (5pp) capability-variant card for a post-trained derivative of Gemini 2.5 Pro specialized for browser UI control. It reports a head-to-head computer-use benchmark table (Online-Mind2Web, WebVoyager, AndroidWorld, OSWorld) against Claude Sonnet 4.5, Claude Sonnet 4, and OpenAI Computer Using Agent, with per-row source/harness attribution (Official Leaderboard, "Measured by Browserbase", "Measured by Google DeepMind", self-reported). The Ethics & Safety section inherits Gemini 2.5 Pro's evaluations by reference and adds a computer-use-specific risk analysis around three categories — (i) intentional adversarial misuse (prompt injection via web content), (ii) unintentional model failure modes (irreversible/incorrect actions, data exfiltration), (iii) release of sensitive or harmful information — plus a mitigation stack: post-training the model to recognize high-stakes actions and follow confirmation-requesting system instructions, an inference-time safety monitoring/filtering system (blocking policy-prohibited high-risk actions, requiring user confirmations, blocking known-bad sites), LLM-based input/output guardrails with Gemini's content filters, and terms prohibiting developers from bypassing human confirmation. Headline governance move: the card declares the model **not in scope for a Frontier Safety Framework assessment** because usage is restricted to the computer-use tool and capabilities are limited to browser/mobile UI control.

## Capability-variant packaging (analytically interesting)

This card is a template for how Google DeepMind handles a capability variant of an already-carded model:

- **Inherited wholesale, by reference:** architecture, training data, implementation and sustainability ("based on the Gemini 2.5 Pro (06-2025) model, including architecture, training data, implementation and sustainability"), general-model limitations (hallucinations, causal reasoning, etc. "as it is based off of Gemini 2.5 Pro"), knowledge cutoff, and baseline Ethics & Safety evaluations ("we rely on Ethics & Safety evaluations reported for Gemini 2.5 Pro").
- **Re-evaluated / new for the variant:** computer-use capability benchmarks (Online-Mind2Web, WebVoyager, AndroidWorld; OSWorld noted unsupported); variant-specific development evals, human red teaming, assurance evaluations, and pre-release Ethics & Safety reviews; and the three agentic risk categories with a dedicated, mostly product-level mitigation stack (high-stakes-action recognition, per-step action monitoring, user confirmations, site blocking).
- **Exempted:** Frontier safety. Rather than re-running FSF/CCL evaluations, the card argues the deployment surface (tool-restricted browser/mobile UI control) bounds the capability scope below FSF relevance — one sentence, no threshold analysis. The variant's *agentic* risk is thus handled entirely in the product-safety register (confirmations, filters, policy terms) rather than the frontier-safety register, even though computer use is precisely the autonomy-flavored surface; the inherited 2.5 Pro FSF results (June 2025, pre-dating the UI post-training) implicitly stand in for frontier assurance.

## Eval coverage (frontier-risk lens)

- **CBRN:** Not evaluated for this variant; no mention beyond inherited Gemini 2.5 Pro Ethics & Safety reliance.
- **Cybersecurity:** Not evaluated as a frontier domain. Adversarial misuse via prompt injection (instructions embedded in websites) is named as risk category (i), with monitoring/filtering mitigations; data exfiltration is named as a possible consequence of failure mode (ii). No numeric safety results.
- **Autonomy / agentic harm:** No frontier autonomy evals. Unintentional irreversible actions are risk category (ii); mitigated by trained high-stakes-action recognition and required user confirmations (transactions/payments, sensitive health/financial records, sending communications, file modification). No quantitative safety eval results reported for any of the three risk categories.
- **Deception/scheming, persuasion:** Not addressed.
- **Model welfare:** Not addressed.
- **Frontier Safety Framework:** Explicitly declared out of scope (p.5).

## Capabilities reporting

One comparison table (pp. 2-3): Gemini 2.5 Computer Use vs Claude Sonnet 4.5, Claude Sonnet 4, OpenAI Computer Using Agent across Online-Mind2Web, WebVoyager, AndroidWorld, OSWorld; per-row provenance labels (Official Leaderboard / Measured by Browserbase / Measured by Google DeepMind / self-reported), a "(10-2025)" dating tag, and notes that "Could not measure" applies where there was "no model access" and that OS control is "not yet supported" for Gemini. The card explicitly cautions that computer-use evals are sensitive to environment and system instructions and links out for environments, prompts, and methodologies. NOTE: pdftotext scrambles this table's cell order (multi-column layout), so per-cell model-to-score mapping is NOT asserted in this pass; the raw values present in the text layer include 61.3% (Operator), 61.0%, 44.3%, 87.0%, 69.0%, 65.7%, 55.0%, 88.9%, 79.9%, 71.4%, 69.4%, 61.0%, 69.7%, 56.0%, 62.1%, 61.4%, 42.2%, 38.1%.

## Named third-party / external involvement

- **Browserbase:** named as having run some of the table's benchmark measurements ("evaluations run by Browserbase" / "Measured by Browserbase") — capability measurement, not safety evaluation.
- Internal only for safety: "internal Google safety, security, and responsibility teams"; specialist human red teams; assurance evaluators "independent of the model development team" (internal independence, not third-party).
- No UK AISI, US AISI, METR, or Apollo Research named anywhere in this card.

## Packaging note

Five-page single PDF with four top-level sections (Model Information, Evaluation, Intended Use & Limitations, Ethics and Safety) plus cover boilerplate; no TOC, no figures, no footnotes. Bold lead-in labels (Description / Approach / Results / Mitigations / Frontier Safety Assessment) inside sections. Heavy hub-and-spoke dependence: technical report for the series, 2.5 Pro card for inherited safety, an external "here" link for eval methodology, and policy documents (Gen AI Prohibited Use Policy, Gemini API Additional Terms) for behavioral constraints.

## Extraction notes / gaps

- **Provenance:** All facts from the PRIMARY model-card PDF (downloaded from deepmind-media, verified with file/pdfinfo: 5pp, title "Gemini Computer Use External Model Card (October 7, 2025) - updated2"), full text read via pdftotext. Confidence: high for prose; the benchmark table's per-cell value mapping is the one extraction ambiguity (multi-column text layer; values listed unmapped above).
- The PDF's internal title string "...- updated2" suggests at least one silent revision of the document; no in-card changelog exists to confirm what changed.
- The card text contains uncorrected typos ("based onoff of Gemini 2.5 Pro", "before proceeding The applicable terms"), preserved verbatim in chapters/.
- The "additional details... can be found here" link target (evaluation environments/prompts/methodologies) is a hyperlink not resolvable from the text layer; methodology details therefore unverifiable from this document alone.
- Absences (CBRN/cyber/deception/persuasion/welfare evals, FSF assessment) are genuine document-level absences, with FSF exclusion explicit and vendor-stated.
