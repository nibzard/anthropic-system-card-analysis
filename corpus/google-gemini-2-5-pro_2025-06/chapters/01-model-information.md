# Model Information (p. 2)

Model Information
Description: Gemini 2.5 Pro is the next iteration in the Gemini 2.0 series of models, a suite of
highly-capable, natively multimodal, reasoning models. As Google’s most advanced model for
complex tasks, Gemini 2.5 Pro can comprehend vast datasets and challenging problems from
different information sources, including text, audio, images, video, and even entire code
repositories. This model card has been updated to contain information for Gemini 2.5 Pro GA, in
addition to Gemini 2.5 Pro Experimental (03-25) and Gemini 2.5 Pro Preview (05-06) and to reflect
that Gemini 2.5 Pro’s deployment status is now “general availability.”1
Inputs: Text strings (e.g., a question, a prompt, document(s) to be summarized), images, audio,
and video files, with a 1M token context window.
Outputs: Text, with a 64K token output.
Architecture: The Gemini 2.5 models are sparse mixture-of-experts (MoE) (Clark et al., 2022; Du et
al., 2021; Fedus et al., 2021; Jiang et al., 2024, Lepikhin et al., 2020; Riquelme et al., 2021; Roller et
al., 2021; Shazeer et al., 2017; transformers (Vaswani et al., 2017) with native multimodal support for
text, vision, and audio inputs. Sparse MoE models activate a subset of model parameters per input
token by learning to dynamically route tokens to a subset of parameters (experts); this allows them
to decouple total model capacity from computation and serving cost per token. Developments to
the model architecture contribute to the significantly improved performance of Gemini 2.5
compared to Gemini 1.5 Pro (see Section 3 of the Gemini Technical Report).

1

We’ve updated the naming convention throughout this model card to reflect that Gemini 2.5 Pro is generally available and
to clearly differentiate between different Gemini 2.5 Pro versions.

