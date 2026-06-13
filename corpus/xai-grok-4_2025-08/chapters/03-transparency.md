# 3 Transparency (p. 7)

3

Transparency

To mitigate catastrophic risks from AI, we provide to the public visibility to the development and
deployment of our frontier AI models. Transparency into AI progress can help developers coordinate
safety efforts, governments enact sensible legislation, and the public stay abreast of the benefits and
risks of AI. In an effort to increase visibility, we document our training process (Section 3.1) and our
system prompts (Section 3.2).

3.1

Data and Training

Grok 4 is first pre-trained with a data recipe that includes publicly available Internet data, data
produced by third-parties for xAI, data from users or contractors, and internally generated data. We
perform data filtering procedures on the training data, such as de-duplication and classification, to
ensure data quality and safety prior to training. In addition to pre-training, our recipe uses a variety
of reinforcement learning techniques—human feedback, verifiable rewards, and model grading—along
with supervised finetuning of specific capabilities.

3.2

Product Transparency

We publish system prompts for our consumer products at: https://github.com/xai-org/grokprompts. This allows the public greater visibility into the explicit instructions that Grok receives.

7
