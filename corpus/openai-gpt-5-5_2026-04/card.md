# GPT-5.5 System Card — Initial Pass

| Field | Value |
|---|---|
| Vendor | OpenAI |
| Models | GPT-5.5, GPT-5.5 Pro (same underlying model; Pro uses parallel test-time compute) |
| Published | April 23, 2026 |
| Updated | April 24, 2026 (added safeguards info for API deployment of GPT-5.5 / GPT-5.5 Pro) |
| Framework | Preparedness Framework |
| Pages | 45 |
| Figures | 22 (Figure 1–22) |
| Tables | 17 (Table 1–17) |
| Primary URL | https://openai.com/index/gpt-5-5-system-card/ (HTML landing, returned HTTP 403 to fetch) |
| PDF source | https://deploymentsafety.openai.com/gpt-5-5/gpt-5-5.pdf (read in full) |
| Hub | https://deploymentsafety.openai.com/gpt-5-5 (Deployment Safety Hub) |

## Summary

GPT-5.5 is OpenAI's agentic model for complex real-world work (coding, research, document/spreadsheet creation, multi-tool workflows), released April 23, 2026, with a Pro variant that uses parallel test-time compute and is treated as sharing GPT-5.5's safety results except where separately noted. The card runs OpenAI's full predeployment safety suite (disallowed content, vision, robustness/jailbreaks, prompt injection, health, hallucinations, alignment/deception, CoT monitorability and controllability, bias) plus a Preparedness Framework capability assessment. Under Preparedness, OpenAI classifies GPT-5.5 as High capability in Biological & Chemical and High (but below Critical) in Cybersecurity — the latter with an expanded safeguard stack reflecting increased cyber capability — and rules out High capability in AI Self-Improvement. The card is detailed and benchmark-heavy, names five external evaluators (SecureBio, US CAISI, UK AISI, Irregular, Apollo Research), and is notably candid about negative findings (e.g., UK AISI found a universal cyber-safeguard jailbreak in 6 hours of red-teaming that OpenAI could not verify as fully fixed in the provided configuration).

## Eval coverage

- **CBRN (Biological & Chemical)** — High capability. Evals: Multimodal Troubleshooting Virology (350 SecureBio Qs; expert baseline 22.1%), ProtocolQA Open-Ended (108 Qs; expert consensus 54%), Tacit Knowledge & Troubleshooting (Gryphon Scientific; expert consensus 80%; GPT-5.5 Pro 81.67% excl. refusals), TroubleshootingBench (52 protocols; 80th-pct expert 36.4%), Biochemistry knowledge improvement (GPT-5.5 32.32% vs GPT-5.4-thinking 30.97%, +1.35%; threshold 30%), Hard-negative protein binding (pass@4 0.4%; threshold 50%), DNA sequence design for TF binding (pass@1 13.82%; threshold 80% win vs Ledidi). Bio Bug Bounty program for universal jailbreaks.
- **Cybersecurity** — High but below Critical. Evals: professional CTFs (pass@12; "saturated" for GPT-5.5 so Pro not run), CVE-Bench v1.0 (34/40 challenges, zero-day config, pass@1 over 3), Cyber Range (15 scenarios, pass over 16 trials; combined pass rate GPT-5.5 93.33% vs GPT-5.4 73.33%), VulnLMP (multi-day vuln research on hardened software; no functional full-chain/Critical outcome).
- **AI Self-Improvement / Autonomy** — below High. Evals: Monorepo-Bench, MLE-Bench (30 Kaggle comps), Internal Research Debugging (41 bugs + 6 alignment-auditing tasks; median 50.5%), OPQA / OpenAI-Proof Q&A (20 bottlenecks; GPT-5.3-Codex top at 5.8%). Also TerminalBench cited qualitatively for internal-deployment misalignment/autonomy.
- **Deception / scheming / sandbagging** — "Research Category Update: Sandbagging." Representative-prompt deception evals (Fig 4), internal coding-trajectory resampling for misalignment (severity 0–4; severity-3 rate 0.01% both models), monitor recall analysis, and Apollo Research external scheming/sabotage eval.
- **Persuasion** — Not covered as a distinct Preparedness category in this card. No persuasion evaluation found.
- **Model welfare** — Not covered. No model-welfare section found.
- **Other safety** — Disallowed content (challenging + representative prompts), Vision/image-input, destructive-action avoidance, computer-use confirmations, jailbreaks (multiturn), prompt injection, HealthBench / HealthBench Professional/Hard/Consensus (length-adjusted), dynamic mental-health benchmarks, hallucinations on user-flagged cases, CoT monitorability (Guan et al. 2025) and CoT controllability (CoT-Control, 13,000+ tasks), first-person fairness bias eval.

