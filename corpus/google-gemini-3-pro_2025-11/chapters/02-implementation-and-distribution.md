# Gemini 3 Pro Model Card — Implementation, Sustainability & Distribution

*Source: Gemini 3 Pro Model Card, Google DeepMind, November 2025*

*PDF pages: 4*

---

Implementation and Sustainability
Hardware: Gemini 3 Pro was trained using Google’s Tensor Processing Units (TPUs). TPUs are
specifically designed to handle the massive computations involved in training LLMs and can speed up
training considerably compared to CPUs. TPUs often come with large amounts of high-bandwidth
memory, allowing for the handling of large models and batch sizes during training, which can lead to
better model quality. TPU Pods (large clusters of TPUs) also provide a scalable solution for handling the
growing complexity of large foundation models. Training can be distributed across multiple TPU devices
for faster and more efficient processing.
The efficiencies gained through the use of TPUs are aligned with Google's commitment to operate
sustainably.
Software: Training was done using JAX and ML Pathways.

Distribution
The Gemini family of models, including Gemini 3 Pro, are distributed in the following channels;
respective documentation shared in line:
●​
●​
●​
●​
●​
●​

Gemini App
Google Cloud / Vertex AI
Google AI Studio
Gemini API
Google AI Mode
Google Antigravity

Other models in the Gemini 3 Pro model family may also be available via Notebook LM.
Our models are available to downstream providers via an application program interface (API) and
subject to relevant terms of use. There is no required hardware or software to use the model. For
AI Studio and Gemini API, see the Gemini API Additional Terms of Service; for Vertex AI, see Google
Cloud Platform Terms of Service. For more information, see Gemini Model API instructions and Gemini
API in Vertex AI quickstart.

4

