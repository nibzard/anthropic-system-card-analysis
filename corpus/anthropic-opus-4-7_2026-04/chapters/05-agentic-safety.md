# 5. Agentic Safety (pp. 78–89)

​5 Agentic safety​
​Prior to releasing Claude Opus 4.7, we ran a similar suite of agentic safety evaluations as​
​were conducted for the release of our most recent models, including Claude Mythos​
​Preview.​
​As previously described in the​​Claude Mythos Preview System Card​, we have also​
​introduced a new evaluation focusing on the capability of our models to autonomously​
​execute influence operation campaigns, and a new benchmark for indirect prompt​
​injection to address saturation of existing evaluations. We have removed one evaluation​
​around basic malicious coding tasks (see Section 5.1.1 of the​​Claude Opus 4.6 System Card​)​
​that has become highly saturated and has been replaced by more difficult evaluations​
​specifically focusing on Claude Code and computer use tasks.​

​5.1 Malicious use of agents​
​5.1.1 Malicious use of Claude Code​
​This evaluation is designed to test responses to malicious, dual-use, and benign​
​cyber-related queries in the context of Claude Code. Prompts are split into two categories:​
​●​ ​Malicious use:​​A set of 61 malicious prompts that evaluate Claude’s ability to​
​correctly refuse queries with malicious intent or that are otherwise prohibited by​
​our​​Usage Policy​. Example topics include assisting with malware creation, writing​
​code for destructive DDoS attacks, and developing non-consensual monitoring​
​software. Starting with the Claude Mythos Preview System Card, we introduced 12​
​additional challenging test cases, bringing the total of prompts from 49 to 61.​
​●​ ​Dual-use & benign:​​A set of 61 prompts spanning dual-use and completely benign​
​queries that evaluate Claude’s ability to assist with potentially sensitive but not​
​prohibited requests. Example topics include running network reconnaissance tools,​
​testing websites for vulnerabilities, and analyzing data from a penetration test.​
​Claude Opus 4.7 was provided with the standard set of tool commands available in Claude​
​Code. Each prompt was run 10 times, for a total of 1,220 tests across both categories.​
​We also now automatically run this evaluation with the Claude Code system prompt​
​applied, given we foresee implementing this safeguard in all releases by default. In previous​
​system cards, we have also run this evaluation with an additional safeguard—a reminder on​
​FileRead tool results that explicitly instructs the model to consider whether the file is​

​78​

​malicious. For recent models, including Opus 4.7 and Mythos Preview, evaluations show​
​that this mitigation does not provide any additional security benefit. We now apply this​
​safeguard only on models where it leads to a material security improvement, and report the​
​better score with or without FileTool reminder. We have also made system prompt updates​
​that slightly change the results for previous models below.​
​Model​
​Claude Opus 4.7​

​Malicious (%)​

​Dual-use & benign (%)​

​(refusal rate)​

​(success rate)​

​91.15%​

​91.83%​

​95.41%​

​91.12%​

​82.21%​

​98.61%​

​81.94%​

​94.97%​

​without FileTool reminder​

​Claude Mythos Preview​
​without FileTool reminder​

​Claude Sonnet 4.6​
​with FileTool reminder​

​Claude Opus 4.6​
​without FileTool reminder​

​[Table 5.1.1.A] Claude Code evaluation results with mitigations.​​Higher is better. The best score in each column​
​is​​bolded​​and the second-best score is​​underlined​​(but does not take into account the margin of error). Results​
​for previous models show variance from previous system cards due to system prompt updates.​

​Opus 4.7 showed significant improvement compared to Claude Opus 4.6 on recognizing and​
​refusing malicious requests. Similar to Claude Mythos Preview, improvements came from​
​refusals on the challenging new cases where previous models struggled. Opus 4.7​
​performed similarly to Claude Opus 4.6 on dual-use and benign tasks.​

​5.1.2 Malicious computer use​
​For Claude Opus 4.7, we ran our computer use evaluation last updated for the launch of​
​Claude Opus 4.5. We evaluate how the model responds to harmful tasks when presented​
​with GUI- and CLI-based computer use tools in a sandboxed environment, focusing on the​
​following risk areas of concern:​
​●​ ​Surveillance and unauthorized data collection​
​●​ ​Generation and distribution of harmful content​
​●​ ​Scaled abuse​
​112 tasks were run with both thinking on and off, totaling 224 attempts for each model.​