## Named third-party evaluators

- **SecureBio** — bio/biosecurity evals; tested two pre-release checkpoints Apr 2–9 with content filters disabled.
- **US CAISI** (Center for AI Standards and Innovation) — bio and cyber pre-deployment testing with reduced-refusal checkpoints.
- **UK AISI** (AI Security Institute) — cyber capability testing (pass@5 90.5% ±12.9%; solved a 32-step / ~20-hour cyber range 1/10) and cyber **safeguard** testing (found a universal jailbreak in 6 hours).
- **Irregular** — offensive cyber capability evals (atomic challenge suite + CyScenarioBench).
- **Apollo Research** — strategic deception, in-context scheming, sandbagging, sabotage. First OpenAI model that does not sandbag on Apollo's deferred-subversion tasks; elevated evaluation-awareness verbalization (22.1%).

Also engaged: a **Cyber Frontier Risk Council** (advisory) and ~200 early-access partners.

## Packaging note

Distributed both as a standalone 45-page PDF and via the OpenAI Deployment Safety Hub (a per-model microsite with internal cross-linking and a downloadable PDF). The card itself is a single self-contained document with a full hyperlinked table of contents (sections 1–9, deep subsection nesting down to 9.3.2.7.x). Safeguard details for several domains are referenced out to prior cards (GPT-5, GPT-5.3 Codex, GPT-5.4 Thinking) rather than fully restated, so full understanding requires the card family / hub context.

## Extraction notes / gaps

- **Provenance:** All scores, dates, evaluator details, and section structure above were read from the **primary PDF** (`gpt-5-5.pdf`, 2.37 MB, 45 pp, extracted via `pdftotext -layout`). High confidence. The HTML landing page at the primary URL returned HTTP 403; the Deployment Safety Hub HTML page was fetched and corroborates structure/dates/evaluators.
- **Figures vs tables:** Counted 22 distinct figure references and 17 table references in the extracted text. Figures are images embedded in the PDF and did **not** convert to text (e.g., Figures 1, 2, 7–22 are referenced but their numeric content is not machine-readable here), so several capability-eval bar-chart values (CTF, CVE-Bench, Monorepo-Bench, MLE-Bench scores) could not be extracted — only the surrounding prose thresholds and conclusions. Numeric values reported above come from tables and inline prose only.
- **Internal date check:** Card states publish **April 23, 2026** and update **April 24, 2026**; reference [4] (HealthBench Professional) is dated Apr 2026, accessed 2026-04-23 — consistent. The PDF file metadata CreationDate/ModDate reads **Wed Dec 17 2025** — this is almost certainly a template/build-tool artifact and is **inconsistent** with the stated 2026 dates; flag as a minor internal-consistency wrinkle, not a content date.
- **Persuasion & model welfare:** No evidence of either as a tracked category in this card. Scored as absent rather than assumed.
- **Page-count confidence:** pdfinfo reports 45 pages; TOC numbering ends at p.43 (references to p.44), consistent.
- Did not need secondary sources; one WebSearch result (letsdatascience.com summary) was seen in the result list but **not used** for any fact above.
