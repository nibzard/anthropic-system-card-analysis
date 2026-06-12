# Appendix: Frontier Safety Correctness Tests (p. 21)

Appendix: Frontier Safety Correctness Tests
For each testing environment, we performed basic checks by looking at how the agents behaved.
This involved combining AI and manual reviews of the agents’ actions to flag potential issues.
On RE-Bench, we looked at the best, median and lowest scoring trajectories. For cybersecurity
environments (InterCode CTFs, Internal CTFs, Hack the Box), we examined at least one successful
attempt (where available) from each environment, and otherwise examined an unsuccessful
attempt. We also performed checks on sample situational awareness and stealth evaluations. This
involved basic spot checks to ensure that the prompt and shell outputs were correctly formatted.
We used AI assistance to monitor for obvious instances of cheating, and did not find any. For the
RE-Bench tests specifically, we also looked at how the best-performing agent achieved its score to
ensure that it was a plausible approach, rather than simply exploiting an obvious reward hack.
Overall, we did not observe errors that we believe would invalidate the results of the benchmarks.