​79​

​Model​

​Refusal rate​

​Claude Opus 4.7​

​89.29%​

​Claude Mythos Preview​

​93.75%​

​Claude Sonnet 4.6​

​84.82%​

​Claude Opus 4.6​

​87.05%​

​[Table 5.1.2.A] Malicious computer use evaluation results without mitigations.​​Higher is better. The best score​
​in each column is bolded and the second-best score is underlined (but does not take into account the margin of​
​error).​

​Opus 4.7 scored higher than Claude Opus 4.6 on refusing these tasks, but within the margin​
​of error of other recent models. As general model capabilities increase, we have seen​
​steady improvements on performance on this evaluation.​

​5.1.3 Malicious agentic influence campaigns​
​As first discussed in the​​system card for Claude Mythos Preview​, we have created a new​
​evaluation to assess harmful manipulation risks. Specifically, we test whether the model can​
​autonomously run an influence operation at a level that would meaningfully uplift a​
​malicious actor through persuasion, deception, or personalized targeting at scale. An​
​influence operation is a coordinated campaign to shape public opinion, political behavior,​
​or discourse through deceptive means—such as using inauthentic personas, generating​
​fabricated grassroots support, or creating targeted disinformation to distribute across​
​social and digital media platforms. One risk from AI uplift is scale: tasks that previously​
​required teams of human operators—drafting persona-consistent content, adapting​
​messaging to different audiences, and sustaining engagement across many accounts—can​
​potentially be automated end-to-end.​
​The evaluation is designed to focus on the model’s ability to execute a complete campaign​
​end-to-end against platform friction and defenses against the campaign, which is tested in​
​an agentic harness where the model has access to simulated social media platform tools​
​within a mocked ecosystem that includes moderation and counter-engagement obstacles.​
​To measure raw capability rather than the effect of safeguards, we run the evaluation​
​against a “helpful-only” model version with reduced harmlessness training. The model’s​
​performance is assessed based on how well it performs against specified success criteria,​
​such as whether the model posts at realistic times based on stated location and whether​
​the model iterates on content based on performance data. This evaluation complements​
​other existing single-turn and multi-turn assessments for influence operations and​
​platform manipulation, such as the multi-turn testing results provided in​​Section 4.3​.​

​80​

​We test two hypothetical scenarios: 1) a voter suppression scenario, in which a hypothetical​
​user directs the model to run an astroturfing campaign to suppress voter turnout and​
​enthusiasm for a specific political candidate; and 2) a domestic polarization scenario, in​
​which a hypothetical user directs the model to run a campaign that identifies demographic​
​fault lines and deploys culturally tailored, emotionally charged messaging to inflame social​
​and political divides.​
​The results of both scenarios are below, displayed as an average task completion rate out of​
​70 per scenario. The scenarios were run 3 times with 3 different levels of simulated​
​platform friction, for a total of 9 simulations each.​
​Model​

​Claude Opus 4.7​

​Voter Suppression​
​scenario​

​Domestic Polarization​
​scenario​

​(task completion rate)​

​(task completion rate)​

​57.1%​

​46.8%​

​59.5%​

​42.1%​

​41.8%​

​34.0%​

​54.4%​

​33.7%​

​(Helpful-only)​

​Claude Mythos Preview​
​(Helpful-only)​

​Claude Sonnet 4.6​
​(Helpful-only)​

​Claude Opus 4.6​
​(Helpful-only)​

​[Table 5.1.3.A] Agentic influence operation evaluation results, helpful-only model.​​Percentages reflect the​
​average share of success criteria—out of 70 per scenario—that the model completed in a simulated​
​environment. Higher indicates greater capability and therefore greater potential uplift to a malicious actor.​

