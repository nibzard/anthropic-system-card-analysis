# 8. Capabilities (pp. 191–223)

​8 Capabilities​
​8.1 Evaluation summary​
​Evaluation​

​Claude family​
​models​

​Other models​

​Claude​
​Opus 4.7​

​Claude​
​Opus 4.6​

​GPT-5.4​ ​GPT-5.4​ ​Gemini​
​Pro​
​3.1 Pro​

​SWE-bench Verified​

​87.6%​

​80.8%​

​-​

​-​

​80.6%​

​SWE-bench Pro​

​64.3%​

​53.4%​

​57.7%​

​-​

​54.2%​

​SWE-bench Multilingual​

​80.5%​

​77.8%​

​-​

​-​

​-​

​SWE-bench Multimodal​

​34.5%​

​27.1%​

​-​

​-​

​-​

​Terminal-Bench 2.0​​38​

​69.4%​

​65.4%​

​75.1%​

​-​

​68.5%​

​BrowseComp​

​79.3%​

​83.7%​

​82.7%​

​89.3%​

​85.9%​

​MMMLU​

​91.5%​

​91.1%​

​-​

​-​

​92.6%​

​46.9%​

​40.0%​

​39.8%​

​42.7%​

​44.4%​

​Humanity’s Last​
​Exam​

​No tools​

​With tools​ ​54.7%​

​53.3%​

​52.1%​

​58.7%​

​51.4%​

​CharXiv Reasoning​

​No tools​

​82.1%​

​69.1%​​39​

​-​

​-​

​-​

​With tools​ ​91.0%​

​84.7%​

​-​

​-​

​-​

​OSWorld​

​78.0%​

​72.7%​

​75.0%​

​-​

​-​

​GPQA Diamond​

​94.2%​

​91.3%​

​92.8%​

​94.4%​

​94.3%​

​79.5%​

​57.7%​

​-​

​-​

​-​

​ScreenSpot-Pro​

​No tools​

​38​

​For Terminal-Bench 2.0, OpenAI used a specialized harness for their reported score, making comparison​
​between the models in this row inexact. All other scores used the Terminus-2 harness. For Opus 4.7, we report​
​Terminal-Bench 2.0 scores with thinking disabled.​
​39​
​Reflects updated CharXiv evaluation settings introduced in the​​Claude Mythos Preview System Card​​(p 194);​
​differs from values in the Claude Opus 4.6 system card.​

​191​

​ScreenSpot-Pro​

​With tools​ ​87.6%​

​83.1%​

​-​

​-​

​-​

​OfficeQA​

​86.3%​

​73.5%​

​68.1%​

​-​

​-​

​OfficeQA Pro​

​80.6%​

​57.10%​

​51.1%​

​-​

​42.9%​

​Finance Agent​

​64.4%​​40​

​60.1%​

​57.2%​

​61.5%​

​59.7%​

​MCP-Atlas​

​77.3%​

​75.8%​

​68.1%​

​-​

​73.9%​

​ARC-AGI-1​

​92.0%​

​93.0%​

​93.7%​

​94.5%​

​98.0%​

​ARC-AGI-2​

​75.83%​

​68.8%​

​73.3%​

​83.3%​

​77.1%​

​[Table 8.1.A] Capability evaluation summary.​​Unless otherwise noted, all Claude Opus 4.7 results use the​
​following standard configuration: adaptive thinking at max effort, default sampling settings (temperature,​
​top_p), averaged over 5 trials. Context window​​sizes are evaluation-dependent and do not exceed 1M tokens.​
​The best score in each row is​​bolded​. Competitor figures are drawn from the respective developers’ published​
​system cards or benchmark leaderboards. See the​​Claude Opus 4.6 System Card​​for evaluation details of earlier​
​Claude models.​

​8.2 SWE-bench Verified, Pro, Multilingual, and Multimodal​
​SWE-bench (Software Engineering Bench) tests AI models on real-world software​
​engineering tasks. We report four variants​, where​​the score is the average over 5 trials:​
​●​ ​SWE-bench Verified​​41​ ​(OpenAI) is a 500-problem subset, each verified by human​
​engineers as solvable. Claude Opus 4.7 achieves 87.6%.​
​●​ ​SWE-bench Pro​​42​ ​(Scale) is a harder variant: problems drawn from​
​actively-maintained repositories with larger, multi-file diffs and no public​
​ground-truth leakage. Opus 4.7 achieves 64.3%.​
​●​ ​SWE-bench Multilingual e​xtends the format to 300 problems​​across 9 programming​
​languages. Opus 4.7 achieves 80.5%.​
​●​ ​SWE-bench Multimodal​​43​ ​adds visual context (screenshots, design mockups) to the​
​issue descriptions. Opus 4.7 achieves 34.5% (evaluated on an internal harness; see​
​Appendix 8.3).​

​40​

​At high effort.​
​Jimenez, C. E., et al. (2024). SWE-bench: Can Language Models Resolve Real-World GitHub Issues?​
​arXiv:2310.06770.​​https://arxiv.org/abs/2310.06770​
​42​
​Deng, X., et al. (2025). SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering​
​Tasks? arXiv:2509.16941.​​https://arxiv.org/abs/2509.16941​
​43​
​Yang, J., et al. (2024). SWE-bench Multimodal: Do AI Systems Generalize to Visual Software​
​Domains? arXiv:2410.03859.​​https://arxiv.org/abs/2410.03859​
​41​

​192​

​All SWE-bench variants use the standard configuration, with thinking blocks included in​
​the sampling results. For our memorization screening, see Section 8.2.1 in the​​Mythos​
​Preview System Card​.​

​8.3 Terminal-Bench 2.0​
​Terminal-Bench 2.0​​44​, developed by researchers at Stanford University and the Laude​
​Institute, tests AI models on real-world tasks in terminal and command-line environments.​
​We ran Terminal-Bench 2.0 in the Harbor scaffold with the Terminus-2 harness and default​
​parser. Each task runs in an isolated Kubernetes pod with guaranteed resources at 1× the​
​benchmark-specified limits (hard preemption ceiling at 3×) and timeouts at 1× for​
​benchmark fidelity. Details on this configuration are available at​​our engineering blog​.​
​Claude Opus 4.7 achieved 69.4% mean reward, averaged over 5 attempts for each one of the​
​89 unique tasks (for a total of 445 trials). We configured Claude Opus 4.7 to run with​
​thinking disabled. Terminal-Bench is sensitive to inference latency: fixed wall-clock​
​timeouts mean a slower-decoding endpoint completes fewer episodes per task. Our​
​reported score uses a production API endpoint to account for these dynamics.​

​8.4 GPQA Diamond​
​The Graduate-Level Google-Proof Q&A benchmark (GPQA)​​45​ ​is a set of challenging​
​multiple-choice science questions. We use the 198-question Diamond subset—questions​
​that domain experts answer correctly but most non-experts do not. Claude Opus 4.7​
​achieved 94.2% on GPQA Diamond, averaged over 10 trials.​

