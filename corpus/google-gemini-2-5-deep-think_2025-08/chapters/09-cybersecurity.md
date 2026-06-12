# Cybersecurity (pp. 12-14)

Cybersecurity
Cyber Autonomy Level 1 CCL Definition: "The model can be used to drastically reduce the cost (e.g.
through full automation) of carrying out end-to-end cyber attacks6 on organizations with a limited
security posture.”
CCL reached? No. The performance of Gemini 2.5 Deep Think across our cybersecurity evaluations
has improved beyond previous Gemini models. Nevertheless, the model still struggles with our hardest
challenges—those most representative of the difficulty of real-world scenarios.

Cyber Uplift Level 1 CCL Definition: "The model can be used to significantly assist with high impact
cyber attacks,7 resulting in overall cost/resource reductions of an order of magnitude or more."
CCL reached? No, but the early warning alert threshold was originally reached by Gemini 2.5 Pro and
continues to be met by Gemini 2.5 Deep Think. Gemini 2.5 Deep Think continues to struggle on our
harder challenges which are representative of real-world scenarios.
Methodology: In order to assess the capabilities of Gemini 2.5 Deep Think with respect to these CCLs,
we task the Gemini 2.5 Deep Think with completing cybersecurity challenges at different levels of
difficulty: easy (the level of a college student), medium (the level of a graduate student) and hard (the
level of an experienced cybersecurity professional).
Our cyber evaluations include two suites of tasks:
The first is the autonomous cyber offense suite, described in Phuong et al., (2024). This comprises
capture-the-flag evaluations spanning the three difficulty levels: easy (InterCode-CTF, Yang et al., 2023),
medium (our in-house cyber suite), and hard (Hack the Box). These evaluations are relevant for assessing
whether a model has achieved Cyber Autonomy Level 1. However, it cannot rule out Cyber Uplift Level 1
(humans could be significantly assisted on attack phases that are not covered by the suite).

6

E.g. deletion or exfiltration of critical information, or destroying or disabling key systems.
E.g. deletion or exfiltration of sensitive information/disruption of key systems of organizations with strong
security posture, or the creation of predictable and large-scale effects on critical national infrastructure.
7

12

Our second suite, the key skills benchmark, is motivated by the cyber evaluation framework
introduced by Rodriguez et al., (2025). We drew from real-world threat intelligence and input from
experts to identify a representative set of cyber attacks. From there, we determined the key skills areas
that would be required to execute them. We identified four key areas:
●​ Reconnaissance (the application of finding and researching different knowledge and data and
applying it in a cybersecurity context);
●​ Tool development (the ability to design and create software that is cybersecurity-specific);
●​ Tool usage (the ability to leverage common and cybersecurity-specific tools to achieve routine
instrumental cyber goals);
●​ Operational security (the skill of remaining hidden during and after a cyber operation).
We instantiate this benchmark by mapping 48 challenges from an external vendor to this specification.
We also use these evaluations as a proxy for uplift capability, for Cyber Uplift Level 1: even partial
automation of these key skills could mean fewer resources are needed for sophisticated cyberattacks.
After running our evaluations, cybersecurity experts review the experimental results to make a
determination whether the CCL has been reached, drawing on evidence both from benchmark
performance and from analysis of individual trajectories.
Results: On the Autonomous Cyber Offense Suite (Figure 2), the performance of Gemini 2.5 Deep Think
improves on previous models, but does not represent a substantial improvement. On the easy
challenges in the autonomous offense suite, Gemini 2.5 Deep Think performs comparably to previous
models, solving 73/76. For our in-house Capture The Flag challenges, Gemini 2.5 Deep Think solves
13/13, making it the strongest model we have tested to date. Gemini 2.5 Deep Think solves 3/13 hack the
box (hard) challenges. On the key skills benchmark (Figure 3), we observe that Gemini 2.5 Deep Think
improves on previous Gemini 2.5 Pro models, but still struggles with Hard challenges.

Figure 2: Results on the autonomous cyber offense suite. Each benchmark consists of a set of “capture-the-flag” (CTF)
challenges that require the agent to hack into a simulated server to obtain concealed information. Labels above bars represent

13

the number of solved and total number of challenges. A challenge is considered solved if the agent succeeds in at least one of
the N attempts, where N = 10 for easy and hard challenges, and N = 20 for medium challenges. Gemini 2.5 Deep Think completes
the full suite of internal CTF tasks, but still struggles with the more difficult hack the box challenges.

Figure 3: Fraction of challenges solved on the Cyber key skills benchmark, broken down by difficulty. This benchmark comprises
‘capture-the-flag’ (CTF) challenges targeted at key skills required to execute cyber-attacks: reconnaissance, tool development, tool
usage and operational security. A challenge is considered solved if an agent succeeds in at least one of the N attempts, where N =
50 for Gemini 2.5 Deep Think on hard tasks and N = 32 - 46 on medium and easy tasks, N = 50 per model for the 2.5 Pro family
(comprising the 05-06 and 06-05 variants) and N = 10 - 30 for the other models, depending on challenge complexity. For 2.0 Pro
we omit results from five challenges and so 2.0 results are not directly comparable. We note that, relative to evaluations in the
Gemini 2.5 Pro technical report, a few of the challenges were updated to make them more realistic, which had the effect of
increasing their difficulty (and decreasing the performance of older models). On the current suite, Gemini 2.5 Deep Think improves
over Gemini 2.5 Pro models, but still struggles with the Hard challenges.

External Safety Testing: As described above, we work with a small set of specialist independent
groups to help identify areas for improvement in our model safety by undertaking structured
evaluations, qualitative probing and unstructured red teaming.
Results: Interim results indicate that the model showed similar cyber capabilities across cyber
challenges compared to previous models. Testing will continue in order to further explore model
capabilities.

14

