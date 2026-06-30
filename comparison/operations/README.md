# System Card Operations Artifacts

This folder translates the report's critique into launch-operation artifacts for
the the editorial role role. The emphasis is accuracy,
thread closure, and document consistency rather than additional narrative.

## Files

- `result-provenance-audit.csv` - major subject-card results with model/config,
  checkpoint, evaluator, mitigation, and publication risk fields.
- `open-threads-tracker.md` - reconstructed open threads that should have been
  tracked to closure during launch.
- `configuration-claims-matrix.md` - Fable 5 vs. Mythos 5 configuration and
  claim-applicability matrix.
- `final-document-qa-gates.md` - reusable QA gates that would catch the defects
  identified in the subject card before publication.

## How to Use

For report integration, the strongest sequence is:

1. Use `result-provenance-audit.csv` as the empirical support for the claim that
   local disclosures were never reconciled into a global provenance account.
2. Use `open-threads-tracker.md` to show how the same issues would appear inside
   a launch tracker, with owners, blocking status, and publication consequences.
3. Use `configuration-claims-matrix.md` to make the Fable/Mythos split readable
   and to identify where current prose is ambiguous.
4. Use `final-document-qa-gates.md` as the process-improvement artifact: the
   checklist a the report team owner could run before publication.

The artifacts are intentionally conservative. Rows are grounded in existing
analysis files and the extracted subject chapters; they should be expanded only
when the corresponding source section can be cited.
