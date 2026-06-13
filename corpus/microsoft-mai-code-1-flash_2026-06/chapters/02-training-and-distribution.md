# Training Disclosure & Distribution (pp. 3-4)

Training disclosure
Training, testing and validation

MAI-Code-1-Flash was trained end to end by Microsoft on carefully curated data using
Microsoft infrastructure and data pipelines. The development pipeline spans pretraining,
midtraining, supervised fine-tuning, and reinforcement learning, starting from MAI-
Thinking-1's mid-training checkpoint.

A lightweight supervised fine-tuning stage on curated instruction-following and agentic
task data was applied on top of that mid-training checkpoint to establish reliable
instruction- and format-following behavior. An additional "mid2" training phase used
approximately 2 million diverse synthetic agentic tasks, organized into two progressive
stages from simpler to more complex scenarios. A final large-scale reinforcement learning
stage was conducted on diverse agentic tasks spanning more than 150,000 environments
to strengthen per-token intelligence and end-to-end task quality. Synthetic data techniques
— including prompt rewriting, rubrics synthesization, process supervision, and repo-level
synthesization — were used throughout to maintain learnability as the model improved.

For testing and validation, MAI-Code-1-Flash was evaluated using both public benchmarks
and internal benchmarks built from real developer scenarios. All evaluations were run with
the GitHub Copilot production harness used to serve users, covering software engineering
tasks, repository question answering, refactoring, and telemetry-grounded tasks adapted
from real GitHub Copilot usage, so offline measurements reflect real-world model
behavior.
Distribution
Distribution channels

Available only in GitHub Copilot in Visual Studio Code at launch, starting with a fraction of
individual users. No additional setup is required; GitHub Copilot may route tasks to MAI-
Code-1-Flash through the Auto picker, or the model may be available directly in the model
picker as rollout progresses. Any future release formats, such as API release, would be
accompanied by an update to the relevant documentation.

