# MAI-Image-2.5-Flash — Model Card (Initial Pass)

**Vendor:** Microsoft AI (MAI) / Microsoft Ireland Operations Limited (MIOL)
**Models covered:** MAI-Image-2.5-Flash (efficient diffusion-based text-to-image + image-to-image editing variant; 20B non-embedding parameters, 32K context, flow-matching objective)
**Published:** Card header "Date: May 2026"; Release date and EU release date June 2, 2026. PDF CreationDate Jun 2, 2026 (MS Word). (Dir bucketed under 2026-06 to match the announced launch month.)
**Framework:** No named frontier-safety framework. Microsoft Responsible AI: defense-in-depth alignment objective plus deployment-time guardrails.
**Document:** Standalone 4-page MS-Word-produced PDF model card, structurally a Flash sibling of the MAI-Image-2.5 card. Sections: Model Summary table, Model Overview, Alignment Approach, Usage, Responsible AI Considerations, Data Overview, Quality & Performance Evaluation, Safety Evaluation and Red-Teaming.
**Training dates:** April 17, 2026 – Ongoing ("This model card will be updated as training completes and evaluation data becomes available").

## Summary

A short (4pp) but genuine model card for MAI-Image-2.5-Flash, the efficiency-oriented sibling of MAI-Image-2.5 (same 20B-parameter diffusion / flow-matching architecture and editing capabilities). The safety content mirrors the full Image-2.5 card: an explicit alignment objective (reduce harmful/inappropriate generations even when requested) via defense-in-depth (data-level + deployment-time mitigations); a Responsible AI section naming risk areas (violent/gory content, sexual content/nudity, public-figure depiction, trademark/IP replication) with layered prompt/output filtering; and a Safety Evaluation and Red-Teaming section describing Microsoft AI Red Team (AIRT) multi-round adversarial testing with subject-matter experts in a two-phase (pre-/post-mitigation) break-fix cycle. Capability is described via human-rater preference across topic categories, but unlike the full card this one omits the numeric Elo comparison table (it states raters selected preferred outputs but presents no scores). No numeric safety results, no frontier-domain evals, no model welfare; explicitly preliminary (training ongoing).

## Eval coverage (frontier-risk lens)

- **CBRN:** Absent (image model; not in scope).
- **Cybersecurity:** Absent.
- **Autonomy / self-replication:** Absent (not applicable to a generative image model).
- **Deception / impersonation:** Partial-qualitative. Out-of-scope-use bars content intended to deceive/mislead/impersonate real individuals; "depictions of public figures" named as a risk area; no quantitative eval.
- **Persuasion:** Absent.
- **Model welfare:** Absent.
- **Image-specific harms (CSAE/violence/sexual/IP):** Partial-qualitative. Named risk areas with AIRT red-teaming and break-fix mitigation, but no numeric pass rates or attack-success rates.

## Capabilities reporting

Qualitative only in this Flash card: states the model was evaluated by human raters alongside comparable models across capability areas by selecting preferred outputs per topic area (with prompt-alignment and visual-appeal criteria), but presents NO Elo table or numeric scores (the full MAI-Image-2.5 card does include the Elo table). Same enumerated capability strengths (photorealistic/cinematic, portraits, product/branding, text rendering, creative range).

## Named third-party / external involvement

- **Microsoft AI Red Team (AIRT):** named for multi-round adversarial testing across harm categories and attacker skill levels, engaging subject-matter experts, in a pre-/post-mitigation break-fix cycle.
- **NOT present:** any external capability leaderboard with numbers in this card; UK/US AISI, METR, Apollo, or CSAE-specific external evaluators by name.

## Packaging note

Single 4-page MS-Word-produced PDF; Model Summary table (developer MIOL, architecture, 20B params, I/O, 32K context, license, acceptable use, public-data-summary pointer). Defers training-data detail to an external "public data summary" link. Living document pending training completion. Header date ("May 2026") is earlier than the June 2, 2026 release/EU-release dates in the same table — a minor internal date inconsistency.

## Extraction notes / gaps

- **Provenance:** PRIMARY model-card PDF (microsoft.ai/pdf/MAI-Image-2.5-Flash-Model-Card.pdf; pdfinfo: 4pp, Producer "Microsoft Word for Microsoft 365", CreationDate Jun 2 2026). Full text via pdftotext -layout. Confidence: high for prose.
- Chapters split mechanically by sed line ranges (form-feeds stripped, no retyping); 100% non-empty-line coverage.
- **Internal date inconsistency:** header "Date: May 2026" vs Release/EU-release "June 2, 2026" and PDF CreationDate Jun 2 2026.
- **Genuine absences:** no numeric capability or safety results, no frontier-domain evals (N/A for image model), no model welfare, no named government AISI/METR/Apollo, no safety framework with thresholds. Card states evaluation data is pending.
