# Implementation and Sustainability (p. 3)

Implementation and Sustainability
Hardware: Gemini 2.5 Deep Think was trained using Google’s Tensor Processing Units (TPUs). TPUs are
specifically designed to handle the massive computations involved in training LLMs and can speed up
training considerably compared to CPUs. TPUs often come with large amounts of high-bandwidth
memory, allowing for the handling of large models and batch sizes during training, which can lead to
better model quality. TPU Pods (large clusters of TPUs) also provide a scalable solution for handling the
growing complexity of large foundation models. Training can be distributed across multiple TPU devices
for faster and more efficient processing.
The efficiencies gained through the use of TPUs are aligned with Google's commitment to operate
sustainably.
Software: Training was done using JAX and ML Pathways.

3

