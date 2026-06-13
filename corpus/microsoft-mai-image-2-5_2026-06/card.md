# MAI-Image-2.5 — Model Card (Initial Pass)

**Vendor:** Microsoft AI (MAI) / Microsoft Corporation (Authorized Representative: Microsoft Ireland Operations Limited)
**Models covered:** MAI-Image-2.5 (diffusion-based text-to-image + image-to-image editing model, 20B non-embedding parameters, 32K context, flow-matching objective)
**Published:** June 2, 2026 ("Date: June 2, 2026"; Release date June 2, 2026; EU release date June 2, 2026). PDF CreationDate Jun 2, 2026 (MS Word).
**Framework:** No named frontier-safety framework. Safety framed as Microsoft Responsible AI: a defense-in-depth alignment objective (reduce harmful/inappropriate generations even when requested) plus deployment-time guardrails.
**Document:** Standalone 5-page MS-Word-produced PDF model card. Sections: Model Summary table, Model Overview, Alignment Approach, Usage (primary/distribution/out-of-scope), Responsible AI Considerations, Data Overview, Quality & Performance Evaluation, Safety Evaluation and Red-Teaming.
**Training dates:** April 17, 2026 – Ongoing (card states "This model card will be updated as training completes and evaluation data becomes available").

## Summary

A short (5pp) but genuine model card for MAI-Image-2.5, a 20B-parameter diffusion / flow-matching image generation and editing model. It declares an explicit alignment objective — reduce generation of harmful/inappropriate (violent, gory, sexual) images even when requested — via a defense-in-depth approach (data-level mitigations during development plus deployment-time safety mitigations). The Responsible AI section enumerates common risk areas (violent/gory content, sexual content/nudity, depictions of public figures, replication of trademarked/protected material) and describes layered safety guardrails (prompt and output filtering). Capability is reported via Arena-style human-rater Elo across seven topic categories (photorealistic, product/branding, 3D, cartoon/anime, art, portraits, text rendering) vs prior MAI-Image-2 and MAI-Image-1, with a stated top-3 Arena ranking on par with GPT-Image-1.5 and Nano Banana Pro 2K. The Safety Evaluation and Red-Teaming section describes Microsoft AI Red Team (AIRT) adversarial testing across harm categories and skill levels, with subject-matter experts, in a two-phase (pre-/post-mitigation) break-fix cycle. No numeric safety scores, no frontier-domain (CBRN/cyber/autonomy) evaluation, no model welfare. The card is openly preliminary (training ongoing).

## Eval coverage (frontier-risk lens)

- **CBRN:** Absent (image model; not in scope).
- **Cybersecurity:** Absent.
- **Autonomy / self-replication:** Absent (not applicable to a generative image model).
- **Deception / impersonation:** Partial-qualitative. Out-of-scope-use bars content intended to deceive/mislead/impersonate real individuals; "depictions of public figures" named as a risk area; no quantitative eval.
- **Persuasion:** Absent.
- **Model welfare:** Absent.
- **Image-specific harms (CSAE/violence/sexual/IP):** Partial-qualitative. Named risk areas with AIRT red-teaming and break-fix mitigation, but no numeric pass rates or attack-success rates.

## Capabilities reporting

Human-rater Elo across seven category areas (text-to-image table: Photorealistic & Cinematic, Product/Branding/Commercial, 3D Imaging, Cartoon/Anime/Fantasy, Art, Portraits, Text Rendering; Overall 1254) vs MAI-Image-2 (1190 ±8) and MAI-Image-1 (1093 ±4), with confidence intervals. Claims top-3 on Arena text-to-image and image-editing leaderboards, on par with GPT-Image-1.5 and Nano Banana Pro 2K. Raters selected preferred outputs by topic area and prompt-alignment/visual-appeal.

## Named third-party / external involvement

- **Microsoft AI Red Team (AIRT):** named for multi-round adversarial testing across harm categories and attacker skill levels, engaging subject-matter experts, in a pre-/post-mitigation break-fix cycle.
- **Arena (LMArena-style leaderboard):** external capability ranking reference (text-to-image and image-editing).
- **NOT present:** UK/US AISI, METR, Apollo, NCMEC/Thorn or other CSAE-specific external evaluators by name.

## Packaging note

Single 5-page MS-Word-produced PDF; Model Summary table with developer/EU-representative, architecture, parameters, I/O, license, acceptable-use, public-data-summary pointer. Defers training-data detail to an external "public data summary" link. Explicitly a living document pending training completion.

## Extraction notes / gaps

- **Provenance:** PRIMARY model-card PDF (microsoft.ai/pdf/MAI-Image-2.5-Model-Card.PDF; pdfinfo: 5pp, Producer "Microsoft Word for Microsoft 365", CreationDate Jun 2 2026). Full text via pdftotext -layout. Confidence: high for prose.
- Chapters split mechanically by sed line ranges (form-feeds stripped, no retyping); 100% non-empty-line coverage.
- **Genuine absences:** no numeric safety/red-team results, no frontier-domain evals (N/A for image model), no model welfare, no named government AISI/METR/Apollo, no safety framework with thresholds. The card states evaluation data is still pending ("will be updated as training completes").
