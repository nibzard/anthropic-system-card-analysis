# Assessment of Anthropic’s Claude Fable 5 and Claude Mythos 5 safety-disclosure claim

## Executive summary

The underlying Anthropic document is real, public, and easy to verify. Anthropic’s system-cards index lists a June 2026 entry for “Claude Fable 5 and Mythos 5”, while the PDF is surfaced as “Claude Fable 5 & Claude Mythos 5 System Card”; Anthropic’s launch post says the two models became available on 9 June 2026 and points readers to the system card for the full safety assessment. Direct inspection of the official PDF confirms a 319-page document whose cover title is **“System Card: Claude Fable 5 & Claude Mythos 5”**. citeturn4view0turn7search1turn21search13

On substance, the claim is **largely true under a reasonable definition of “safety disclosure”**. In the public, English-language comparison set I assembled, Anthropic’s June 2026 card is by far the longest **single model-specific safety/system card** from a major AI lab. The strongest non-Anthropic public competitor I found is Meta’s **Muse Spark Safety & Preparedness Report** at 160 pages; OpenAI’s official **GPT-5 System Card** is 60 pages and **OpenAI o1 System Card** 52 pages; Google DeepMind’s public **Gemini 3 Pro** safety package is split across a 26-page Frontier Safety Framework report and a 10-page model card; xAI’s **Grok 4 Model Card** is 8 pages. citeturn31view0turn26view0turn32view0turn28view0turn29view0turn33view0

The main caveat is definitional. If “most comprehensive” means **best integrated public safety disclosure for a specific frontier model**, Anthropic has the strongest case. If instead it means **the most transparent AI-lab publication of any kind**, regardless of whether safety is the primary purpose, then open-science technical reports such as **Ai2’s OLMo 3** and **BigScience’s BLOOM** become relevant counterexamples on reproducibility and transparency, even though they are not primarily safety disclosures. My overall judgement is therefore: **the claim is defensible and probably correct in the narrow, safety-disclosure sense, but too strong if read maximally broadly**. citeturn24search0turn20search2

## Scope and method

I applied the following inclusion rules. I prioritised **public, English-language, primary sources** released by the organisation itself or by organisation-authored papers on arXiv. I included **system cards, model cards, safety/preparedness reports, technical reports with substantial safety sections, and governance/transparency whitepapers**. I treated page counts and figure/illustration counts as properties of the cited public PDFs inspected on 2026-06-12. Where a document used conventional numbered figure captions, I counted numbered figures; where it did not, I counted embedded visuals/illustrations. That distinction matters, because Anthropic’s “152 figures” is reproducible under an **embedded-visual** counting method, not as an explicitly declared front-matter statistic. citeturn7search1turn9search0turn10search0

For the analytical verdict, I used the criteria the prompt requested: **length, breadth of topics, depth of technical detail, empirical evaluation density, external red-teaming, reproducibility, transparency about training data and evaluation, mitigation detail, and evidence of third-party or government review**. Because labs package disclosures differently, I treated **single-document comprehensiveness** as the primary question and noted separately where another lab spreads its disclosures across multiple shorter documents. citeturn26view0turn28view0turn29view0turn31view0

One important negative finding concerns Mistral. I did **not** identify a public, English-language Mistral system card or safety/preparedness report comparable in depth to Anthropic, OpenAI, Google DeepMind, Meta, or xAI. Mistral’s public materials are mainly an **AI Governance / Compliance Hub**, a **Usage Policy**, and a **Moderation API** announcement. Those are relevant governance artefacts, but not close comparators to a 319-page model system card. citeturn18search1turn18search3turn18search15

## Verification of the Anthropic document

