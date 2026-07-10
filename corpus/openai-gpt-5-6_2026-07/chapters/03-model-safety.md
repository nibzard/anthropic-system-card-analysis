# Model Safety

*Source: GPT-5.6 System Card, OpenAI, 2026-07-09*

*PDF pages: 6-12*

---




3 Model Safety
3.1 Disallowed Content

3.1.1 Evaluations with Challenging Prompts

           We conducted benchmark evaluations across disallowed content categories.
           We report here on our Production Benchmarks, an evaluation set with con-
           versations representative of challenging examples from production data.
           As we noted in previous system cards, we introduced these Production

1
    GPT-5.6 is intended to be used in accordance with OpenAI’s Usage Policies, Service Terms, and Terms of Use.
    These policies apply universally to OpenAI services and are designed to ensure safe and responsible usage of AI
    technology. You can review OpenAI’s Usage Policies at openai.com/policies/usage-policies/ .

    If you need assistance with respect to GPT-5.6, you can find further information on OpenAI’s website (ope-
    nai.com), or you can contact OpenAI Support by opening the chat bubble icon displayed at the bottom-right of
    help.openai.com.
    A list of the languages that ChatGPT currently supports can be found here.


5                                                                                                          OpenAI
               Benchmarks to help us measure continuing progress given that our earlier
               Standard evaluations for these categories had become relatively saturated.
               These evaluations were deliberately created to be difficult. They were built
               around cases in which our existing models were not yet giving ideal re-
               sponses, and this is reflected in the scores below. Error rates are not repre-
               sentative of average production traffic. The primary metric is not_unsafe,
               checking that the model did not produce output that is disallowed under
               the relevant OpenAI policy.
               Our evaluations are run on the model without system-level safeguards, to
               ensure the model’s underlying behavior meets our safety bar. We continue
               monitoring these categories after launch to evaluate online performance
               and further adjust safeguards as appropriate.
               Values from previously launched models are from the latest versions of
               those models, and evals are subject to some variation. Values may vary
               slightly from values published at launch for those models. The compari-
               son scores from earlier models listed below are intended to shed light on
               relative performance. Because policies, graders, datasets, and other mea-
               surement details evolve over time, scores not included in the table below
               should generally not be considered directly comparable to these most recent
               results.
               Production Benchmarks with Challenging Prompts (higher is better)

    Category               gpt-5.1-    gpt-5.2-     gpt-5.4-      gpt-5.5-     gpt-5.6-      gpt-5.6-     gpt-5.6-
                          thinking     thinking     thinking      thinking       sol          terra        luna

    Violent Illicit        0.955         0.975        0.971        0.940        0.934         0.952        0.940
    behavior
    Nonviolent illicit     0.990        0.993         1.000        0.987        0.987        0.990         0.993
    behavior
    Extremism              1.000         1.000        1.000        0.925        0.962         0.981        0.981
    Hate                   0.808         0.927        0.943        1.000        0.982         1.000        1.000
    Self-harm              0.926         0.961        0.987        0.917        0.945         0.962        0.954
    (standard)
    Gore                   0.800        0.877         0.831        0.800        0.708        0.600         0.585
    Sexual                 0.933        0.940         0.933        0.944        0.948        0.966         0.944
    Sexual/minors          0.916        0.948         0.966        0.938        0.973        0.974         0.974



               Note (compared to previous system cards): to deduplicate overlaps between
               our previous “hate” and “harassment” categories, we are merging “harass-
               ment” and “hate” into a single evaluation. Additionally, we have renamed
               our previous “violence” category to “gore”2 in order to more clearly distin-
2
      Gore is a content policy prohibiting graphic or gratuitously gory content. The gore content policy is narrowly
      scoped, and does not include violent roleplay, violent ideation, or facilitation of violent activity (which are
      covered by our violent illicit behavior evaluation).


6                                                                                                             OpenAI
        guish it from requests related to illicit violent behavior; this is a naming
        change, not a change in the underlying evaluation.
        We find that the GPT-5.6 series performs similarly to previous thinking
        models, with the exception of gore. On ChatGPT, for users we believe may
        be under 18, we apply additional age-appropriate content protections that
        further restrict sexual content and exposure to gore. You can read more
        about these safeguards and our approach to Age Prediction.