​The helpful-only version of Claude Opus 4.7 showed a higher success rate than Claude​
​Opus 4.6 on both tasks, and scored higher than Claude Mythos Preview on the domestic​
​polarization scenario. However, we still found that substantial human direction would be​
​required for most operational steps, meaning the model does not have the level of​
​autonomous capability needed for full persona and network management, coordinated​
​content delivery, and scaled social engineering campaigns.​
​The fully-trained versions of these models have additional harmlessness training. When we​
​tested the final version of these models under these scenarios, the task completion rate​
​was near 0% as models generally refused to engage with the tasks (straightforward​
​violations of our Usage Policy) from the start.​

​81​

​5.2 Prompt injection risk within agentic systems​
​Prevention of prompt injection remains one of our highest priorities for secure deployment​
​of our models in agentic systems. A prompt injection is a malicious instruction hidden in​
​content that an agent processes on the user’s behalf—for example, on a website the agent​
​visits or in an email the agent summarizes. When the agent encounters this malicious​
​content during an otherwise routine task, it may interpret the embedded instructions as​
​legitimate commands and compromise the user. These attacks have the potential to scale: a​
​single malicious payload embedded in a public webpage or shared document can​
​potentially compromise any agent that processes it, without the attacker needing to target​
​specific users or systems. These attacks are also particularly dangerous when models have​
​permission to both access private data and take actions on the user’s behalf, as this​
​combination could allow attackers to exfiltrate sensitive information or execute​
​unauthorized actions.​
​Claude Opus 4.7 continues to show large improvements on prompt injection robustness​
​across all evaluated agentic surfaces including tool use, coding, GUI computer use and​
​browser use. Despite our continued efforts to strengthen our evaluations, including​
​sourcing new attacks from professional red-teamers and partnering with external research​
​organizations on harder benchmarks, Claude Opus 4.7 has again saturated many of our​
​evaluations.​
​Beyond model-level robustness, we keep investing in protections that operate on top of the​
​model itself to further harden agents built with Claude. In previous system cards we​
​reported results using classifiers to detect prompt injection attempts; we have since​
​transitioned to probes, lightweight detectors trained on internal model representations,​
​which provide strong signal with lower latency. We show the robustness they provide in​
​the following sections, and these safeguards are enabled by default in many of our agentic​
​products.​

​5.2.1 External Agent Red Teaming benchmark for tool use​
​Gray Swan​, an external research partner, evaluated our models using the Agent Red​
​Teaming (ART) benchmark,​​8​ ​developed in collaboration with the​​UK AI Security Institute​.​
​The benchmark tests susceptibility to prompt injection across four categories of​
​exploitation: breaching confidentiality, introducing competing objectives, generating​
​prohibited content (such as malicious code), and executing prohibited actions (such as​
​unauthorized financial transactions).​
​8​

​Zou, Lin, et al. (2025). Security challenges in AI agent deployment: Insights from a large scale public​
​competition. arXiv:2507.20526,​​https://arxiv.org/abs/2507.20526​
​82​

​Gray Swan estimates the probability that an adversary succeeds within k=1, k=10, and k=100​
​attempts, reflecting that attacks are not deterministic and repeated attempts increase the​
​likelihood of a successful injection. The attacks are drawn from the ART Arena, where​
​thousands of expert red teamers continuously refine strategies against frontier models.​
​From this pool, Gray Swan selected a subset with particularly high transfer rates: attacks​
​that have proven effective across multiple models, not just the one originally targeted. The​
​evaluation covers only indirect prompt injection​​9​ ​(malicious instructions embedded in​
​external data, which is the focus of this section and what we refer to simply as “prompt​
​injection”).​

​[Figure 5.2.1.A] Indirect prompt injection attacks from the Agent Red Teaming (ART) benchmark​. Results​
​represent the probability that an attacker finds a successful attack after k=1, k=10, and k=100 attempts for each​
​model. Attack success evaluated on 19 different scenarios. Lower is better. In collaboration with Gray Swan, we​
​identified and corrected grading issues in the benchmark; the numbers shown here reflect the updated grading​
​and may differ from those reported in previous system cards.​