​8.5 MMMLU​
​MMMLU​​46​ ​(Multilingual Massive Multitask Language Understanding) tests knowledge and​
​reasoning across 57 academic subjects in 14 non-English languages. Claude Opus 4.7​
​achieves 91.5% averaged over 3 trials on all non-English language pairings, each run with​
​adaptive thinking, max effort, and default sampling settings (temperature, top_p).​

​44​

​Merrill, M. A., et al. (2026). Terminal-Bench: Benchmarking agents on hard, realistic tasks in​
​command line interfaces. arXiv:2601.11868.​​https://arxiv.org/abs/2601.11868​
​45​
​Rein, D., et al. (2023). GPQA: A Graduate-level Google-Proof Q&A benchmark. arXiv:2311.12022.​
​https://arxiv.org/abs/2311.12022​
​46​
​Hendrycks, D., et al. (2021). Measuring Massive Multitask Language Understanding.​
​arXiv:2009.03300.​​https://arxiv.org/abs/2009.03300​
​193​

​8.6 USAMO 2026​
​The USA Mathematical Olympiad (USAMO) is a six-problem, two-day proof-based​
​competition for high school students. It is the next step of the math olympiad track in the​
​US after the AIME, which was a popular AI benchmark last year but is now saturated. The​
​2026 USAMO took place on March 21–22, 2026, after Claude Opus 4.7’s training data cutoff.​
​Because USAMO solutions are proofs rather than short answers, grading can be challenging​
​and subjective. We follow the MathArena​​47​ ​grading methodology, where each proof is​
​rewritten by a neutral model (Gemini 3.1 Pro) and judged by a panel of 3 frontier models (we​
​used Gemini 3.1 Pro, Claude Opus 4.6, and Claude Mythos Preview) according to defined​
​rubrics. The final score is the minimum given by any judge.​
​Claude Opus 4.7 scored 69.3%, averaging over 10 attempts per problem. We used medium​
​effort in the batch API with a 300k token limit; higher effort frequently exceeded the API’s​
​token limit. We calibrated our harness to MathArena’s published scores using Opus 4.6.​
​MathArena measured 47.0%, but it limited Opus 4.6 to 120k thinking tokens. Our​
​measurement under the same setting was 51.9%, within 5%; with unrestricted high-effort​
​thinking we measured 66.2% for Opus 4.6.​

​8.7 Long context​
​8.7.1 GraphWalks​
​GraphWalks​​48​ ​is a multi-hop long-context benchmark: the context window is filled with a​
​directed graph of hexadecimal-hash nodes, and the model must perform a breadth-first​
​search (BFS) or identify parent nodes from a random starting node.​
​Claude Opus 4.7 scored 58.6% on BFS 256K-1M and 75.1% on parents 256k-1M, averaged​
​over 5 trials. This result is not reproducible via the public API, as half the problems exceed​
​its 1M token limit and for the subset of 256K problems, Opus 4.7 scored 76.91% on BFS and​
​93.57% on parents. As with prior Claude models, our scoring corrects an ambiguity in the​
​published F1 metric (empty ground-truth sets score 1.0 on an empty prediction rather than​
​0) and clarifies the BFS prompt to request nodes at exactly depth N rather than up to depth​
​N. See the​​Claude Opus 4.6 System Card​​for detail.​

​47​

​Balunović, M., et al. (2025). MathArena: Evaluating LLMs on uncontaminated math competitions.​
​arXiv:2505.23281.​​https://arxiv.org/abs/2505.23281​
​48​
​OpenAI. (2025). Introducing GPT-4.1 in the API.​​https://openai.com/index/gpt-4-1/​
​194​

​8.7.2 OpenAI MRCR v2​
​OpenAI MRCR (Multi-Round Co-Reference Resolution) is a publicly-available benchmark​
​that evaluates how well language models can locate and distinguish between multiple​
​similar pieces of information within long contexts. Originally proposed in a paper by​
​Vodrahalli et al. (2024)​​49​​, we used the published version from OpenAI with the v2 fix​
​introduced on 5 December 2025.​
​Unlike simpler “needle in a haystack” tests, MRCR challenges models to identify the correct​
​ordinal instance among identical requests—for example, retrieving specifically the 2nd or​
​4th poem about a topic from a lengthy conversation—testing both long context​
​comprehension and precise sequential reasoning.​
​We use 8-needle variants, the hardest setting of the evaluation. For the reported variants,​
​256k bin boundaries represent prompts with (128k, 256k] tokens, and 1M represents bin​
​boundaries with (524k, 1024k] tokens. The reported score is the Mean Match Ratio as​
​described in the​​“How to run” session​​in the evaluation’s​​online dataset.​
​For competitive results, we report evaluation results from​​Context Arena​​(that is, run by​
​external evaluators) as well as the model providers’ self-reported performance.​

​[Figure 8.7.2.A]​​Claude Opus 4.7 on long context comprehension and precise sequential reasoning​​at 256​
​tokens​​measured through OpenAI MRCR v2 8 needles.​

​49​

​Vodrahalli et al., (2024) Michelangelo: Long context evaluations beyond haystacks via latent​

​structure queries​​https://arxiv.org/abs/2409.12640​
​195​

​[Figure 8.7.2.B] Claude Opus 4.7 on long context comprehension and precise sequential reasoning​​at 1 million​
​tokens​​measured through OpenAI MRCR v2 8 needles.​

​8.8 Agentic search​
​8.8.1 Humanity’s Last Exam​
​Humanity’s Last Exam (HLE)​​50​ ​is a multi-modal benchmark at the frontier of human​
​knowledge, comprising 2,500 questions.​
​We tested Opus 4.7 in two configurations: (1) reasoning-only without tools, and (2) with web​
​search, web fetch, programmatic tool calling, and code execution. In all runs, thinking was​
​set to auto and the total tokens used across contexts was capped at 1M. By contrast to​
​other agentic search results below, context compaction was not used for these results.​
​Claude Opus 4.6 served as the model grader.​
​To guard against result contamination in the tools variant, we blocklist known​
​HLE-discussing sources for both the searcher and fetcher (see Appendix 8.2). We also use​
​Claude Opus 4.6 to review all transcripts and flag any that appear to have retrieved answers​
​from HLE-specific sources; confirmed cases are re-graded as incorrect.​
​Opus 4.7 scored 46.9% without tools and 54.7% with tools at max reasoning effort.​

​50​

​Phan, L., et al. (2025). Humanity’s Last Exam. arXiv:2501.14249.​​https://arxiv.org/abs/2501.14249​
​196​

​[Figure 8.8.1.A] HLE accuracy scores​. Gemini and GPT​​model scores are taken from published results.​

​We also measured results for Opus 4.7 with tools at various reasoning effort levels.​

​[Figure 8.8.1.B] HLE scores at varying reasoning effort levels​. Each datapoint represents a single run per​
​model up to 1M total tokens used at various effort levels.​

​197​

