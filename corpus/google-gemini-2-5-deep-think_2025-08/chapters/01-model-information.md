# Model Information (p. 2)

Model Information
Description: Gemini 2.5 Deep Think is an enhanced reasoning model that is part of our Gemini 2.5
family that uses parallel thinking and reinforcement learning to test multiple hypotheses at once.
Inputs: Text strings (e.g., a question, a prompt, document(s) to be summarized), images, audio, and
video files, with a 1M token context window.
Outputs: Text, with a 192K token output.
Architecture: The Gemini 2.5 models are sparse mixture-of-experts (MoE) (Clark et al., 2022; Du et al.,
2021; Fedus et al., 2021; Jiang et al., 2024, Lepikhin et al., 2020; Riquelme et al., 2021; Roller et al., 2021;
Shazeer et al., 2017; transformers (Vaswani et al., 2017) with native multimodal support for text, vision,
and audio inputs. Sparse MoE models activate a subset of model parameters per input token by learning
to dynamically route tokens to a subset of parameters (experts); this allows them to decouple total
model capacity from computation and serving cost per token. Developments to the model architecture
contribute to the significantly improved performance of Gemini 2.5 compared to Gemini 1.5 Pro (see
Section 3 of the Gemini Technical Report).

2