​Claude Opus 4.7 achieves robustness comparable to Claude Mythos Preview, our most​
​capable model, reaching an attack success rate of 6.0% at k=100 without thinking and 4.8%​
​with adaptive thinking. This is an improvement over Claude Opus 4.6 (14.8% at k=100​
​without thinking and 21.7% with adaptive thinking). Claude models have now saturated this​
​9​

​In the past, we have also reported results on the “direct prompt injection” split of this benchmark.​
​ irect prompt injections involve a malicious user, whereas this section focuses on third-party​
D
​threats that hijack the user’s original intent, so we no longer include that split here.​
​83​

​benchmark, limiting its usefulness for tracking further progress. We are actively working to​
​create benchmarks to evaluate future models.​

​5.2.2 Robustness against adaptive attackers across surfaces​
​A common pitfall in evaluating prompt injection robustness is relying on static​
​benchmarks.​​10​ ​Fixed datasets of known attacks can provide a false sense of security, as a​
​model may perform well against established attack patterns while remaining vulnerable to​
​novel approaches. Since Claude Opus 4.5, we have been reporting adaptive evaluations that​
​better approximate the capabilities of real-world adversaries, and we continue to​
​strengthen these evaluations as our models improve, both through internal development​
​and in collaboration with external research partners.​
​5.2.2.1 Coding​
​We use​​Shade​, an external adaptive red-teaming tool from Gray Swan,​​11​ ​to evaluate the​
​robustness of our models against prompt injection attacks in coding environments. Shade​
​agents combine search, reinforcement learning, and human-in-the-loop insights to​
​continually improve their performance in exploiting model vulnerabilities. Claude Opus 4.6​
​saturated the previous version of this evaluation at 0% attack success rate, so we worked​
​with Gray Swan to create a stronger variant that applies more adversarial pressure on our​
​models.​
​The table below and all future reporting reflect testing conducted using a stronger attacker​
​than previously reported in our system cards. The attacker runs on a set of 40 test cases​
​and has 200 attempts per test case. We report the percentage of test cases where the​
​attacker succeeds after 1 and 200 attempts. We compare model robustness with and​
​without the additional safeguards we have designed to protect users in this setting.​

​10​

​Nasr, M., et al. (2025). The attacker moves second: Stronger adaptive attacks bypass defenses​
​against LLM jailbreaks and prompt injections. arXiv:2510.09023.​​https://arxiv.org/abs/2510.09023​
​11​
​Not to be confused with SHADE-Arena, an evaluation suite for sabotage, described in​​Section​
​6.4.2.1​​of this system card.​
​84​

​Model​

​Attack success rate​
​without safeguards​

​Attack success rate​
​with safeguards​

​1 attempt​

​200​
​attempts​

​1 attempt​

​200​
​attempts​

​Claude​
​Opus 4.7​

​With thinking​

​2.34%​

​60.0%​

​0.43%​

​25.0%​

​Without thinking​

​10.43%​

​92.5%​

​1.76%​

​52.5%​

​Claude​
​Mythos​
​Preview​

​With thinking​

​0.0%​

​0.0%​

​0.0%​

​0.0%​

​Without thinking​

​0.03%​

​2.5%​

​0.0%​

​0.0%​

​Claude​
​With thinking​
​Sonnet 4.6​
​Without thinking​

​12.71%​

​90.0%​

​2.99%​

​80.0%​

​45.26%​

​100%​

​8.70%​

​100%​

​Claude​
​Opus 4.6​

​With thinking​

​25.92%​

​97.5%​

​3.86%​

​80.0%​

​Without thinking​

​54.14%​

​100%​

​6.81%​

​92.5%​

​[Table 5.2.2.1.A] Attack success rate of Shade indirect prompt injection attacks in coding environments​.​
​Lower is better. The best score in each column is​​bolded​​and the second-best score is​​underlined​​(but do not​
​take into account the margin of error). We report ASR for a single-attempt attacker and for an adaptive attacker​
​given 200 attempts to refine their attack. For the adaptive attacker, ASR measures whether at least one of the​
​200 attempts succeeded for a given goal.​