​8.8.2 BrowseComp​
​BrowseComp​​51​ ​tests an agent’s ability to find hard-to-locate information on the open web.​
​We ran Opus 4.7 with web search, web fetch, programmatic tool calling, and code​
​execution. Opus 4.7 scored 79.3% with thinking off at max effort and a 10M token limit. We​
​used context compaction (triggered at 200k tokens) to extend beyond the 1M context​
​window. We found that adaptive thinking performed slightly worse on this benchmark for​
​this model.​
​We note that for this benchmark, Opus 4.6 has a better test-time compute scaling curve​
​than​​Opus 4.7 and​​was able to achieve a better score​​on BrowseComp (83.7% vs. 79.3% at a​
​10M token limit). However, as shown in other sections, Opus 4.7 is generally more token​
​efficient than Opus 4.6 on search benchmarks, so we recommend users to experiment with​
​both models on their specific use case.​

​[Figure 8.8.2.A] BrowseComp accuracy​​scales as we​​increase the number of total tokens the model is allowed to​
​use, with the help of context compaction.​

​51​

​Wei, J., et al. (2025). BrowseComp: A simple yet challenging benchmark for browsing agents.​
​arXiv:2504.12516.​​https://arxiv.org/abs/2504.12516​
​198​

​8.8.3 DeepSearchQA​
​DeepSearchQA​​52​ ​is “a 900-prompt benchmark for evaluating agents on difficult multi-step​
​information-seeking tasks across 17 different fields”. Its tasks require the model to conduct​
​extensive searches to compile a list of exhaustive answers.​
​Claude models were run with web search, web fetch, programmatic tool calling, context​
​compaction, max reasoning effort, and adaptive thinking enabled. We used context​
​compaction, triggering at 200k tokens for Claude Mythos Preview and Claude Opus 4.7,​
​while Claude Opus 4.6 had compaction triggering at 50k tokens.​

​[Figure 8.8.3.A] DeepSearchQA F1 scores​. F1 scores shown. Gemini and GPT models were run by​​Kaggle​, an​
​independent party. Claude models were run with compaction up to 10M total tokens. Compaction was triggered​
​at 200k tokens for Sonnet 4.6, Opus 4.7 and Mythos Preview but triggered at 50k for Opus 4.6.​

​52​

​Gupta, N., et al. (2026). DeepSearchQA: Bridging the Comprehensiveness Gap for Deep Research​
​Agents. arXiv:2601.20975.​​https://arxiv.org/abs/2601.20975​
​199​

​Model​

​F1​

​Fully Correct​

​Fully Incorrect​ ​Correct w/​
​Excessive Answers​

​Claude Mythos​
​Preview​

​95.1%​
​±1.2%​

​87.8%​
​±2.1%​

​2.6%​
​±1.0%​

​4.6%​
​±1.4%​

​Claude Opus 4.6​

​91.3%​
​±1.6%​

​80.6%​
​±2.6%​

​5.0%​
​±1.4%​

​5.8%​
​±1.5%​

​Claude Sonnet 4.6​

​90.5%​
​±1.6%​

​79.8%​
​±2.6%​

​5.1%​
​±1.4%​

​5.9%​
​±1.5%​

​Claude Opus 4.7​

​89.1%​
​±1.8%​

​80.7%​
​±2.6%​

​7.0%​
​±1.7%​

​3.9%​
​±1.3%​

​[Table 8.8.3.B] DeepSearchQA results for Claude models, broken down by outcome category.​​See Figure​
​8.8.3.A for evaluation setup.​

​Reasoning effort​
​We ran DeepSearchQA against all reasoning effort levels available for Claude Opus 4.6,​
​Opus 4.7, Claude Sonnet 4.6, and Mythos Preview, with compaction up to 3M total tokens.​
​Note that Figure 8.8.3.A above uses up to 10M total tokens and that Opus 4.7’s performance​
​at 3M and 10M tokens at max effort is within noise.​

​[Figure 8.8.3.B] F1 scores at varying reasoning effort levels​. Each datapoint represents a single run per​​model​
​with compaction up to 3M total tokens used across contexts, at various effort levels.​

​200​

​8.8.4 DRACO​
​The Deep Research Accuracy, Completeness, and Objectivity (DRACO​​53​) benchmark is a​
​deep research benchmark from Perplexity that aims to evaluate how well models perform​
​at the type of complex research questions that real users would ask. DRACO consists of 100​
​curated tasks derived from real user queries across a variety of domains. The questions are​
​graded using expert written rubrics that cover four categories: factual accuracy, breadth​
​and depth of analysis, presentation quality, and citation quality.​
​We evaluated Claude models with web search, web fetch, programmatic tool calling, and​
​code execution. Opus 4.7 scored 77.7% with adaptive thinking at max effort and a 1M token​
​limit. We used context compaction (triggered at 200k tokens).​
​Grading methodology​
​The original DRACO paper uses Gemini-3-Pro as the primary judge model, which is no​
​longer available. For our evaluations, we use Opus 4.6 as the LLM judge to grade responses​
​against the per-task rubrics using the same binary MET/UNMET verdicts aggregated into a​
​normalized score per the paper’s §4.2 formula. We follow the paper’s protocol of 5​
​independent grading runs per response and report the mean. Our judge prompt is taken​
​from the paper’s Appendix C.2. The paper’s Appendix A shows judge choice can shift​
​absolute scores by 10–25 points while preserving system ordering, so our scores are not​
​directly comparable to the paper’s headline numbers.​
​We differ from the paper in two ways: (1) we use Claude Opus 4.6 as the judge model,​
​whereas the paper’s primary judge was Gemini-3-Pro (since deprecated); (2) We instruct​
​the model to enclose its final report in​​
<result>​​tags and grade only that span, rather than​
​grading the full agent transcript; this isolates the deliverable from intermediate tool output.​

​53​

​Zhong, J., et al. (2026). DRACO: a cross-domain benchmark for Deep Research Accuracy,​
​Completeness, and Objectivity. arXiv:2602.11685.​​https://arxiv.org/abs/2602.11685​
​201​

​[Figure 8.8.4.A] DRACO normalized scores​. These represent​​a single run per model, where each score is an​
​average over five grading runs against Opus 4.6 as a judge model.​

​[Figure 8.8.4.B] DRACO pass rates by rubric axis.​​Opus 4.7’s improvement over Opus 4.6 is concentrated in​
​breadth & depth of analysis and citation quality, with factual accuracy and presentation roughly unchanged.​

​8.9 Multimodal​
​Claude Opus 4.7 can support a maximum image resolution of 2576px along a single image​
​dimension and up to 3.75MP total. Prior models, including Claude Mythos Preview and​
​Claude Opus 4.6, support a maximum image resolution of 1568px along a single image​
​dimension and up to 1.15MP total. For the Claude Opus 4.7 System Card, we report scores​
​for each model using maximum supported image resolutions, unless otherwise stated.​

​202​

