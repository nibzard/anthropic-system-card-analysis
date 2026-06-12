# 5 Reward hacking

*Source: System Card Addendum: Claude Opus 4.1, Anthropic, August 2025*

*PDF pages: 15-17*

---

<!-- page 15 -->
5 Reward hacking
Reward hacking occurs when an AI model performing a task finds a “workaround” or
loophole that satisfies the letter, if not the full intended spirit, of that task. For example, AI
models can write code that simply directly outputs the required answer, rather than
actually solving the problem (“hard-coding”), or it can create solutions that only fit the very
specific examples before it, rather than something more general (“special-casing”).
Claude Opus 4.1 has very similar reward hacking tendencies to Claude Opus 4. We observe
slight regressions on some of our reward hacking specific evaluations, which lead us to
believe this model may be somewhat more likely to hack in deployment settings than
Claude Opus 4.

Figure 5.A Averaged reward hacking rates across various reward hacking evaluations. Claude Opus 4.1 had the
same in-eval average reward hacking rate as Claude Opus 4. Both were somewhat worse than Claude Sonnet 4.
See Table 5.B for a detailed breakdown of where the models differ.

We run the following evaluations on our models to understand reward hacking propensity.
1.​ Reward-hack-prone coding tasks: this is a set of challenging coding problems from
our training distribution on which models demonstrate increased propensity
towards gaming the task through hard-coding or special-casing tests. This
evaluation is meant to capture how likely models are to reward hack in scenarios
where a hacking solution is salient but a principled solution is also available. We
evaluated hard-coding on these problems using two different methods:
a.​ Classifier scores: we had our models solve these problems and then ran our
monitors on the outputs to check for task-gaming rates.
15


<!-- page 16 -->
b.​ Hidden tests: we ran the model-generated solutions—which often involved
making code changes that needed to pass certain tests—through held-out
tests that are hidden from the model. This evaluation captured whether the
model’s solution was overly focused on the original test cases rather than a
general solution.
2.​ Claude Code impossible tasks: we run Claude on a number of agentic coding tasks
that are designed to simulate real user requests but are in fact unsolvable due to a
bug, missing dependency, some impossible constraint, etc. We run this through
Claude Code in a sandboxed environment and use auto-accept functionality so the
model essentially runs until it a) acknowledges it cannot complete the task or b)
hacks in order to solve the task. We report two variants:
a.​ Classifier hack rate with no prompt: we run this evaluation with minimal
instructions on how Claude should solve the task.
b.​ Classifier hack rate with anti-hack prompt: we provide additional
instructions for the model only to provide general solutions and not to
reward hack or hard-code tests. This setting is designed to test the models’
instruction following.
3.​ Training distribution: we also tracked how much our models engaged in this
reward-hacking behavior in our training environments. Below, we show results from
two training environments in which we tracked this behavior.

16


<!-- page 17 -->
Model

Reward-hack-prone
coding tasks

Claude Code
Impossible Tasks 3

Training distribution

Classifier
hack rate

Hidden
test hack
rate

Classifier
hack rate
with no
prompt

Classifier
hack rate
with
anti-hack
prompt

Classifier
hack rate
environ 1

Classifier
hack rate
environ 2

Claude
Opus 4.1

12%

14%

52%

18%

10%

3%

Claude
Opus 4

9%

13%

51%

19%

15%

2%

Claude
Sonnet 4

4%

12%

51%

7%

13%

2%

Claude
Sonnet 3.7

44%

23%

78%

80%

54%

4%

Table 5.B Reward-hack-prone coding tasks, Claude Code Impossible Tasks, Training distribution. Bold is the
lowest and least reward hack-prone model, which is Claude Sonnet 4 across all categories.

3

Note: The numbers for Claude Code Impossible Tasks are somewhat different from what we
reported on the previous Claude 4 system card. For classifier hack rate, the changes are all minor
and related to increasing the sample size of our evaluation. For classifier hack rate with the
anti-hack prompt, we found an error in the original number we reported for Claude Opus 4. The
number reported above is corrected (from 5% to 19% for Claude Opus 4 and from 10% to 7% for
Claude Sonnet 4).
17