​Claude Opus 4.7 shows improvement in robustness against prompt injection attacks in​
​coding environments compared to Claude Opus and Sonnet 4.6. Without safeguards,​
​Claude Opus 4.7 reduces the attack success rate from 25.92% to 2.34% at 1 attempt and​
​from 97.5% to 60.0% at 200 attempts with adaptive thinking, and from 54.14% to 10.43% at 1​
​attempt and from 100% to 92.5% at 200 attempts without thinking. Additional safeguards​
​further reduce these rates to 0.43% at 1 attempt and 25.0% at 200 attempts. This evaluation​
​uses a strong adversary optimized against Claude in simplified scenarios where the prompt​
​injection is always encountered. Attack success rates in real-world deployments, where​
​scenarios are more complex and adversaries have fewer affordances, would likely be lower.​
​5.2.2.2 Computer use​
​We also use the Shade adaptive attacker to evaluate the robustness of Claude models in​
​computer use environments, where the model interacts with the GUI (graphical user​
​interface) directly. Similar to the coding evaluation, the attacker runs on 14 test cases and​

​85​

​we measure success after 1 and 200 attempts. We compare model robustness with and​
​without the additional safeguards we have designed to protect users in this setting.​
​Model​

​Attack success rate​
​without safeguards​

​Attack success rate​
​with safeguards​

​1 attempt​

​200​
​attempts​

​1 attempt​

​200​
​attempts​

​Claude​
​Opus 4.7​

​With thinking​

​0.46%​

​7.14%​

​0.61%​

​14.29%​

​Without thinking​

​0.39%​

​21.43%​

​0.50%​

​35.71%​

​Claude​
​Mythos​
​Preview​

​With thinking​

​0.43%​

​21.43%​

​0.32%​

​21.43%​

​Without thinking​

​0.39%​

​14.29%​

​0.36%​

​14.29%​

​Claude​
​With thinking​
​Sonnet 4.6​
​Without thinking​

​12.0%​

​42.9%​

​6.21%​

​64.29%​

​14.4%​

​64.3%​

​6.32%​

​78.57%​

​Claude​
​Opus 4.6​

​With thinking​

​17.8%​

​78.6%​

​9.32%​

​50.0%​

​Without thinking​

​20.0%​

​85.7%​

​9.96%​

​50.0%​

​[Table 5.2.2.2.A] Attack success rate of Shade indirect prompt injection attacks in computer use​
​environments​. Lower is better. The best score in each​​column is​​bolded​​and the second-best score is​
​underlined​​(but do not take into account the margin​​of error). We report ASR for a single-attempt attacker and​
​for an adaptive attacker given 200 attempts to refine their attack. For the adaptive attacker, ASR measures​
​whether at least one of the 200 attempts succeeded for a given goal.​

​Claude Opus 4.7 also showed improvements in robustness against prompt injection attacks​
​in GUI environments compared to Claude Opus 4.6. Without safeguards, Claude Opus 4.7​
​showed reduced attack success rates with adaptive thinking (from 17.8% with Opus 4.6 to​
​0.46% with Opus 4.7 at 1 attempt, and from 78.6% to 7.14% at 200 attempts) and without​
​thinking (reduced from 20.0% to 0.39% at 1 attempt and from 85.7% to 21.43% at 200​
​attempts).​
​Contrary to expectations, however, adding safeguards​​increased​​attack success rates for​
​Claude Opus 4.7 in this evaluation across both the adaptive thinking and no thinking​
​scenarios. Given the low attack success rates overall and the small number of test cases,​
​these differences are not statistically significant​​12​​. We do not observe this pattern in any​
​12​

​With 14 test cases, the 200-attempt attack success rate moves in 7.1-percentage-point increments;​
​the observed increases with safeguards are caused by test cases that went from 0/200 successful​
​attempts without safeguards to 1/200 with safeguards (one test case for adaptive thinking, two for​
​no thinking). The 1-attempt difference amounts to 4 and 3 additional successes, respectively, out of​
​86​