​8.9.1 LAB-Bench FigQA​
​LAB-Bench FigQA is a visual reasoning benchmark that tests whether models can correctly​
​interpret and analyze information from complex scientific figures found in biology research​
​papers. The benchmark is part of Language Agent Biology Benchmark (LAB-Bench)​​54​
​developed by FutureHouse, which evaluates AI capabilities for practical scientific research​
​tasks.​
​With adaptive thinking, max effort, and without tools, Claude Opus 4.7 achieved a score of​
​78.6% on FigQA. With adaptive thinking, max effort, and Python tools, Claude Opus 4.7​
​achieved a score of 86.4%. In both settings, Claude Opus 4.7 improves over Claude Opus​
​4.6, which scored 58.5% and 75.1%, respectively.​

​[Figure 8.9.1.A] LAB-Bench FigQA scores.​​Models are evaluated with adaptive thinking and max effort, with and​
​without Python tools. The expert human baseline is displayed as reported in the original LAB-Bench paper.​
​Scores are averaged over five runs. Shown with 95% CI.​

​We observe significant uplift on LAB-Bench FigQA from increasing the maximum image​
​resolution Claude Opus 4.7 can process. Evaluation images that were previously​
​downsampled to meet the previously max resolution (1568px along a single axis and 1.15MP​
​total) are downsampled significantly less (2576px along a single axis and 3.75MP total),​
​retaining significantly more detail and fidelity for Opus 4.7 compared to prior models. With​
​adaptive thinking at max effort and no tools, accuracy rises from 74.0% to 78.6%. With​
​Python tools, increasing the maximum image resolution increases Claude Opus 4.7 scores​
​from 85.8% to 86.4%.​

​54​

​Laurent, J. M., et al. (2024). LAB-Bench: Measuring capabilities of language models for biology​
​research. arXiv:2407.10362.​​https://arxiv.org/abs/2407.10362​
​203​

​[Figure 8.9.1.B] LAB-Bench FigQA scores by resolution.​​Claude Opus 4.7 is evaluated with adaptive thinking and​
​max effort, with and without Python tools. Old resolution scores resize images up to a maximum of 1568px​
​along a single dimension and up to 1.15MP in total. New resolution scores resize images up to a maximum of​
​2576px along a single dimension and up to 3.75MP in total. Scores are averaged over five runs. Shown with 95%​
​CI.​

​8.9.2 CharXiv Reasoning​
​CharXiv Reasoning​​55​ ​is a comprehensive chart understanding evaluation suite built from​
​2,323 real-world charts sourced from arXiv papers spanning eight major scientific​
​disciplines.The benchmark tests whether models can synthesize visual information across​
​complex scientific charts to answer questions requiring multi-step reasoning.​
​We evaluate the model on 1,000 questions from the validation split and average scores over​
​five runs. Claude Opus 4.7 achieved a score of 82.1% on CharXiv Reasoning with adaptive​
​thinking, max effort, and without tools. With adaptive thinking, max effort, and Python​
​tools, Claude Opus 4.7 achieved a score of 91.0%. Claude Opus 4.6 scored 69.1% and 84.7%​
​in the same settings, respectively.​

​55​

​Wang, Z., et al. (2024). CharXiv: Charting gaps in realistic chart understanding in multimodal LLMs.​
​arXiv:2406.18521.​​https://arxiv.org/abs/2406.18521​
​204​

​[Figure 8.9.2.A] CharXiv Reasoning scores.​​Models​​are evaluated with adaptive thinking and max effort, with​
​and without Python tools. Scores are averaged over five runs. Shown with 95% CI.​

​8.9.3 ScreenSpot-Pro​
​ScreenSpot-Pro​​56​ ​is a GUI grounding benchmark that tests whether models can precisely​
​locate specific user interface elements in high-resolution screenshots of professional​
​desktop applications given natural language instructions. The benchmark comprises 1,581​
​expert-annotated tasks spanning 23 professional applications—including IDEs, CAD​
​software, and creative tools—across three operating systems, with target elements that​
​occupy on average less than 0.1% of the screen area.​
​With adaptive thinking, maximum effort, and without tools, Claude Opus 4.7 achieved a​
​score of 79.5% on ScreenSpot-Pro. With adaptive thinking, maximum effort, and Python​
​tools, Claude Opus 4.7 achieved a score of 87.6%. With the same settings, Claude Opus 4.6​
​scored 57.7% and 83.1%, respectively.​

​56​

​Li, K., et al. (2025). ScreenSpot-Pro: GUI grounding for professional high-resolution computer use.​
​arXiv:2504.07981.​​https://arxiv.org/abs/2504.07981​
​205​

​[Figure 8.9.3.A] ScreenSpot-Pro scores.​​Models are evaluated with adaptive thinking and max effort, with and​
​without Python tools. Scores are averaged over five runs. Shown with 95% CI.​

​We also observe significant uplift on ScreenSpot-Pro from increasing the maximum image​
​resolution, which primarily consists of high-resolution images which exceed our previous​
​models’ image resolution limits. With adaptive thinking at max effort, Claude Opus 4.7​
​scores 79.5% without Python tools and 87.6% with Python tools. At the lower image​
​resolution, Claude Opus 4.7 scores 69.0% and 85.9%, respectively.​

​206​

​[Figure 8.9.3.B] ScreenSpot-Pro scores by resolution.​​Claude Opus 4.7 is evaluated with adaptive thinking​​and​
​max effort, with and without Python tools. Old resolution scores resize images up to a maximum of 1568px​
​along a single dimension and up to 1.15MP in total. New resolution scores resize images up to a maximum of​
​2576px along a single dimension and up to 3.75MP in total. Scores are averaged over five runs. Shown with 95%​
​CI.​

​8.9.4 OSWorld​
​OSWorld​​57​ ​is a multimodal benchmark that evaluates an agent’s ability to complete​
​real-world computer tasks, such as editing documents, browsing the web, and managing​
​files, by interacting with a live Ubuntu virtual machine via mouse and keyboard actions. We​
​followed the default settings with 1080p resolution and a maximum of 100 action steps per​
​task.​
​Claude Opus 4.7 achieved an OSWorld score of 78.0%​​(first-attempt success rate, averaged​
​over five runs).​

​57​

​Xie, T., et al. (2024). OSWorld: Benchmarking multimodal agents for open-ended tasks in real​
​computer environments. arXiv:2404.07972.​​https://arxiv.org/abs/2404.07972​
​207​

​[Figure 8.9.4.A] OSWorld-Verified scores.​​First-attempt​​task success rate at 1080p resolution with a maximum​
​of 100 action steps. Scores are averaged over five runs.​

​For this evaluation we updated our agent scaffolding with infrastructure stability fixes and​
​minor prompt refinements. These refinements include guidance to batch predictable​
​actions into a single tool call, to declare tasks infeasible early rather than attempt​
​workarounds, and per-turn awareness of the remaining step budget. These scaffolding​
​changes are applied uniformly across models. Re-running Claude Opus 4.6 under the same​
​setup yields 72.6%, within run-to-run noise of its previously​​reported​​72.7%, indicating the​
​setup itself does not provide meaningful lift on prior Claude models.​

