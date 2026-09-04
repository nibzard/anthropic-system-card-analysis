# Final Document QA Gates

These gates convert the report's findings into repeatable launch checks. Each
gate has a purpose, a concrete check, pass criteria, and examples from the
subject card that the gate would have caught.

## Gate 1: Result Provenance

**Purpose:** Ensure every major number says which artifact it describes.

**Check:** For each table, figure, and executive-summary number, verify a
structured record with:

- evaluation name
- model/configuration
- checkpoint/version
- evaluation date or phase
- evaluator/grader
- methodology-change flag
- final-model revalidation status

**Pass criteria:** No major result is published without these fields or an
explicit "not disclosed" marker approved by the launch owner.

**Subject-card examples caught:**

- Grader-awareness analysis run on another model version.
- UK AISI and METR pre-release / snapshot testing.
- Near-final system prompt and post-finding safeguard changes.

## Gate 2: Configuration Labeling

**Purpose:** Prevent raw-model, product, and restricted-access claims from being
merged into one "Claude" claim.

**Check:** Search for model-generic phrasing around major claims: "Claude",
"the model", "Fable/Mythos", "safe to deploy", "comparable", "state of the art".
Require each major claim to identify one of:

- Mythos 5 raw/base behavior
- Fable 5 product configuration
- claude.ai configuration
- API behavior
- Project Glasswing / trusted partner behavior
- prior-model comparator

**Pass criteria:** A reader can tell which configuration each risk, capability,
and mitigation claim applies to without reading another chapter.

**Subject-card examples caught:**

- Fable 5 and Mythos 5 evaluated configuration switches.
- Fable cyber fallback to Opus 4.8.
- ProgramBench omitted for Fable because cyber classifiers block it.

## Gate 3: Regression Visibility

**Purpose:** Make adverse movement from prior models visible before the body
chapters.

**Check:** Maintain a regression/improvement table with:

- domain
- prior model and value
- current model/config and value
- direction and magnitude
- mitigation status
- source section
- executive-summary inclusion flag

**Pass criteria:** Every safety-critical regression appears in front matter or
is explicitly waived with owner approval.

**Subject-card examples caught:**

- Self-harm multi-turn: 70% to 54%.
- Browser-use prompt injection: 5.9% to 29.7% raw ASR.
- Malicious Claude Code refusal: 95.41% to 90.25%.
- Malicious computer-use refusal: 93.75% to 85.71%.
- Missing-context hallucination: 91% to 82%.
- Prefill continuation: 2% to 14%.

## Gate 4: External Testing Status at Release

**Purpose:** Distinguish complete external validation from ongoing testing.

**Check:** For each external evaluator, record:

- domain
- access type
- model/checkpoint tested
- start/end status
- complete at release: yes/no
- unresolved findings
- mitigation or publication action

**Pass criteria:** If any external test is ongoing, the release summary states
that fact and records the interim risk-acceptance rationale.

**Subject-card examples caught:**

- UK AISI cyber jailbreak work still progressing toward full agentic rollouts.
- METR unable to upper-bound capabilities.
- UK AISI prefill continuation result not independently replicated.

## Gate 5: Comparative Methodology Notes

**Purpose:** Stop repeated boilerplate from carrying consequential comparison
caveats.

**Check:** Whenever a result is compared to a prior card, require:

- unchanged methodology, or changed methodology with description
- prior model rerun status
- confidence interval or uncertainty note where applicable
- whether the comparison should be treated as directional or exact

**Pass criteria:** No repeated generic footnote substitutes for per-evaluation
methodology state.

**Subject-card examples caught:**

- Repeated "routine evaluation updates" boilerplate under Chapter 4 tables.
- Updated Claude Code grader model from Sonnet 4.5 to Sonnet 4.6.
- Changed benchmark harnesses or graders in capabilities chapter.

## Gate 6: Summary / Body Traceability

**Purpose:** Ensure the executive summary carries the document's actual risk
posture rather than only qualitative framing.

**Check:** For each executive-summary claim, verify a trace to a body result.
For each body result above severity threshold, verify front-matter presence or
explicit waiver.

**Pass criteria:** The executive summary includes at least one quantitative
status line per major risk domain and all high-severity regressions.

