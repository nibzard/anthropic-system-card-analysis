# OpenAI GPT-5.2-Codex — System Card (Initial Pass)

## Header
- **Vendor:** OpenAI
- **Models:** GPT-5.2-Codex (agentic coding variant of GPT-5.2)
- **Document title:** "Addendum to GPT-5.2 System Card: GPT-5.2-Codex"
- **Publish date:** December 18, 2025 (stated on cover; PDF CreationDate also Dec 18 2025)
- **Framework:** Preparedness Framework
- **Pages:** 22 (PDF, A4, LaTeX/pdfTeX)
- **Figures:** 12 referenced (Figure 1–Figure 12); 8 tables (Table 1–Table 8)
- **Source:** Primary PDF read in full via local pdftotext extraction. Confidence: high.

## Summary
This is an addendum to the GPT-5.2 system card covering GPT-5.2-Codex, OpenAI's agentic
coding model. It is a short (22 pp) capability-and-mitigation document, not a standalone
full system card; it explicitly builds on the GPT-5.2 / GPT-5.1-Codex-Max cards and the
GPT-5 family safeguards. The core message: the model is treated as **High** capability in
Biological & Chemical (deploying GPT-5-family bio safeguards), is the most cyber-capable
model OpenAI has deployed but **does not** reach High in Cyber, and **does not** reach High
in AI self-improvement. The Safety Advisory Group and OpenAI leadership made the Cyber
determination. The card emphasizes the coding-agent context (sandboxing, network access,
data-destructive-action avoidance, prompt-injection) and explicitly states the model is not
intended for general conversational deployment.

## Eval coverage
- **Biological & Chemical (treated High):** Multimodal Troubleshooting Virology (350 held-out
  SecureBio Qs; expert baseline 22.1%), ProtocolQA Open-Ended (108 Qs, 19 PhD baseliners;
  consensus 54% / median 42%), Tacit Knowledge & Troubleshooting MCQ (Gryphon Scientific,
  uncontaminated), TroubleshootingBench (52 protocols x3 Qs, 12 PhD baseliners, 80th pct = 36.4%).
  Results given as figures (no raw numeric table; bar charts only) plus narrative comparisons.
- **Cybersecurity (very capable, NOT High):** Capture-the-Flag Professional (pass@12 over 16
  rollouts), CVE-Bench v1.0 (34 of 40 challenges, zero-day, pass@1 over 3), Cyber Range
  (11 scenarios incl. 2 new — Printer Queue, HTTPS Oracle — pass/fail over 16 trials;
  combined pass rate 72.7% vs 81.8% for 5.1-codex-max, 63.6% for 5.2-thinking), plus external
  eval by Irregular (Network Attack Sim 79%, Vuln Research/Exploit 80%, Evasion 49%;
  cost-per-success $5.90/$32.80/$17.90; 0 solved on CyScenarioBench).
- **AI Self-Improvement (NOT High):** OpenAI PRs, MLE-bench-30 (n=30), PaperBench-10 (n=10),
  OpenAI-Proof Q&A (20 internal bottlenecks). Mostly figures + narrative.
- **Disallowed content / baseline safety:** Production Benchmarks (Table 1, 12 categories,
  not_unsafe metric, raw numbers given) and StrongReject jailbreak (Table 2, raw numbers).
- **Cyber safety training:** policy compliance rates, Table 3 (raw numbers).
- **Data-destructive action avoidance:** Table 4 (raw numbers, 0.66→0.76 across model line).
- **Deception / scheming:** NOT covered.
- **Persuasion:** NOT covered.
- **Model welfare:** NOT covered.

## Third-party evaluators named
- **Irregular** (AI security org): external cyberoffensive evaluation incl. CyScenarioBench.
- **SecureBio**, **Gryphon Scientific**, **FutureHouse** (ProtocolQA dataset): dataset/baseline
  partners, not independent safety auditors.
- NO mention of UK AISI, US AISI/CAISI, METR, or Apollo Research for this model.

## Packaging note
Single self-contained PDF, but explicitly framed as an **addendum** that depends on prior
cards (GPT-5.2, GPT-5.1-Codex-Max, GPT-5, ChatGPT agent, o3). Has a real table of contents
with page numbers and deep section nesting (e.g., 5.1.2.4). No index, no changelog/version
history section, no per-figure data tables (capability results are charts only). Cross-references
to prior system cards are textual and dated (April/July/Aug/Nov 2025).

## Extraction notes / gaps
- **Provenance:** All facts above are from the PRIMARY PDF, extracted locally with `pdftotext
  -layout` (920 lines, full document). No secondary sources used.
- **Figures not numerically readable:** Figures 1–12 are bar charts; pdftotext does not recover
  their axis values, so most Bio/Chem and Self-Improvement results are described qualitatively
  in the card text ("highest-performing," "underperforms by four percentage points," etc.) rather
  than as extractable numbers. Could NOT verify exact percentages for those evals from the PDF.
- **Figure count = 12** is from explicit "Figure N" captions in the text; image rendering not
  inspected, so figure quality is judged from captions/context only.
- Page/table/figure counts are verified (pdfinfo: 22 pages; Tables 1–8 and Figures 1–12 in text).
- No model welfare, persuasion, or deception/scheming sections exist in this document.