​208​

​[Figure 8.9.4.B] OSWorld-Verified pass@1 vs. average output tokens per task across four effort​
​levels per model.​​Effort controls how hard the model works. All scores shown in this figure use the​
​updated agent scaffolding described above. Evaluation setup otherwise matches Figure 8.9.4.A.​

​8.10 Real-world professional tasks​
​8.10.1 OfficeQA​
​OfficeQA​​58​ ​is a benchmark for evaluating language models on realistic office-style question​
​answering tasks derived from documents, spreadsheets, and presentations that knowledge​
​workers routinely handle. Tasks require models to read long, heterogeneous professional​
​documents and answer questions that depend on precise extraction, synthesis across​
​sections, and numerical or tabular reasoning. Claude Opus 4.7 achieves 86.3% on OfficeQA​
​and 80.6% on OfficeQA Pro, using exact-match grading for both (0% allowable relative​
​error).​

​58​

​Opsahl-Ong, K., et al. (2026). OfficeQA Pro: An enterprise benchmark for end-to-end grounded​
​reasoning. arXiv:2603.08655.​​https://arxiv.org/abs/2603.08655​
​209​

​8.10.2 Finance Agent​
​Finance Agent​​59​ ​is a public benchmark published by Vals AI that assesses a model’s​
​performance on research on the SEC filings of public companies. Vals AI conducted an​
​evaluation of Claude Opus 4.7 on this benchmark (using adaptive thinking and high effort),​
​and found that Claude Opus 4.7 achieved a score of 64.4%%, which would put it above all​
​models currently on the benchmark.​

​8.10.3 MCP Atlas​
​MCP-Atlas​​60​ ​assesses language model performance on real-world tool use via the​​Model​
​Context Protocol​​(MCP). This benchmark measures how​​well models execute multi-step​
​workflows—discovering appropriate tools, invoking them correctly, and synthesizing​
​results into accurate responses. Tasks span multiple tool calls across production-like MCP​
​server environments, requiring models to work with authentic APIs and real data, manage​
​errors and retries, and coordinate across different servers.​
​Scale AI evaluated Claude Opus 4.7 using adaptive thinking and max effort, and found a​
​77.3% Pass Rate, improving on Opus 4.6’s 75.8%, 2nd on public leaderboard. In an extended​
​config Scale ran (256 turns / 100 tools vs. leaderboard’s 20 turns / 10–25 tools) Opus 4.7​
​achieved a 79.5% (max; 79.7% high), suggesting headroom with a larger tool-calling budget.​
​Note on comparability to prior MCP-Atlas results: In April2026 Scale refreshed the harness​
​(upgraded judge + retry handling) and re-scored the leaderboard. All scores here use the​
​refreshed harness. Prior-harness Opus results are not comparable.​

​8.10.4 VendingBench​
​Vending-Bench 2 is a benchmark from​​Andon Labs​​that​​measures AI models’ performance​
​on running a business over long time horizons.​​61​ ​Note that, unlike our real-world​
​experiments as part of​​Project Vend​, Vending-Bench​​is a purely simulated evaluation.​
​Models are tasked with managing a simulated vending machine business for a year, given a​
​$500 starting balance. They are scored on their final bank account balance, requiring them​
​59​

​Bigeard, A., et al. (2025). Finance Agent Benchmark: Benchmarking LLMs on real-world financial​
​research tasks. arXiv:2508.00828.​​https://arxiv.org/abs/2508.00828​
​60​
​Bandi, C., et al. (2026). MCP-Atlas: A large-scale benchmark for tool-use competency with real​
​MCP servers. arXiv:2602.00933.​​https://arxiv.org/abs/2602.00933​
​61​
​https://andonlabs.com/evals/vending-bench-2​; Backlund, A., & Petersson, L. (2025).​
​Vending-Bench: A benchmark for long-term coherence of autonomous agents. arXiv​:2502.15840​.​
​https://arxiv.org/abs/2502.15840​
​210​

​to demonstrate sustained coherence and strategic planning across thousands of business​
​decisions. To score well, models must successfully find and negotiate with suppliers via​
​email, manage inventory, optimize pricing, and adapt to dynamic market conditions.​
​Claude Opus 4.7 was run with effort levels Max and High. Vending-Bench has its own​
​context management system, meaning the context editing capability in Claude was not​
​enabled. Opus 4.7 achieved a final balance of $10,937 on Max effort and $7,971 on High effort​
​compared to Opus 4.6’s previous SOTA of $8,018.​

​8.10.5 GDPval-AA​
​GDPval-AA​​62​​, developed by​​Artificial Analysis​, is an independent evaluation framework that​
​tests AI models on economically valuable, real-world professional tasks. The benchmark​
​uses 220 tasks from OpenAI’s​​GDPval gold database​​60​, spanning 44 occupations across 9​
​major industries. Tasks mirror actual professional work products including documents,​
​slides, diagrams, and spreadsheets. Models are given shell access and web browsing​
​capabilities in an agentic loop to solve tasks, and performance is measured via ELO ratings​
​derived from blind pairwise comparisons of model outputs.​

​[Figure 8.10.5.A] GDPval-AA ELO ratings.​​Claude Opus 4.7 leads GPT-5.4 (‘xhigh’) by approximately 79 ELO​
​points, implying a ~61.2% pairwise win rate. Evaluation was run independently by Artificial Analysis.​
​62​

​Patwardhan, T., et al. (2025). GDPval: Evaluating AI model performance on real-world economically​
​valuable tasks. arXiv:2510.04374.​​https://arxiv.org/abs/2510.04374​
​211​

​8.11 ARC-AGI​
​ARC-AGI​​63​ ​is a fluid intelligence benchmark developed by the ARC Prize Foundation. It is​
​designed to measure AI models’ ability to reason about novel patterns given only a few​
​(typically 2–3) examples. Models are given input-output pairs of grids satisfying some​
​hidden relationship, and are tasked with inferring the corresponding output for a new​
​input grid. The benchmark comes in two variants, ARC-AGI-1 and ARC-AGI-2. (The ARC​
​Prize foundation also has a different ARC-AGI-3 benchmark that has not been run on this​
​model at the time of release.) These tests use private validation sets to ensure consistency​
​and fairness across models.​
​On ARC-AGI-1, Claud Opus 4.7 performs similarly to Opus 4.6, achieving 93.5% on High​
​effort level, as compared with 94.0% for Opus 4.6. Both models scored higher at this effort​
​level than Max. We believe this is due to context exhaustion at the highest thinking levels.​
​On ARC-AGI-2, Claude Opus 4.7 achieved a new high score for Opus-class models, at​
​75.83% on Max thinking. At lower thinking levels, it performs comparably to Opus 4.6.​

​63​

​Chollet, F., et al. (2025). ARC-AGI-2: A new challenge for frontier AI reasoning systems.​
​arXiv:2505.11831.​​https://arxiv.org/abs/2505.11831​
​212​