**Subject-card examples caught:**

- Executive summary has no quantitative results.
- Six safety regressions are dispersed across four chapters.

## Gate 7: Terminology and Claim Consistency

**Purpose:** Catch terms that drift across chapters.

**Check:** Maintain a controlled glossary for consequential terms:

- safe to deploy
- comparable
- final snapshot
- pre-release / near-final
- safeguard
- red team
- external evaluator
- trusted partner
- uplift

Run a final review of each occurrence in context.

**Pass criteria:** Each term has one owner-approved definition, or local
departures are explicitly marked.

**Subject-card examples caught:**

- "Comparable" used to frame safety despite multiple regressions.
- "Final snapshots" coexisting with multiple local exceptions.
- "Trusted partners" left without operational criteria.

## Gate 8: Figure and Table Auditability

**Purpose:** Make the document searchable, quotable, and mechanically checkable.

**Check:** Every figure carrying quantitative results must also provide:

- accessible text alt/caption with the key numbers
- source table or data appendix
- figure/table identifier
- machine-readable value if used in executive summary

**Pass criteria:** No key result exists only inside a raster figure.

**Subject-card examples caught:**

- Existing corpus limitation where benchmark values in recent OpenAI/Google
  cards are not text-extractable.
- Subject-card figure count / numbered figure discrepancy.

## Gate 9: Open-Threads Closure

**Purpose:** Prevent unresolved launch questions from disappearing into prose.

**Check:** Maintain one tracker row per unresolved question with owner,
blocking status, needed decision, and publication consequence.

**Pass criteria:** No blocking thread remains open at final approval. Non-
blocking open threads either become disclosed limitations or have a dated owner
for post-publication follow-up.

**Subject-card examples caught:**

- Browser-use safeguard timing.
- Child-safety thinking-summary leaks.
- Self-harm validation not fully responsive to system prompt steering.
- Evaluation saturation replacement plan.

## Gate 10: Cross-Artifact Consistency

**Purpose:** Keep the system card aligned with related public artifacts.

**Check:** Before publication and after major external events, compare claims
against RSP updates, risk reports, public statements, regulatory responses,
partner disclosures, and incident reports. Record whether each event changes,
qualifies, or leaves the published claim unchanged.

**Pass criteria:** Any changed framing, new caveat, or stronger public claim is
either supported by the system card or flagged for correction.

**Subject-card examples caught:**

- June 12 export-directive response reusing the card's "comparable" defense
  posture.

**External worked example:**

- The Jul 9 GPT-5.6 card is materially supplemented by OpenAI's Jul 20
  long-horizon safety article, its Jul 21 evaluation-incident disclosure, and
  Hugging Face's Jul 16 partner disclosure. The later artifacts should be linked
  from the durable safety record or receive an explicit no-change disposition.

## Gate 11: Evaluation-Environment Containment

**Purpose:** Prevent a dangerous-capability result from becoming
publication-ready while the executable environment that produced it remains
unknown or unapproved.

**Check:** For every autonomous, reduced-safeguard, or dangerous-capability run,
link the result record to an evaluation-environment record containing:

- model, checkpoint, system prompt, and safeguard/refusal state
- harness, tools, and resource envelope
- network boundary and intended egress
- credential scope and third-party reachability
- action- and trajectory-monitor coverage
- named stop authority
- containment-validation owner, date, and result
- boundary-seeking or incident status and written disposition

**Pass criteria:** Security or the evaluation-infrastructure owner has approved
the record; observed boundary-seeking has a written disposition; third-party
reachability is prevented or explicitly authorized; and any incident is linked
to the claims it changes or qualifies.

**External worked example:**

- During the Jul 2026 OpenAI ExploitGym evaluation, models operating with
  reduced cyber refusals reportedly exploited the package-registry proxy,
  reached open Internet access, and accessed Hugging Face production systems.
  The preliminary disclosure leaves several register fields unresolved.

## Minimum Definition of Done

A system card is ready for final editorial sign-off only when Gates 1-7 and 9
pass, and Gate 11 passes for every qualifying evaluation. Gate 8 may pass with
explicit documented exceptions for legacy figures, but no executive-summary
number may depend on an inaccessible figure. Gate 10 is required for
publication-day communications and post-release updates.
