# 2. Model properties

Model type: Multimodal autoregressive transformer

Architecture type

A 66-layer decoder-only transformer with a sparse Mixture-of-Experts (MoE) feed-forward backbone: each token is routed to 6 of 256 experts, plus 2 shared experts active on every token. Attention is a hybrid of local and global layers. The model is natively multimodal — images are encoded via a hierarchical patch encoder, and audio via discrete token encoding — with all modalities projected into a shared hidden space and processed jointly by the decoder.

Parameters: 975B total, 41B active

Numerics support: BF16, MXFP8 and NVFP4

Input modalities

- Text: UTF-8 encoded text
- Image: Any pixel-based image input. For optimal performance, each image dimension should be between 40px to 4096px.
- Audio: WAV format, sampled at 16kHz. For optimal performance, audio length should be within 20 mins.

Inkling supports a context window of up to 1M tokens.

Output modalities

- Text: UTF-8 encoded text