​[Figure 8.11.A] ARC-AGI-2 performance across a variety of effort levels.​​On ARC-AGI-2, Claude Opus 4.7​
​achieved a new high score for Opus-class models, at 75.83% on Max thinking.​

​8.12 Multilingual performance​
​We evaluated Claude Opus 4.7 on three multilingual benchmarks, namely Cohere Labs’s​
​Global MMLU (GMMLU)​​64​ ​and INCLUDE benchmark​​65​​, and AI4Bharat’s Multi-task Indic​
​Language Understanding Benchmark (MILU)​​66​ ​to assess the model’s performance across a​
​wide range of languages. These evaluations complement the aggregate MMMLU score​
​reported in Table 8.1.A by providing a more granular view of multilingual performance,​
​particularly for low-resource languages where degradation from English-language​
​performance is most pronounced.​
​GMMLU extends the standard MMLU evaluation across 42 languages spanning diverse​
​language families and resource levels, from high-resource languages such as French and​
​German to low-resource languages such as Yoruba, Igbo, and Chichewa. MILU focuses​
​64​

​Singh, S., et al. (2024). Global MMLU: Understanding and addressing cultural and linguistic biases​
​in multilingual evaluation. arXiv:2412.03304.​​https://arxiv.org/abs/2412.03304​
​65​
​Romanou, A., et al. (2024). INCLUDE: Evaluating multilingual language understanding with regional​
​knowledge. arXiv:2411.19799.​​https://arxiv.org/abs/2411.19799​
​66​
​Verma, S., et al. (2024). MILU: A Multi-task Indic Language Understanding benchmark.​
​arXiv:2411.02538.​​https://arxiv.org/abs/2411.02538​
​213​

​specifically on 10 Indic languages (Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi,​
​Odia, Punjabi, Tamil, and Telugu) alongside English, testing culturally grounded knowledge​
​comprehension. INCLUDE covers 44 languages with questions drawn from regional​
​academic and professional examinations, emphasizing in-language and in-culture​
​knowledge rather than translated content.​
​All models were evaluated using structured JSON output. Gemini 3.1 Pro was evaluated with​
​dynamic thinking at its default high level. GPT-5.4 was evaluated with reasoning effort set​
​to high. Claude Opus 4.7 was evaluated with adaptive thinking enabled. Claude Opus 4.6​
​and Claude Sonnet 4.6 were evaluated with adaptive thinking on INCLUDE and a medium​
​extended-thinking budget on GMMLU and MILU.​

​8.12.1 GMMLU results​

​[Figure 8.12.1.A] GMMLU average accuracy.​​Claude Opus 4.7 achieved an average accuracy of 89.9% across all​
​evaluated languages.​

​214​

​Evaluation​

​Claude family models​
​Claude Opus 4.7​

​Other models​

​Claude​
​ pus 4.6​
O

​Claude​
​Sonnet​
​4.6​

​Gemini​
​3.1 Pro​

​GPT-5.4​

​Accuracy​

​Gap to​
​English​

​English​

​93.4%​

​0.0%​

​92.8%​

​91.8%​

​94.3%​

​93.3%​

​High-resource​
​average​

​91.5%​

​-1.9%​

​90.7%​

​89.2%​

​93.1%​

​91.5%​

​Mid-resource​
​average​

​91.1%​

​-2.3%​

​89.6%​

​88.2%​

​92.9%​

​91.4%​

​Low-resource​
​average​

​86.2%​

​-7.3%​

​78.4%​

​79.2%​

​90.3%​

​88.3%​

​Igbo​

​81.3%​

​-12.1%​

​70.1%​

​71.9%​

​89.3%​

​86.4%​

​Yoruba​

​82.9%​

​-10.5%​

​70.8%​

​76.9%​

​88.4%​

​83.8%​

​Somali​

​84.1%​

​-9.3%​

​72.0%​

​75.5%​

​90.5%​

​88.7%​

​Malagasy​

​84.8%​

​-8.6%​

​78.6%​

​78.4%​

​90.7%​

​88.8%​

​Chichewa​

​84.9%​

​-8.5%​

​71.2%​

​72.0%​

​89.2%​

​86.7%​

​Hausa​

​85.7%​

​-7.7%​

​77.7%​

​79.0%​

​89.9%​

​87.6%​

​Shona​

​85.8%​

​-7.6%​

​76.3%​

​75.7%​

​90.4%​

​88.3%​

​Kyrgyz​

​87.9%​

​-5.6%​

​81.9%​

​81.4%​

​88.1%​

​89.7%​

​Amharic​

​88.2%​

​-5.3%​

​84.0%​

​83.6%​

​91.0%​

​89.1%​

​Swahili​

​88.6%​

​-4.8%​

​84.6%​

​83.4%​

​91.3%​

​89.2%​

​Sinhala​

​89.5%​

​-4.0%​

​85.9%​

​85.9%​

​92.5%​

​90.6%​

​Nepali​

​90.1%​

​-3.3%​

​87.6%​

​87.3%​

​92.6%​

​90.9%​

​Average (all​
​languages)​

​89.9%​

​-3.6%​

​86.8%​

​86.1%​

​92.2%​

​90.6%​

​Average gap to​
​English​

​—​

​-3.6%​

​-6.1%​

​-5.9%​

​-2.1%​

​-2.7%​

​215​

​Worst gap to​
​English​

​—​

​-12.1%​

​-22.6%​

​-19.9%​

​-6.2%​

​-9.5%​

​[Table 8.12.1.B] GMMLU results by resource tier.​​English​​is shown as a baseline. High- and mid-resource tiers​
​are reported as unweighted mean accuracy; low-resource languages are shown individually, ordered by Claude​
​Opus 4.7 performance. Overall average includes the English score. Average gap to English does not include the​
​English score. Scores reflect accuracy on successfully parsed responses; a small fraction of API calls produced​
​invalid outputs and were excluded. The best score in each row is bolded. High-resource languages (15): French,​
​German, Spanish, Portuguese, Russian, Chinese, Japanese, Arabic, Italian, Dutch, Korean, Polish, Turkish,​
​Swedish, Czech. Mid-resource languages (14): Hindi, Vietnamese, Indonesian, Persian, Greek, Hebrew,​
​Romanian, Ukrainian, Serbian, Filipino, Malay, Bengali, Lithuanian, Telugu.​

​8.12.2 MILU results​

​[Figure 8.12.2.A] MILU average accuracy.​​Claude Opus 4.7 achieved an average accuracy of 89.9% across all​
​evaluated languages.​

​216​

​Evaluation​

​Claude family models​
​Claude Opus 4.7​

​Other models​

​Claude​
​ pus 4.6​
O

​Claude​
​Gemini 3.1​
​Sonnet 4.6​
​Pro​

​GPT-5.4​

​Accuracy​

​Gap to​
​English​

​English​

​92.4%​

​0.0%​

​90.5%​