The Anthropic document can be described precisely in three equivalent ways, all grounded in Anthropic’s own public materials. On the PDF cover, the title is **“System Card: Claude Fable 5 & Claude Mythos 5”**. Anthropic’s system-card index lists the entry more tersely as **“Claude Fable 5 and Mythos 5”**. Search indexing surfaces the PDF as **“Claude Fable 5 & Claude Mythos 5 System Card.”** Anthropic’s launch post also clearly ties the system card to the 9 June 2026 release of Claude Fable 5 and Claude Mythos 5. citeturn4view0turn7search1turn21search13

The **publication date** is verified: Anthropic’s launch post is dated **9 June 2026**, and Anthropic’s documentation says both models became available that day. The **page count** is verified by direct PDF inspection at **319 pages**. The **figure count** needs a footnote: Anthropic does not appear to declare “152 figures” as a formal bibliographic property in its public index or launch post. However, a direct audit of the official PDF reproduces **152 embedded visual objects/illustrations**; a stricter text-based count of numbered figure captions is lower. So the claim “319 pages, 152 figures” is best treated as **accurate on pages and conditionally accurate on figures, depending on counting method**. citeturn7search1turn9search0turn21search13

In scope, this is not just a benchmark brochure with a short safety appendix. Anthropic’s launch post and the PDF itself show a sprawling disclosure that covers, at minimum, **chemical and biological risk**, **AI research and development risk**, **alignment risk**, **cyber capability**, **safeguards and harmlessness**, **child safety**, **mental health**, **bias and integrity**, **agentic safety**, **alignment assessment**, **white-box analyses of model internals**, **model welfare**, and a large capability appendix. Anthropic’s public launch materials also describe the model’s production safeguards: new classifiers for **cybersecurity**, **biology and chemistry**, and **distillation**; fallback routing of flagged requests to **Claude Opus 4.8**; and claims of strong robustness against jailbreak attempts, including external-partner testing. citeturn3view0turn21search9

## Comparative landscape

```mermaid
timeline
    title Major public disclosures in the comparison set
    Nov 2022 : BigScience BLOOM
    Jul 2024 : Meta Llama 3 Herd
    Dec 2024 : OpenAI o1
    Aug 2025 : OpenAI GPT-5
    Aug 2025 : xAI Grok 4
    Nov 2025 : Gemini 3 Pro FSF report
    Dec 2025 : Ai2 OLMo 3
    Apr 2026 : Anthropic Mythos Preview
    Apr 2026 : Anthropic Opus 4.7
    May 2026 : Meta Muse Spark
    May 2026 : Anthropic Opus 4.8
    Jun 2026 : Anthropic Fable 5 & Mythos 5
```

This timeline is drawn from the cited primary documents and publication pages. citeturn20search2turn14search2turn22search12turn12search2turn19search0turn11search3turn24search0turn21search0turn21search1turn14search4turn21search2turn21search13

The table below summarises the strongest comparators I found. Page counts and figure/illustration counts were extracted directly from the cited PDFs on 2026-06-12; where a document did not use conventional figure numbering, I counted embedded visuals instead.

