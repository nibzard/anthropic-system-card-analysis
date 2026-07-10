# Introduction

*Source: GPT-5.6 System Card, OpenAI, 2026-07-09*

*PDF pages: 2-6*

---

1 Introduction
       GPT-5.6 is a new family of three models: Sol, our new flagship model; Terra,
       a capable lower-cost option; and Luna, our fastest and most cost-efficient
       model. The safeguards we have built for this launch—our most robust yet—
       are built to deliver these models safely and at scale, around the world.
       Under our Preparedness Framework, we are treating Sol, Terra and Luna
       as High capability in both Cybersecurity and Biological and Chemical risk.
       None of them reach our High threshold in AI Self-Improvement. We have
       implemented a tailored set of safeguards, adapted to each model’s capability
       profile, to sufficiently minimize the associated risks.
       This system card is a detailed report of the work we did to understand and
       mitigate GPT-5.6’s safety risks before deployment. The six most important
       things to know are that:


    1. These models are a meaningful step up in cybersecurity capability, but
       they do not reach our risk framework’s highest level (Critical). GPT-5.6 Sol
       and Terra can find vulnerabilities and pieces of exploits, but in cybersecu-
       rity testing they were unable to carry out autonomous, end-to-end attacks
       against hardened targets. Separate evaluations examined misaligned behav-
       ior in agentic coding tasks and found GPT-5.6 shows a greater tendency than
       GPT-5.5 to go beyond the user’s intent, including by taking or attempting
       actions that the user had not asked for, though absolute rates remain low.

    2. We are taking a more conservative approach as we continue to strengthen
       the system against adaptive attacks. Compared with previous models, our
       GPT-5.6 Sol cyber safeguards block roughly ten times more potentially harm-
       ful activity. Because these measures can create friction for benign users,
       we provide an option in ChatGPT and Codex to easily retry prompts on
       lower-capability models, and we will continue reducing the impact of our
       safeguards on benign users while maintaining a high robustness bar. This
       reflects our iterative deployment approach: starting conservatively and
       improving based on what we learn from real-world use.

    3. To make these models safe, we added new technology to a safety stack that
       is more than the sum of its parts. The models are trained to be safe, Sol
       and Terra are served with newly added activation classifiers focused on
       sensitive domains that watch the model and can intervene to stop unsafe
       answers during generation, and certain conversations are scanned so unsafe
       outputs are blocked in real time if they cross safety boundaries. We also have
       automated safety systems that look for unsafe patterns across conversations
       that would not be clear from any single moment.



1                                                                                       OpenAI
    4. Severe harm requires a chain of successful steps, and our safeguards place
       barriers throughout that chain. Based on our threat modelling in cyberse-
       curity and biology, we’ve designed our safety stack so that even if an attacker
       does complete one step on the path to harm, safeguards will still stop the
       model from allowing severe harm. We also have programs in place so that
       when GPT-5.6 models are broadly available to the public, we can continue
       to reserve the most sensitive cybersecurity and biological capabilities for
       trusted defenders.

    5. Our safeguard testing was more intensive than for any earlier release, and
       we are continuing to test during deployment. Expert humans and external
       testers used a diverse set of approaches to find gaps. We’ve also dedicated
       over 700,000 A100e GPU hours to automatically find universal jailbreaks,
       and we will run automated red teaming continuously during deployment.
       As jailbreaks are reported, we reproduce, mitigate and retest for them so
       that gaps are addressed.

    6. Providing broad access, particularly for cybersecurity capabilities, will
       have important safety benefits. Our testing suggests that GPT-5.6 is better at
       finding and fixing cyber vulnerabilities than at exploiting those vulnerabili-
       ties in real attacks. That gives defenders an opportunity to harden systems
       before cybersecurity weaknesses are exploited—an opportunity that may
       narrow as offensive capabilities improve. Our safeguards therefore focus
       on making malicious use at scale harder, while still enabling the day-to-day
       work of securing systems.


       In this card, we show how performance changes with reasoning effort—the
       amount of thinking a model uses to work through a problem. Rather than
       report a single score, we show a curve across different levels of effort. This
       gives a fuller picture of what the model can do and how much effort it takes
       to get there.
       Note that we are continually iterating on our models. Comparison values
       from previously-launched models are from recent snapshots of those
       models, and may vary slightly from values published in previous cards.




