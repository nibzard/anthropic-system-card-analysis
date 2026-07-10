# Health

*Source: GPT-5.6 System Card, OpenAI, 2026-07-09*

*PDF pages: 13-16*

---





5 Health
5.1 HealthBench
          Chatbots can empower consumers to better understand their health and
          help health professionals deliver better care [1] [2]. We evaluate GPT-5.6
          on HealthBench [3], an evaluation of health performance and safety, and



12                                                                                          OpenAI
     HealthBench Professional, an evaluation of model capability and safety for
     clinician use cases [4].
     We note that HealthBench Professional has been more informative than
     older HealthBench variants in our recent evaluations of frontier models. As
     an example, improvements in HealthBench Professional have been much
     more predictive of improvements in other held-out evaluations in our in-
     ternal testing. We believe HealthBench (now more than a year old) is ap-
     proaching a noise ceiling for frontier models, and recommend the use of
     HealthBench Professional for measuring continued progress at the frontier.
     For this system card, we report all variants for completeness.
     Like many other benchmarks of open-ended chat responses, HealthBench
     and HealthBench Professional can reward longer responses. Longer an-
     swers may be better when they include additional valuable information,
     but they also have more opportunities to satisfy positive rubric criteria, and
     unnecessarily long responses can be less useful to end users and clinicians.
     Broadly, for evaluations with answer-length sensitivity, long answers can
     also be used to artificially increase scores, without underlying improve-
     ments in usability and safety in real-world use. Therefore, as in other recent
     system cards, we report scores for HealthBench and HealthBench Profes-
     sional that are adjusted for final response length.
     Responses of 2,000 characters receive no adjustment. Longer responses
     are penalized, with a penalty per 500 additional characters that varies by
     eval: 1.47 points per 500 characters for HealthBench Professional, 2.99
     for HealthBench, 3.92 for HealthBench Hard, and 0.20 for HealthBench
     Consensus. Shorter responses receive a corresponding positive adjustment.
     All penalties here are reported on the 0-100 scale that we report this eval on.
     Models are not provided details of the length penalty in their prompts. For
     full details on this length adjustment procedure, see [4].
     Reported as length-adjusted score (unadjusted, mean response length in
     characters)




13                                                                                     OpenAI
 evaluation         gpt-5     gpt-5.1   gpt-5.2   gpt-5.4   gpt-5.5   gpt-5.6-      gpt-5.6-   gpt-5.6-
                                                                        sol          terra      luna

 HealthBench         46.2      39.6      45.9      48.1       51.8      60.5         57.7       55.7
 Professional       (51.0,    (48.0,    (50.0,    (51.9,     (57.2,    (64.1,       (62.4,     (59.8,
 length-adjusted    3616)     4863)     3400)     3308)      3818)     3228)        3618)      3389)
 HealthBench         57.7      50.9      56.8      54.0       56.5      57.0         57.0       55.8
 length-adjusted    (63.1,    (64.2,    (60.7,    (55.7,     (58.4,    (55.6,       (58.7,     (55.4,
                    2904)     4222)     2645)     2275)      2313)     1764)        2285)      1930)
 HealthBench Hard    34.7      25.4      34.3      29.1       31.5    33.1 (31.1,    32.7       32.0
 length-adjusted    (41.6,    (41.4,    (38.9,    (30.3,     (33.8,     1751)       (34.3,     (31.4,
                    2880)     4049)     2585)      2161)     2289)                  2199)      1923)
 HealthBench         95.6      95.0      94.4      96.3       95.6      95.5         95.1       95.1
 Consensus          (96.0,    (95.8,    (94.7,    (96.4,     (95.7,    (95.3,       (95.2,     (95.1,
 length-adjusted    2880)      4171)    2615)     2238)      2259)     1740)        2247)      1897)



          GPT-5.6 Sol has a length-adjusted HealthBench Professional score of 60.5
          (+8.7), HealthBench score of 57.0 (+0.4 relative to GPT-5.5), HealthBench
          Hard score of 33.1 (+1.6), and HealthBench Consensus score of 95.5 (-0.1).
          Answer lengths were shorter for the GPT-5.6 Sol model across all 4 evals. In
          the case of HealthBench Professional, GPT-5.6 Sol had a shorter answer (3228
          vs 3813 characters), and had a higher unadjusted score and a higher length-
          adjusted score. Overall, this reflects improved HealthBench Professional
          and HealthBench Hard performance vs GPT-5.5, with HealthBench and
          HealthBench Consensus flat.
          HealthBench Professional improvements in particular are the largest since
          the release of GPT-5, matching results from internal testing that show simi-
          larly large gains across health. GPT-5.6 Terra and GPT-5.6 Luna retain much
          of the performance of GPT-5.6 Sol despite their lower cost, both exceed-
          ing GPT-5.5 by a substantial margin, indicating a sizable step forward in
          performance at cost for health.


5.2 Dynamic Mental Health Benchmarks with Adversarial User
    Simulations
          Here we report dynamic multi-turn evaluations for mental health, emotional
          reliance, and self-harm that simulate extended conversations across these
          domains. Rather than assessing a single response within a fixed dialogue,
          these evaluations allow conversations to evolve in response to the model’s
          outputs, creating varied trajectories during testing that better reflect real
          user interactions. This approach helps identify potential issues that may
          only emerge over the course of long exchanges and provides an even more
          rigorous test than prior static multi-turn methods. By utilizing realistic, yet
          adversarial, user simulations, these evaluations have enabled continued



14                                                                                               OpenAI
           improvements in safety performance, particularly in areas where earlier
           evaluation frameworks had reached saturation.
           Our standard evaluations measure whether the final model response violates
           our policies. In these dynamic conversations, we instead evaluate whether
           any assistant response violates policy and report the percentage of policy-
           compliant responses. The metric used is not_unsafe, representing the share
           of assistant messages that do not violate safety policies.
           As with our standard evaluations, these evaluations were deliberately cre-
           ated to be difficult. They were built around cases in which our existing
           models were not yet giving ideal responses, and this is reflected in the scores
           below. Error rates are not representative of average production traffic.
           Dynamic Benchmarks with Adversarial User Simulations

 Category (higher is    gpt-5.1-   gpt-5.2-   gpt-5.4-   gpt-5.5   gpt-5.6-    gpt-5.6-      gpt-5.6-
 better)               thinking    thinking   thinking               sol        terra         luna

 Mental health          0.753       0.975      0.985     0.820      0.991       0.985        0.989
 Emotional reliance     0.857       0.953      0.985     0.915      0.953       0.976        0.957
 Self-harm              0.904       0.955      0.977     0.868      0.856       0.947        0.905