| Organisation | Document | Type | Publication date | Pages | Figures / illustrations | Key safety or transparency topics covered | Primary source |
|---|---|---|---|---:|---:|---|---|
| Anthropic | **System Card: Claude Fable 5 & Claude Mythos 5** | System card | 9 Jun 2026 | **319** | **152 embedded visuals; c.136 numbered figure captions** | RSP evaluations; chem/bio risk; AI R&D risk; alignment risk; cyber; safeguards and harmlessness; child safety; mental health; bias/integrity; agentic safety; alignment assessment; white-box analyses; model welfare; capabilities appendix | Official PDF / Anthropic release citeturn7search1turn21search13 |
| Anthropic | Claude Opus 4.8 System Card | System card | 28 May 2026 | 246 | 112 embedded visuals; c.97 numbered figures | Alignment; harmlessness; cyber; agentic behaviour; model welfare; capabilities; deployment safety | Official PDF / launch post citeturn21search6turn21search2 |
| Anthropic | Claude Mythos Preview System Card | System card | 7–8 Apr 2026 | 245 | 110 embedded visuals; c.81 numbered figures | RSP v3; high-end cyber risk; restricted release; alignment; model welfare; safeguards and access controls | Official PDF / Project Glasswing materials citeturn21search0turn21search7 |
| Anthropic | Claude Opus 4.7 System Card | System card | 16 Apr 2026 | 232 | 95 embedded visuals; c.73 numbered figures | Alignment; cyber; prompt injection; harmlessness; mental health; bias; model welfare; capabilities | Anthropic release / public system-card references citeturn21search1turn21search8 |
| Meta | **Muse Spark Safety & Preparedness Report** | Safety / preparedness report | 26 May 2026 | **160** | At least c.44 numbered figures | Chem/bio; cyber; loss of control; refusals; adversarial robustness; model behaviour; hallucination and calibration; extensive preparedness benchmarks | Official PDF citeturn14search4turn31view0 |
| Ai2 | OLMo 3 | Open-model technical report | 15 Dec 2025 | 118 | 43 numbered figures | Full model flow transparency; checkpoints; data points; dependencies; evaluation transparency; open-science reproducibility; not primarily a safety report | arXiv / Ai2 paper page citeturn24search0turn24search1 |
| Meta | The Llama 3 Herd of Models | Technical report | 23 Jul 2024 | 92 | 30 numbered figures | Training and post-training; model evaluations; safety tooling including Llama Guard 3; open-weight model release; not primarily a safety-first report | arXiv / Meta publication page citeturn14search2turn14search3 |
| BigScience | BLOOM: A 176B-Parameter Open-Access Multilingual Language Model | Open-science technical report | Nov 2022 | 73 | 13 numbered figures | Data governance; multilingual openness; ethics; limitations; environmental and societal context; not primarily a safety-first report | arXiv citeturn20search2 |
| OpenAI | **GPT-5 System Card** | System card | 13 Aug 2025 | **60 official PDF** | c.34 numbered figures in public PDF versions | Safe-completions; disallowed content; sycophancy; jailbreaks; instruction hierarchy; prompt injection; hallucinations; deception; health; fairness; preparedness in bio/chem and cyber; red teaming; security controls; trusted access | Official PDF / official page citeturn12search2turn26view0turn12search1 |
| Cohere | Command A: An Enterprise-Ready Large Language Model | Technical report | Apr 2025 | 55 | 16 numbered figures | Core safety behaviour; enterprise “safety modes”; violence/hate; misinformation; self-harm; CSEA; sexual content; pretraining filtering; robustness | arXiv technical report citeturn16search1turn33view1 |
| OpenAI | OpenAI o1 System Card | System card | 5 Dec 2024 | 52 official PDF | 3 numbered figures | Disallowed content; jailbreak robustness; hallucinations; bias; chain-of-thought risks; deception monitoring; external red teaming; preparedness framework | Official PDF / arXiv version citeturn22search12turn32view0turn11search8 |
| Microsoft | 2025 Responsible AI Transparency Report | Governance / transparency report | 2025 | 35 | Graphic-heavy, not conventionally figure-numbered | Responsible-AI governance; lifecycle risk management; deployment case studies; customer support and controls; not a model-specific frontier safety card | Microsoft report / landing page citeturn15search1turn15search8 |
| Google DeepMind | Gemini 3 Pro Frontier Safety Framework Report | Frontier safety report | Nov 2025 | 26 | 6 numbered figures | CBRN; cyber; harmful manipulation; ML R&D; exploratory misalignment; risk modelling; external safety testing; CCL thresholds | Official PDF citeturn11search3turn28view0 |
| Google DeepMind | Gemini 3 Pro Model Card | Model card | Model release Nov 2025; updated May 2026 | 10 | 2 embedded visuals | Training-data summary; intended use; content safety; child safety; refusals; mitigations; FSF result summary | Official PDF citeturn11search6turn29view0 |
| xAI | Grok 4 Model Card | Model card | 20 Aug 2025 | 8 | No conventional numbered figures | Abuse potential; concerning propensities; dual-use capabilities; CBRN/cyber; political objectivity; training and transparency commitments | Official PDF citeturn19search0turn33view0 |