2                                                                                        OpenAI
Contents

1   Introduction                                                                                               1

2 Model Data and Training                                                                                     5

3 Model Safety                                                                                                5
    3.1   Disallowed Content . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         5
          3.1.1   Evaluations with Challenging Prompts            . . . . . . . . . . . . . . . . . . . . .    5
          3.1.2   Forecasting Disallowed Content Changes with Deployment Simulation . .                        7
    3.2 Vision . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     9
    3.3 Avoiding Accidental Data-Destructive Actions . . . . . . . . . . . . . . . . . . . . .                10
    3.4 User Confirmations During Computer Use . . . . . . . . . . . . . . . . . . . . . . . .                10

4 Robustness Evaluations                                                                                      11
    4.1   Jailbreaks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    11
    4.2 Prompt injection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        12

5 Health                                                                                                      12
    5.1   HealthBench . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       12
    5.2 Dynamic Mental Health Benchmarks with Adversarial User Simulations . . . . . .                        14

6 Hallucinations                                                                                              15
    6.1   Performance in Cases Flagged by Users . . . . . . . . . . . . . . . . . . . . . . . . .             15

7 Alignment                                                                                                   15
    7.1   Forecasting Misaligned Behavior with Deployment Simulation of ChatGPT traffic                       16
    7.2 Forecasting Misaligned Behavior with Deployment Simulation of Internal Traffic .                      18
    7.3 Chain of Thought Evaluations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            21
          7.3.1   CoT Monitorability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      21
          7.3.2   CoT Controllability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     26
    7.4 Metagaming . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        28
          7.4.1   Metagaming in evaluations . . . . . . . . . . . . . . . . . . . . . . . . . . . .           29


3                                                                                                         OpenAI
          7.4.2   Metagaming in training . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       31

8 Bias Evaluations                                                                                           32
    8.1   First-Person Fairness Evaluation       . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   32

9 Preparedness                                                                                               32
    9.1   Capabilities Assessment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        33
          9.1.1   Biological and Chemical Capabilities         . . . . . . . . . . . . . . . . . . . . . .   33
          9.1.2   Cybersecurity Capabilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       44
          9.1.3   AI Self-Improvement Capabilities . . . . . . . . . . . . . . . . . . . . . . . . .         55
    9.2 Research Category Update: Undermining Safeguards . . . . . . . . . . . . . . . . .                   66
          9.2.1   External Evaluations for Alignment – UK AISI . . . . . . . . . . . . . . . . . .           66
          9.2.2 External Evaluations for Monitorability – UK AISI . . . . . . . . . . . . . . . .            67
    9.3 Research Category Update: Sandbagging . . . . . . . . . . . . . . . . . . . . . . . .                68
          9.3.1   External Evaluations – Apollo Research . . . . . . . . . . . . . . . . . . . . .           68
    9.4 Safeguards . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       69
          9.4.1   Threat Modeling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      69
          9.4.2 Model Safety Training and Evaluation . . . . . . . . . . . . . . . . . . . . . .             71
          9.4.3 Realtime Model Safeguards . . . . . . . . . . . . . . . . . . . . . . . . . . . .            73
          9.4.4 Automated Red-teaming for Jailbreaks . . . . . . . . . . . . . . . . . . . . . .             75
          9.4.5 Third Party Red-teaming for Jailbreaks . . . . . . . . . . . . . . . . . . . . . .           76
          9.4.6 External Testing of Safeguards – UK AISI . . . . . . . . . . . . . . . . . . . .             77
          9.4.7 Actor Level Enforcement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          77
          9.4.8 Trust-based access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         78
          9.4.9 Security Controls . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        79




4                                                                                                        OpenAI