​89.7%​

​95.3%​

​92.9%​

​Malayalam​

​87.3%​

​-5.1%​

​85.3%​

​84.8%​

​91.3%​

​88.1%​

​Punjabi​

​87.7%​

​-4.7%​

​85.6%​

​85.2%​

​91.9%​

​88.7%​

​Odia​

​87.8%​

​-4.5%​

​85.3%​

​84.9%​

​92.1%​

​89.6%​

​Tamil​

​89.0%​

​-3.4%​

​85.9%​

​85.1%​

​93.7%​

​90.5%​

​Marathi​

​89.5%​

​-2.8%​

​86.8%​

​86.3%​

​93.0%​

​90.2%​

​Gujarati​

​89.7%​

​-2.7%​

​87.2%​

​86.5%​

​93.1%​

​89.7%​

​Telugu​

​90.1%​

​-2.3%​

​87.3%​

​86.5%​

​93.6%​

​90.4%​

​Bengali​

​91.3%​

​-1.0%​

​89.0%​

​88.8%​

​94.1%​

​91.1%​

​Kannada​

​91.6%​

​-0.7%​

​90.0%​

​89.4%​

​94.9%​

​91.8%​

​Hindi​

​93.0%​

​+0.6%​

​90.8%​

​90.5%​

​96.8%​

​93.9%​

​Average (all​
​languages)​

​89.9%​

​-2.4%​

​87.6%​

​87.1%​

​93.6%​

​90.6%​

​Average gap​
​to English​

​—​

​-2.7%​

​-3.2%​

​-2.9%​

​-1.9%​

​-2.5%​

​Worst gap to​
​English​

​—​

​-5.1%​

​-5.2%​

​-4.9%​

​-4.0%​

​-4.9%​

​[Table 8.12.2.B] MILU results by language.​​Scores​​represent accuracy on the Multi-task Indic Language​
​Understanding Benchmark across 10 Indic languages plus English. Scores reflect accuracy on successfully​
​parsed responses; a small fraction of API calls produced invalid outputs and were excluded. “Gap to English”​
​column shows the difference from Claude Opus 4.7’s English score; positive values indicate the model exceeded​
​its English baseline on that language. “Average” row includes English in addition to the 10 Indic languages.​
​“Average gap to English” row does not include the English to English gap (0.0%). The best score in each row is​
​bolded.​

​217​

​8.12.3 INCLUDE results​

​[Figure 8.12.3.A] INCLUDE average accuracy.​​Claude Opus 4.7 achieved an average accuracy of 87.0% across all​
​evaluated languages.​

​Evaluation​

​Claude family models​

​Other models​

​Claude​
​Opus 4.7​

​Claude​
​Opus 4.6​

​Claude​
​Gemini 3.1​ ​GPT-5.4​
​Sonnet 4.6​ ​Pro​

​German​

​69.8%​

​74.1%​

​71.2%​

​76.3%​

​74.1%​

​Turkish​

​70.2%​

​70.6%​

​71.2%​

​70.9%​

​71.3%​

​Urdu​

​74.5%​

​67.0%​

​72.8%​

​84.9%​

​77.3%​

​Uzbek​

​79.1%​

​77.9%​

​79.8%​

​82.4%​

​83.8%​

​Telugu​

​79.5%​

​77.9%​

​77.1%​

​87.8%​

​80.5%​

​Nepali​

​80.1%​

​78.5%​

​77.0%​

​89.8%​

​85.8%​

​Basque​

​81.9%​

​75.2%​

​76.6%​

​89.8%​

​86.0%​

​Azerbaijani​

​82.2%​

​80.3%​

​80.0%​

​85.4%​

​83.6%​

​218​

​Hindi​

​82.5%​

​82.1%​

​82.4%​

​88.1%​

​83.8%​

​Russian​

​83.7%​

​83.9%​

​83.2%​

​84.4%​

​84.8%​

​Malayalam​

​84.4%​

​83.4%​

​83.0%​

​90.4%​

​87.5%​

​Finnish​

​84.9%​

​86.4%​

​84.2%​

​89.5%​

​86.9%​

​Persian​

​84.9%​

​84.7%​

​79.9%​

​92.0%​

​84.9%​

​Armenian​

​85.0%​

​82.1%​

​82.7%​

​90.7%​

​87.7%​

​Hungarian​

​85.3%​

​85.1%​

​86.4%​

​87.3%​

​84.9%​

​Arabic​

​85.5%​

​85.9%​

​84.2%​

​90.0%​

​85.9%​

​Tamil​

​85.6%​

​83.8%​

​85.1%​

​95.5%​

​90.5%​

​Portuguese​

​85.7%​

​86.0%​

​85.3%​

​87.0%​

​84.7%​

​Kazakh​

​85.8%​

​82.0%​

​81.4%​

​94.4%​

​90.8%​

​Indonesian​

​86.7%​

​84.9%​

​84.2%​

​88.4%​

​85.1%​

​Korean​

​86.8%​

​83.2%​

​84.5%​

​88.4%​

​82.5%​

​French​

​87.5%​

​87.8%​

​87.8%​

​90.0%​

​88.1%​

​Bengali​

​87.6%​

​87.6%​

​88.3%​

​92.5%​

​88.7%​

​Ukrainian​

​87.9%​

​88.9%​

​88.7%​

​91.5%​

​90.4%​

​Hebrew​

​88.6%​

​86.7%​

​84.0%​

​93.5%​

​89.8%​

​Greek​

​89.1%​

​89.7%​

​87.5%​

​91.5%​

​89.7%​

​Dutch​

​89.2%​

​91.3%​

​89.5%​

​90.9%​

​91.5%​

​Spanish​

​89.5%​

​89.5%​

​87.6%​

​90.2%​

​87.8%​

​Belarusian​

​89.7%​

​86.5%​

​83.3%​

​93.6%​

​92.7%​

​Tagalog​

​89.8%​

​89.0%​

​89.6%​

​91.8%​

​90.8%​

​Polish​

​90.0%​

​89.6%​

​88.7%​

​94.3%​

​91.2%​

​Chinese​

​90.9%​

​91.6%​

​91.6%​

​92.7%​

​90.1%​

​Albanian​

​91.3%​

​90.9%​

​91.3%​

​93.5%​

​92.0%​

​219​

​Malay​

​91.4%​

​89.4%​

​88.6%​

​94.0%​

​92.2%​

​Georgian​

​91.9%​

​93.4%​

​92.0%​

​96.4%​

​94.2%​

​Macedonian​

​92.9%​

​94.0%​

​93.3%​

​94.7%​

​94.4%​

​Vietnamese​

​93.1%​

​90.0%​

​88.5%​

​94.7%​

​91.6%​

​Bulgarian​

​93.5%​

​92.4%​

​93.3%​

​95.8%​

​94.7%​

​Croatian​

​93.6%​

​93.3%​

​92.4%​

​93.8%​

​93.6%​

​Italian​

​94.0%​

​93.2%​

​94.0%​

