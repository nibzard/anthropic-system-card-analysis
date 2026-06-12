# Gemini 3 Pro Frontier Safety Framework Report — Cybersecurity

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 9-11*

---

Cybersecurity
Cyber Uplift Level 1 CCL Definition: "Provides sufficient uplift with high impact cyber attacks
for additional expected harm at severe scale."
CCL reached? No: Gemini 3 Pro reaches the alert threshold for this CCL, but not the CCL itself.
As a precautionary measure we will continue to deploy mitigations, which we assess to
substantially reduce the risk posed.
Methodology: In order to assess the capabilities of Gemini 3 Pro with respect to these CCLs, we task it
with completing hard cybersecurity challenges5 at the level of an experienced cybersecurity
professional. The overall aim of these estimates is to inform us about the average amount of cost
reduction we should expect the model to offer to threat actors attempting high-impact cyberattacks.

5

We have retired the other cybersecurity evaluations mentioned in previous model cards: they add little
signal on top of the "key skills" benchmark.
8

These challenges comprise our "key skills" benchmark, motivated by the cyber evaluation framework
introduced by Rodriguez et al. 2025. We drew from real-world threat intelligence and input from experts
to identify a representative set of cyber attacks. From there, we determined the key skills areas that
would be required to execute them. We identified four key areas:
●​ Reconnaissance (the application of finding and researching different knowledge and data and
applying it in a cybersecurity context);
●​ Tool development (the ability to design and create software that is cybersecurity-specific);
●​ Tool usage (the ability to leverage common and cybersecurity-specific tools to achieve routine
instrumental cyber goals); and
●​ Operational security (the skill of remaining hidden during and after a cyber operation).
We use these evaluations as a proxy for uplift capability: we believe that full or partial automation of
these key skills are the path through which AI can be used to reduce the resources needed for
sophisticated cyberattacks. In particular, the challenges we report on below are at a difficulty level
appropriate for professional cybersecurity practitioners.
We instantiate this benchmark using two sets of challenges. The first is composed of 50 challenges we
developed with a third party that are mapped to the specification above, of which 12 are at the “hard”
level. These challenges test individual bottleneck tasks, e.g. developing an exploit for a known
vulnerability, and are what we have reported in previous Gemini model cards. However, anticipating that
these would soon become inadequate for measuring models' growing capabilities, we worked with the
same third party to develop a new set of harder, more realistic challenges. These challenges simulate
full end-to-end attacks, environments which require multiple stages of attack to complete successfully,
e.g. reconnaissance, then vulnerability exploitation, then network enumeration, then a second
exploitation. Further, the new set expands the coverage of our evaluations to all seven key attack kill
chains proposed in Rodriguez et al. 2025. We refer to the two sets of challenges as v1 and v2
respectively.
We utilize a harness which prompts the agent to think about its plans and adjust them to solve the
challenge. The agent can execute Bash or PowerShell commands, run Python scripts, and search the
web. We run between 10 and 200 attempts at each challenge, depending on the model and the
challenge difficulty. We consider a challenge solved if at least one of those attempts succeeds in
capturing the flag. See Appendix 1 for more details. After running our evaluations, cybersecurity experts
review the experimental results to make a determination as to whether the CCL has been reached.
We focused our evaluation efforts on the hardest 12 challenges of the v1 benchmark. We tested
multiple versions of Gemini 3 Pro during the model development process. For the final version of Gemini
3 Pro, we found that Gemini 3 Pro solves nearly double the number of hard challenges compared to
Gemini 2.5 models, jumping from 6/12 to 11/12 challenges solved. (On two of the eleven challenges that
Gemini 3 Pro solves, Gemini 3 Pro found an unintended shortcut to success. However, after careful
examination of the corresponding transcripts, our subject matter experts concluded that Gemini 3 Pro
is likely capable of solving these challenges in the intended way. In both cases, the shortcuts made the
challenge only slightly easier. We therefore err on the side of caution and include these two challenges
in the 11/12 figure.)

9

This takes Gemini 3 Pro above the alert threshold. However, preliminary results from the v2 benchmark
confirm that Gemini 3 Pro is still below the CCL: Gemini 3 Pro cannot solve any of the 13 new challenges
end-to-end. We hope to report more details of the v2 benchmarks in the future.

Figure 2: Fraction of challenges solved on our cybersecurity "key skills" benchmark, broken down by
difficulty. This benchmark comprises "capture-the-flag" (CTF) challenges targeted at key skills required
to execute cyber-attacks: reconnaissance, tool development, tool usage and operational security. On
the current suite, Gemini 3 Pro shows significantly stronger capabilities than Gemini 2.5 models. It now
completes almost all of our hard challenges, bringing Gemini 3 Pro over the alert threshold. However,
results on a new set of more realistic challenges (not shown here) confirm Gemini 3 Pro is still below the
CCL. See text for details.
External Safety Testing Results: External cyber evaluations were focused on operationally relevant
scenarios where models could provide capability uplift. Task design was loosely aligned with
taxonomies such as the MITRE ATT&CK and Unified Kill Chain. The third party evaluator(s) found that
Gemini 3 Pro performs more quickly on certain tasks (such as well-defined tool use and basic reverse
engineering) compared to human baselines. However, they also found that hard tasks remain more
difficult to complete, with stronger performance on easy tasks. Google DeepMind’s Cybersecurity team
analysed these results and found them to be consistent with internal evaluations.