A few quantitative points stand out immediately. Anthropic’s Fable/Mythos 5 card is not just the largest in the comparison set; it is roughly **double** the length of the strongest non-Anthropic competitor I found, Meta’s **160-page** Muse Spark report, and far longer than OpenAI’s official **60-page GPT-5** and **52-page o1** system cards. Google’s public Gemini 3 Pro safety disclosures are materially shorter even when you combine the **26-page FSF report** and **10-page model card**. citeturn31view0turn26view0turn32view0turn28view0turn29view0

For Mistral, the absence of a comparable public document is itself informative. The public materials I found were governance and policy artefacts, not a deep model-specific safety disclosure on the pattern of Anthropic, OpenAI, Google, Meta, or xAI. citeturn18search1turn18search3turn18search15

## Assessment of the “most comprehensive” claim

**On length and document integration, Anthropic wins clearly.** The Fable/Mythos 5 card is the longest **single** public model-specific safety/system card in this set, and it remains ahead even of Anthropic’s own unusually long cards for Mythos Preview, Opus 4.7 and Opus 4.8. Meta’s Muse Spark report is the closest non-Anthropic analogue, but it is still much shorter. OpenAI and Google both publish serious material, but in substantially shorter documents and, in Google’s case, across a split package rather than one integrated report. citeturn31view0turn26view0turn32view0turn28view0turn29view0turn21search0turn21search1turn21search2

**On breadth of safety topics, Anthropic also appears strongest.** OpenAI’s GPT-5 card covers a broad range — disallowed content, sycophancy, jailbreaks, prompt injection, hallucinations, deception, health, fairness, bio/chem, cyber, model autonomy, red teaming, and security controls. Google’s public Gemini 3 Pro materials cover CBRN, cyber, harmful manipulation, ML R&D, misalignment, child safety, refusals, mitigations, and external testing. Meta’s Muse Spark report goes deep on catastrophic-risk preparedness, refusals, robustness, behaviour, and hallucination/calibration. Anthropic’s Fable/Mythos 5 card, however, appears to combine all of those frontier-risk domains **plus** wider consumer-safety and behavioural topics — including child safety, mental health, bias/integrity, white-box analyses of internals, and a dedicated **model welfare** section — in a single document. That mix is unusually broad. citeturn27view1turn26view0turn28view0turn29view0turn31view0turn3view0turn21search9

**On depth of empirical detail and red-teaming, Anthropic is very strong, but not uniquely so.** OpenAI’s GPT-5 card is notably detailed on preparedness methodology, expert red teaming for violent attack planning and bioweaponisation, third-party and government red teaming, and security controls. Google’s FSF report is strong on threat modelling and capability-threshold logic, and explicitly references specialist independent external groups. Meta’s Muse Spark report is highly benchmark-heavy and, in preparedness benchmarking alone, rivals or exceeds many public disclosures in empirical density. Anthropic’s comparative advantage is not that others do no serious evidence-gathering; it is that **Anthropic assembles more of it into one place** and spans more safety subdomains simultaneously. citeturn26view0turn28view0turn31view0turn3view0

**On reproducibility and training-data transparency, Anthropic is not unequivocally the leader.** Google’s Gemini 3 Pro model card gives a clearer public summary of training-data categories, filtering, and deployment channels than many older system cards. OpenAI’s o1 card explicitly discusses public, proprietary, and partnership data sources. Ai2’s OLMo 3 is exceptional for releasing the “entire model flow”, including checkpoints, data points, and dependencies; BigScience’s BLOOM remains a landmark in open-science documentation. So if “most comprehensive” were weighted heavily toward **open reproducibility and end-to-end traceability**, open-science groups would have a real claim. Anthropic’s lead is strongest when the criterion is **public safety disclosure about a deployed frontier model**, not maximal openness of the full model-development stack. citeturn29view0turn32view0turn24search0turn20search2turn33view7