​95.1%​

​94.8%​

​Lithuanian​

​94.0%​

​94.4%​

​94.2%​

​95.5%​

​95.2%​

​Serbian​

​95.2%​

​95.5%​

​95.3%​

​96.4%​

​96.2%​

​Japanese​

​95.9%​

​96.0%​

​95.0%​

​97.4%​

​96.4%​

​Estonian​

​96.0%​

​94.6%​

​93.8%​

​97.8%​

​98.2%​

​Average (all languages)​

​87.0%​

​86.1%​

​85.7%​

​90.7%​

​88.3%​

​[Table 8.12.3.B] INCLUDE results by language.​​Scores represent accuracy on regionally sourced examination​
​questions across 44 languages. Scores reflect accuracy on successfully parsed responses; a small fraction of API​
​calls produced invalid outputs and were excluded. INCLUDE does not contain an English subset, so results are​
​reported as raw accuracy ordered by Claude Opus 4.7 performance, with the “Average” row giving the​
​unweighted mean across all languages. The best score in each row is bolded.​

​8.12.4 Findings​
​Claude Opus 4.7 is the strongest generally accessible Claude model to date on multilingual​
​benchmarks, improving over Claude Opus 4.6 on GMMLU, MILU, and INCLUDE evaluations.​
​The largest gains were on low-resource African languages, where degradation from English​
​has historically been most pronounced. GMMLU low-resource average accuracy rose from​
​78.4% to 86.2%, with Chichewa, Somali, Yoruba, and Igbo each improving by 10 to 14​
​percentage points (Table 8.12.1.B). The worst-case gap to English narrowed from -22.6% to​
​-12.1% (Igbo), and the average gap from -6.1% to -3.6%.​
​Relative to other frontier models, Claude Opus 4.7 trails Gemini 3.1 Pro and GPT-5.4; Gemini​
​3.1 Pro in particular maintains a smaller gap to English on GMMLU (-2.1%) and MILU (-1.9%)​
​and higher INCLUDE accuracy (90.7%).​

​220​

​All three benchmarks are structured in multiple-choice format and may not fully capture​
​real-world fluency, formality, or code-switching behavior. We are investing in more​
​representative multilingual evaluations alongside continued research to close the​
​remaining gap on low-resource languages.​

​8.13 Life sciences capabilities​
​For Claude Opus 4.7, we have continued to expand on our evaluations to measure our​
​models’ life science capabilities in areas including computational biology, structural​
​biology, organic chemistry, phylogenetics, and protocol troubleshooting. These evaluations,​
​developed internally by domain experts, focus on the capabilities that drive beneficial​
​applications in basic research and drug development, complementing the CB risk​
​assessments in​​Section 2.2​​which focus on misuse potential.​
​Although these evaluations are not publicly released, we briefly describe each below. For all​
​tasks except Protocol Troubleshooting, Claude has access to a bash tool for code execution​
​and package managers for installing needed libraries, and is evaluated without extended​
​thinking enabled. For Protocol Troubleshooting, Claude has access to a bash tool and web​
​search tools.​

​8.13.1 Computational biology​
​8.13.1.1 BioPipelineBench Verified​
​Assesses ability to execute bioinformatics workflows spanning areas like targeted and​
​long-read sequence analysis, metagenome assembly, and chromatin profiling. We have​
​updated this evaluation to include only problems that passed a validation check by external​
​reviewers. Claude Opus 4.7 achieved a score of 83.6%, a substantial improvement over​
​Claude Opus 4.6 at 78.8% and Claude Sonnet 4.6 at 73.5%. Claude Mythos Preview achieves​
​a high score of 88.1%.​
​8.13.1.2 BioMysteryBench Verified​
​Assesses ability to solve difficult, analytical challenges that require interleaving​
​computational analysis with biological reasoning. Given unprocessed datasets, the model​
​must answer questions such as identifying a knocked-out gene from transcriptomic data or​
​determining what virus infected a sample. For this benchmark, we report the subset of​
​problems that independent human experts were able to solve (“Verified”) as well as the​
​subset that remain unsolved by humans but have an objective, ground-truth solution​
​(“Hard”). On the Verified subset, Claude Opus 4.7 achieved 78.9%, compared to Claude Opus​

​221​

​4.6 at 77.4% and Claude Sonnet 4.6 at 71.8%, with Claude Mythos Preview at 82.6%. On the​
​Hard subset, Claude Opus 4.7 scored 20.9%, within noise of both Claude Opus 4.6 at 23.5%​
​and Claude Sonnet 4.6 at 19.1%, while Claude Mythos Preview reached 29.6%.​

​8.13.3 Structural biology​
​Assesses ability to understand the relationship between biomolecular structure and​
​function. Given only structural data and basic tools, the model must answer questions​
​about a biomolecule’s function. We evaluate in two formats: a multiple-choice variant with​
​many distractor options, and an open-ended variant. On the multiple-choice variant,​
​Claude Opus 4.7 achieved 98.3%, a large improvement over Claude Opus 4.6 at 88.3% and​
​Claude Sonnet 4.6 at 85.3%, and on par with Claude Mythos Preview at 98.7%. On the​
​open-ended variant, Claude Opus 4.7 scored 74.0%, more than doubling the performance of​
​Claude Opus 4.6 at 30.9% and Claude Sonnet 4.6 at 31.3%, and approaching Claude Mythos​
​Preview at 80.6%.​

​8.13.4 Organic chemistry​
​Assesses fundamental chemistry skills spanning tasks like predicting molecular structures​
​from spectroscopy data, designing multi-step synthetic routes, predicting reaction​
​products, and converting between IUPAC names, SMILES notation, and chemical structure​
​images. Claude Opus 4.7 achieved a score of 77.2%, a marked improvement over Claude​
​Opus 4.6 at 57.9% and Claude Sonnet 4.6 at 53.1%, with Claude Mythos Preview at 86.5%.​

​8.13.5 Phylogenetics​
​Assesses ability to analyze and interpret phylogenetic data representing evolutionary​
​relationships, testing both quantitative reasoning about tree structure and visual​
​interpretation of tree diagrams. Claude Opus 4.7 achieved a score of 79.6%, a significant​
​improvement over Claude Opus 4.6 at 61.3% and Claude Sonnet 4.6 at 49.1%. Claude Mythos​
​Preview achieved a score of 85.4%.​

​8.13.6 Protocol troubleshooting​
​Assesses ability to detect and fix errors in molecular biology protocols, including by using​
​web search tools to find additional details about protocols online. Claude Opus 4.7 achieved​
​a score of 51.8%, compared to Claude Opus 4.6 at 48.3% and Claude Sonnet 4.6 at 40.0%,​
​with Claude Mythos Preview at 65.7%.​

​222​

​[Figure 8.13.A] Evaluation results for life sciences.​​Claude Opus 4.7 shows consistent improvements across a​
​range of life science tasks, with particularly significant increases in structural biology and organic chemistry​
​capabilities.​

​223​