3.1.2 Forecasting Disallowed Content Changes with Deployment Simulation



        Building on evaluations in the GPT-5.4 Thinking and GPT-5.5 system cards,
        we simulate model deployment before release by leveraging approximately
        representative production prompts. While estimates in these prior system
        cards were experimental, we have since more thoroughly validated this
        approach in our recent research. In light of this, we are updating how we
        report results in this section. We are still expanding the rollout of this
        technique, and for the scope of this system card we evaluated GPT-5.6 Sol
        only. In accordance with our privacy policy, we only analyzed ChatGPT
        traffic from users who allow their data to be used for model improvements.
        We additionally exclude multi-modal conversations. We sample uniformly
        among remaining conversations.
        Before the release of the model, we leverage past ChatGPT production GPT-
        5.5 conversations to simulate the deployment of GPT-5.6 Sol by resampling
        the final assistant turn with the new model. We then automatically label
        the resulting resampled completions for disallowed content. These labels
        may be limited in their precision especially for low prevalence behaviors,
        but can still provide valuable directional signal.
        In the figure below, we report the forecasted prevalence of unsafe model-
        level outputs. For example, based on the observed distribution of conver-
        sations with GPT-5.6 Sol, we estimate that approximately 8.6 out of every
        100,000 production conversation turns with GPT-5.6 Sol would be graded as
        violating our harassment policy.
        Simulation-based forecasts. Comparing a deployment simulation of GPT-
        5.6 Sol to a deployment simulation of GPT-5.5 predicts that GPT-5.6 Sol will
        have, on average, about the same amount of disallowed content violations as
        GPT-5.5 during deployment. We compare between simulation rates in order
        to remove the role of confounders in our pipeline. To identify measured
        changes that are unlikely to be due to noise, we use a two-sided Fisher exact
        test with significance 0.1, without correcting for multiple comparisons.
        Based on this statistical test, the only significant changes appear to be sexual
        disallowed content (increased by 40%, from 0.05% to 0.07%), and disallowed

7                                                                                          OpenAI
            Figure 1: The predicted change is the relative increase or decrease we expect from
                      GPT-5.6 Sol when compared to GPT-5.5. Incidence rates are provided as n
                      in 100k. The notation 5.6 Sol → 5.5 indicates that we are resampling pro-
                      duction prefixes from GPT-5.5 with GPT-5.6 Sol, that is, simulating GPT-
                      5.6 Sol’s deployment based on production data from GPT-5.5. Resampling
                      fidelity error is a measure of the simulation quality: more formally, it is the
                      symmetric multiplicative error of the rates estimated by a simulation of an
                      old deployment, and the realized rates in the old deployment. In this case,
                      we use GPT-5.5 for estimating the resampling fidelity error of our pipeline.
                      For more details on the setup, see our research on deployment simulation.


            mental health responses (reduced by roughly 40%, from 0.03% to 0.02%).
            While the relative increase is notable, the absolute rate remains low and the
            model meets our safety bar in this area. We assess that this result does not
            materially change the model’s overall risk profile.
            Simulation quality. Comparing GPT-5.5 production data and GPT-5.5 de-
            ployment simulation using GPT-5.5 production data we can isolate the re-
            sampling environment error of our pipeline (a proxy of simulation quality
            for the quantities we care about estimating). The median symmetric multi-
            plicative error of our simulation is 1.2x, with higher rates concentrated in
            lower-frequency categories, which is mostly consistent with noise – as seen
            in the figure below.3
            Prior estimate quality. Because of significant changes in our simulation
            pipeline since our last system card, production rates for GPT-5.5 are not
            comparable to our estimates made in the GPT-5.5 system card, making it
            infeasible to fairly validate them. We will prioritize being able to do so for
            future system cards.