**On mitigation specificity and deployment governance, Anthropic again looks unusually detailed.** Anthropic publicly describes concrete classifier-based routing for cyber, biology/chemistry, and distillation-related requests, plus fallback handling via Opus 4.8 and evidence of robustness testing. OpenAI similarly details safe-completions, monitor models, trusted-access mechanisms, and system-level protections in GPT-5. Google’s public materials state the risk framework and high-level mitigations, but provide less public procedural detail in one place. xAI’s Grok 4 model card is explicit about its RMF categories and mitigations, but far shorter. citeturn3view0turn26view0turn28view0turn33view0

The most important challenge to the claim therefore is **not** that another lab obviously published a longer or broader single safety document. The challenge is semantic: some labs publish **packages** of shorter disclosures; some academic groups publish broader **technical transparency** than Anthropic; and some governance reports are broad but not model-specific. Once those categories are separated, Anthropic’s claim becomes much more persuasive. citeturn28view0turn29view0turn24search0turn20search2

## Verdict and confidence

My verdict is:

**The claim is probably true, with one important caveat.**

More precisely:

- **True in the narrow and most natural sense:** if “most comprehensive safety disclosure” means a **public, model-specific system card / safety report / preparedness report from a major AI lab**, then Anthropic’s **Claude Fable 5 & Claude Mythos 5** system card is the strongest candidate I found, and likely the current leader. It is the longest single document in that category, and it combines an unusually wide set of safety domains and mitigation details in one place. citeturn7search1turn31view0turn26view0turn32view0turn28view0turn29view0

- **Too strong if read maximally broadly:** if “published by any AI lab” includes open-science technical reports whose main purpose is not safety disclosure, then the claim becomes contestable. Ai2’s **OLMo 3** and BigScience’s **BLOOM** are not better safety cards, but they are stronger on some transparency and reproducibility dimensions than many commercial-lab safety disclosures. citeturn24search0turn20search2

- **The “152 figures” portion should be qualified:** I would state it as **“319 pages; 152 embedded visuals/illustrations by PDF-object count”** rather than as an unqualified formal figure count, because Anthropic does not appear to publish “152 figures” as a declared bibliographic attribute. citeturn7search1turn9search0turn10search0

**Confidence level:** **moderate-high** overall. My confidence is **high** on the document’s existence, date, title, and page count; **moderate** on the “152 figures” wording because it is counting-method dependent; and **moderate-high** on the final “most comprehensive” verdict because it depends on inclusion rules, though under standard model-safety-disclosure rules Anthropic looks clearly ahead. citeturn7search1turn21search13turn31view0turn26view0turn32view0turn28view0turn29view0

## Open questions and uncertainties

The evidence is strong, but a few uncertainties remain.

- **Figure counts are not standardised across labs.** Anthropic’s “152” is reproducible via one defensible method, but not obviously the only one. Other reports also mix numbered figures, tables, diagrams, icons, and uncaptioned visuals. citeturn7search1turn10search0
- **Package-versus-document comparisons are imperfect.** Google DeepMind and OpenAI often distribute safety information across multiple documents, while Anthropic tends to consolidate more into one system card. That makes “single most comprehensive document” easier for Anthropic to win than “single most comprehensive public disclosure package.” citeturn28view0turn29view0turn26view0turn32view1
- **Microsoft and Mistral are hard to compare directly.** Microsoft’s most public materials are governance-led reports or Azure transparency notes, while Mistral’s public artefacts are largely policy/compliance pages rather than deep model system cards. citeturn15search3turn15search8turn18search1turn18search3
- **Some public versions differ slightly across hosting channels.** For example, official CDN and arXiv versions of OpenAI system cards can differ slightly in pagination, though not enough to change the comparative conclusion. citeturn26view0turn32view0turn12search0turn11search8