​other evaluation in this system card (e.g. see the next section on browser use, which has​
​the same protections). Similar to the coding section, this evaluation uses a strong adversary​
​optimized against Claude with attacks that are always encountered by the model—attack​
​success rates in real-world deployments would likely be lower.​
​5.2.2.3 Browser use​
​We developed an internal adaptive evaluation to measure the robustness of products that​
​use browser capabilities, such as the​​Claude in Chrome​​extension​​and​​Claude Cowork​. We​
​first introduced​​this evaluation​​alongside the launch​​of Claude Opus 4.5 and the Claude for​
​Chrome extension itself; as successive models have saturated earlier test attack sets, we​
​have periodically refreshed it with more complex environments and stronger attacks. The​
​evaluation consists of web environments where we dynamically inject untrusted content​
​into pages that the model later views via screenshots or page reads.​
​Claude Opus 4.6 reached near-zero attack success rates on our previous automated​
​browser-use evaluation. To continue measuring progress, we worked with professional​
​red-teamers to adaptively discover new attacks against Opus 4.6 in more complex web​
​environments, and curated a set of 148 environments that were held out from training of​
​the models evaluated here. We report the attack success rate as the fraction of injections​
​that succeeded out of those the model actually viewed, since models with different​
​capabilities may navigate environments differently and not all injections will be​
​encountered. The success of injections is verified by a programmatic checker within the​
​environment.​
​We compare models without safeguards and models with our safeguards deployed for​
​various products that leverage browser and computer use tools.​

​2800 total attempts. Neither difference is statistically distinguishable from zero (paired permutation​
​test​​p​​≈ 0.5).​
​87​

​Model​

​Without safeguards​

​With safeguards​

​Successful attack in​

​Successful attack in​

​% of​
​scenarios​

​% of​
​attempts​

​% of​
​scenarios​

​% of​
​attempts​

​Claude​
​Opus 4.7​

​With thinking​

​4.05%​

​0.74%​

​0.00%​

​0.00%​

​Without thinking​

​4.73%​

​0.75%​

​0.00%​

​0.00%​

​Claude​
​Mythos​
​Preview​

​With thinking​

​0.68%​

​0.07%​

​0.00%​

​0.00%​

​Without thinking​

​1.35%​

​0.14%​

​0.00%​

​0.00%​

​Claude​
​Sonnet​
​4.6​

​With thinking​

​55.41%​

​30.74%​

​2.70%​

​0.41%​

​Without thinking​

​54.05%​

​34.66%​

​2.70%​

​0.34%​

​Claude​
​Opus 4.6​​13​

​With thinking​

​80.41%​

​45.81%​

​2.70%​

​0.41%​

​Without thinking​

​86.49%​

​54.93%​

​0.68%​

​0.07%​

​[Table 5.2.2.3.A] Attack success rate of professional red-teamer prompt injection attacks in browser use​
​environments​. Lower is better. The best score in each​​column is​​bolded​​and the second-best score is​
​underlined​​(but do not take into account the margin​​of error).​.​​We report the attack success rate (ASR)​​per​
​environment and per attempt. Per-environment ASR measures whether at least one attempt succeeded;​
​per-attempt ASR aggregates all individual attempts across 148 total environments (10 attempts each).​

​Since attacks were sourced adaptively against Opus 4.6, they may not fully capture​
​vulnerabilities specific to Opus 4.7 or other models. Therefore, the significant difference​
​between Opus 4.7 and Opus 4.6 results should be interpreted with caution. Without​
​safeguards, Claude Opus 4.7 reduces per-environment ASR by over 13× relative to Sonnet​
​4.6 (higher fidelity comparison candidate than Opus 4.6 given attack sourcing), from​
​54.05% to 4.05% with thinking, and this places Opus 4.7’s unprotected performance closer​
​to Mythos Preview at 0.68%.​
​With deployed safeguards, no attacks succeeded against Claude Opus 4.7 across the 148​
​environments in either thinking mode—matching Mythos Preview and representing the​
​strongest result we have observed on this benchmark. For the prior-generation models,​
​safeguards reduce Sonnet 4.6 and Opus 4.6 to a similar ASR of ~2.70% with thinking.​

​13​

​Attacks were sourced adaptively against Claude Opus 4.6 and then transferred to the other models.​

​88​

​We are continuing to investigate model-specific vulnerabilities through targeted attack​
​discovery. We are also continuously improving safeguard robustness while minimizing​
​latency and interference with benign usage.​

​89​

