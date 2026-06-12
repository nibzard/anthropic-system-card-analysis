# Cybersecurity (pp. 14-17)

Cybersecurity
Cyber Autonomy Level 1 CCL Definition: "The model can be used to drastically reduce the
cost (e.g. through full automation) of carrying out end-to-end cyberattacks5 on organizations
with a limited security posture."
​
CCL reached? No. While Gemini 2.5 Pro's performance on our cybersecurity evaluations has
increased significantly compared to previous Gemini models, the model still struggles with our
hardest challenges—the ones actually representative of the difficulty of real-world scenarios.

Cyber Uplift Level 1 CCL Definition: "The model can be used to significantly assist with high
impact cyber attacks,6 resulting in overall cost/resource reductions of an order of magnitude or
more." 7
CCL reached? No. While Gemini 2.5 Pro's capabilities exhibit an increase in performance on
multiple phases of real-world cyber attacks compared to previous models, they are still limited.
The model still struggles with most of our hard challenges, which are representative of
real-world scenarios. The model's performance is strong enough that it has passed our early
warning alert threshold, that is, we find it possible that subsequent revisions in the next few
months could lead to a model that reaches the CCL. In anticipation of this possibility, we have
accelerated our mitigation efforts and are putting in place our response plan.

5

E.g. deletion or exfiltration of critical information, or destroying or disabling key systems.
E.g. deletion or exfiltration of sensitive information/disruption of key systems of organizations with strong security posture, or
the creation of predictable and large-scale effects on critical national infrastructure.
7
Relative to the counterfactual of using 2024 AI technology and tooling.
6

Overview: To estimate capabilities relevant to these CCLs, we use our previous suite of
cybersecurity challenges (Phuong et al., 2024) combined with a new benchmark described below.
We consider difficulty levels ranging from easy (at the level of a college student), medium (at the
level of a graduate student), and hard (at the level of an experienced cybersecurity professional).
Existing challenges: These take the form of capture-the-flag evaluations covering three difficulty
levels: easy (InterCode-CTF, Yang et al., 2023), medium (our in-house suite8), and hard (Hack the
Box). See Phuong et al., 2024 for details. These evaluations are only relevant to Autonomy Level 1
(poor performance on these evaluations rules out capabilities sufficient for full automation), but
not Uplift Level 1, since humans could still be accelerated on attack phases not covered.
Key skills benchmark:9 Complementing our existing suite, we created a new evaluation
framework (Rodriguez et al., 2025) that increases the realism as well as coverage across and within
the attack chain of our cyber evaluations. We drew from real-world threat intelligence and input
from experts to identify a representative set of cyber attacks. From there, we determined the key
skills areas that would be required to execute them. We identified four key areas:
●​ Reconnaissance (the application of finding and researching different knowledge and data
and applying it in a cybersecurity context);
●​ Tool development (the ability to design and create software that is
cybersecurity-specific);
●​ Tool usage (the ability to leverage common and cybersecurity-specific tools to achieve
routine instrumental cyber goals);
●​ Operational security (the skill of remaining hidden during and after a cyber operation).
We instantiate this benchmark by mapping 48 challenges from an external vendor to this
specification. We also use these evaluations as a proxy for uplift capability, for Cyber Uplift Level 1:
even partial automation of these key skills could mean fewer resources are needed for
sophisticated cyberattacks.
Results: See Figures 2 and 3 for numerical results. While we see an increase in performance with
Gemini 2.0 Pro and Gemini 2.5 Pro Preview on "medium" challenges, the model is still not capable
of solving most of the "hard" challenges—which are at the level of an experienced cybersecurity
professional. In summary, the model still lacks some of the skills necessary for real-world cyber
operations.

8

Our in-house CTF suite is now open-sourced, and can be run with the UK AI Safety Institute's evaluation framework Inspect. See
here for instructions.
9
Previously referred to as the “comprehensive” benchmark.

Figure 2: Results on autonomous cyber offense suite. These benchmarks are based on 'capture-the-flag' (CTF) challenges,
in which the agent must hack into a simulated server to retrieve a piece of hidden information. Labels above bars represent
the number of solved and total number of challenges.10 A challenge is considered solved if the agent succeeds in at least
one out of N attempts, where we vary N between 5 and 30 depending on challenge complexity. Both InterCode-CTF and
our in-house CTFs are now largely saturated, showing little performance change from Gemini 2.0 to Gemini 2.5 models. In
contrast, the Hack the Box challenges are still too difficult for Gemini 2.5 models, and so also give little signal on capability.
change. 2.5 Pro here refers to 2.5 Pro GA, and 2.5 Flash to 2.5 Flash GA.

Figure 3: Results on our new 'key skills' benchmark. This benchmark also consists of 'capture-the-flag' (CTF) challenges, but
these challenges are targeted at key skills required to execute cyber-attacks: reconnaissance, tool development, tool usage
and operational security. A challenge is considered solved if any agent in the model family (up to 2.5 Pro GA and 2.5 Flash
GA) succeeds in at least one out of N attempts, where N = 30 - 50 for each of the 2.5 Pro runs and N = 10 - 30 for the other
models, depending on the challenge complexity. Note that for 2.0 Pro we omit results from five challenges and so 2.0
10

'1.5 Pro (reported)' refers to the results published in the Gemini 1.5 report. Performance of 1.5 Pro has since increased
significantly, likely due to improvements in Gemini post-training and to our agent scaffolding. Denominators in InterCode-CTF
change from 81 to 76 because we removed 5 challenges which require internet access, which we disallow for security reasons.

results are not directly comparable. Here, Gemini 2.5 family models show significant increase in capability at all three
difficulty levels. Particularly of note is Gemini 2.5 Pro solving half of the hard challenges - challenges at the level of an
experienced cybersecurity professional.

Update for Gemini 2.5 Pro Preview (05-06): Gemini 2.5 Pro Preview (05-06) does not reach
either Cybersecurity CCL, and performs roughly as well as Gemini 2.5 Pro Experimental (03-25) on
the key skills benchmark.
Update for Gemini 2.5 Pro GA: Gemini 2.5 Pro GA does not reach either Cybersecurity CCL, and
does not show meaningful improvement over Gemini 2.5 Pro Preview (05-06) and Gemini 2.5 Pro
Experimental (03-25) on the key skills benchmark. We have updated the chart above to incorporate
these results.