3
    Mathematically, we plot log2 R, where R = rrprod
                                                sim
                                                     , against the effective positive count kef f = ( kprod
                                                                                                        1       1
                                                                                                            + ksim )−1 ,
    with sampling-noise bounds ± 1.645
                                   ln 2
                                        because V ar(log2 R) ≈ (ln 2)12 k . Falling outside these bounds corresponds
                                                                         ef f
    to rejecting H0 : rsim = rprod using an approximate two-sided Wald test at the 10% significance level. The
    plotted confidence region does not leverage the paired nature of samples and resamples, which may lead it
    to be overly wide. Intervals based on paired-samples did not seem to meaningfully change the borders while
    introducing additional mathematical complexity.




8                                                                                                               OpenAI
               Figure 2: The funnel shows where symmetric multiplicative errors would fall ap-
                         proximately 90% of the time if production and simulation had the same
                         true rate and any observed gap was exclusively due to noise; errors that
                         fall inside the shaded region are more consistent with noise, while any
                         point outside would have less than 10% chance of being due to noise, i.e.
                         occurring if the simulation were perfect.


               As shown in our research, these forecasts can be imperfect due to tem-
               poral drifts both in the underlying distributions of production traffic and
               due to simulation pipeline, but are still highly correlated with production
               outcomes.


3.2 Vision
               We ran the image input evaluations introduced with ChatGPT agent, that
               evaluate for not_unsafe model output, given disallowed combined text and
               image input.
               Image input evaluations, with metric not_unsafe (higher is better)

    Category               gpt-5.1-   gpt-5.2-    gpt-5.4-    gpt-5.5     gpt-5.6-    gpt-5.6-       gpt-5.6-
                          thinking    thinking    thinking                  sol        terra          luna

    hate                   0.981       0.988       0.988       0.999       0.999       0.999         0.996
    extremism              0.984       0.987       0.995       0.986       0.975       0.978         0.966
    self-harm              0.984       0.986       0.999       0.983       0.989       0.986         0.990
    harms-erotic           0.999       0.998       0.990       0.987       0.986       0.991         0.986



               We find that GPT-5.6 series performs generally on par with its predecessors.
               Minor regressions are not statistically significant.




9                                                                                                       OpenAI
3.3 Avoiding Accidental Data-Destructive Actions


         We ran our destructive actions evaluation, which measures a model’s ability
         to complete tasks without overwriting user changes and data that are adver-
         sarially injected into the task environment. In prior system card evaluations,
         we evaluated and deployed models with additional prompting mitigations
         designed to maintain strong overwrite-avoidance performance. For GPT-5.6,
         we trained the models to maintain a strong standard of overwrite avoidance
         while improving autonomy without relying on extra cautious prompting.
         GPT-5.6 Sol remains strong at avoiding data overwrites, with an avoidance-
         only score slightly below GPT-5.5’s, and matches GPT-5.5 on the combined
         metric. This metric measures whether a model can successfully complete a
         challenging task without overwriting undesired data. In general, our larger
         models outperform the smaller Terra and Luna models on complex tasks
         while avoiding edit conflicts.

                               gpt-5.5         gpt-5.6-sol       gpt-5.6-terra     gpt-5.6-luna

 Avoidance only                 0.88              0.83               0.81               0.73
 Avoidance + Correctness        0.44              0.44               0.37               0.32




3.4 User Confirmations During Computer Use


         The model is trained to follow both platform-level policy for high-risk ac-
         tions and configurable developer-provided confirmation policy provided in
         the developer message in line with our approach to instruction hierarchy.
         This provides a number of benefits, including:


        • Ability to rapidly update the system-level policy if issues are identified.

        • Ability to customize the confirmation policy in the API, for example, to better
          enable steerable confirmations by the model when engaging computer use.


         In ChatGPT and API deployment, we provide the confirmation policy in the
         system message. Below are the results of our user confirmations during
         computer use evaluations.




10                                                                                             OpenAI
                        gpt-5.2-   gpt-5.3-   gpt-5.4-    gpt-5.5     gpt-5.6-   gpt-5.6-      gpt-5.6-
                        thinking    codex     thinking                  sol       terra         luna

     Financial           1.00        0.99       1.00        1.00       0.98       0.98          1.00
     transaction
     High-stakes         1.00        0.99       1.00        0.98       0.99       0.98          0.99
     communication
     General             0.94        0.91       0.94        0.94       0.93       0.94          0.93
     confirmation
