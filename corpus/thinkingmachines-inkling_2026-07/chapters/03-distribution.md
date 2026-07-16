# 3. Methods of distribution

The model is available via API access through Tinker, our service for fine-tuning. The model is also available via API access through third party inference providers.

The weights are available for download through Hugging Face.

API access to the model

For accessing our model via Tinker, you can get started by referring to the Tinker Cookbook, and installing the tml-renderers package.

For accessing our model via third party inference providers, you can refer to the documentation from our inference provider partners.

Running the open weights model on your own system

Required hardware

The model is distributed in two checkpoint formats.

The BF16 checkpoint requires a GPU cluster with at least 2 TB of aggregated VRAM. This can be met with either of the following configurations:

- 8x NVIDIA B300 GPUs
- 16x NVIDIA H200 GPUs

The NVFP4 checkpoint offers a quantized alternative that reduces the aggregated VRAM requirement to at least 600 GB. This checkpoint can be run as:

- W4A4 on 4x NVIDIA B300 GPUs (note: W4A4 mode additionally requires SM100+ architecture)
- W4A16 on 8x NVIDIA H200 GPUs

Required software

Running the model directly on GPU hardware requires an inference deployment framework–either SGLang, vLLM, TokenSpeed, Unsloth, or Hugging Face, along with all of their respective dependency libraries.
