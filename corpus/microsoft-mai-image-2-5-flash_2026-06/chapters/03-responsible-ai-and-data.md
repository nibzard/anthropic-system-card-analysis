# Responsible AI Considerations & Data Overview (pp. 3-4)

Responsible AI Considerations
Despite technical mitigations such as data filtering and content classifiers applied at the system
level, image generation models are assumed to be able to produce harmful or unexpected
content based on user requests. Common risk areas associated with image generation models
include violent or gory content, sexual content or nudity, depictions of public figures, and
replication of trademarked or other protected material.
MAI-Image-2.5-Flash includes layered safety guardrails, with prompt and output filtering to help
detect and block harmful, abusive, or policy-violating content. These mitigations are designed to
support safer use across consumer and developer workflows.

Data Overview
Training, Testing, and Validation Datasets
The training dataset consists of paired images and text descriptions, where each caption
provides a detailed account of the visual content. The data spans a broad, general-purpose
domain including everyday objects, natural scenes, people, and abstract concepts, making it
suitable for open-domain text-to-image generation and image editing.
The dataset combines visual data (images) with natural language text, enabling multimodal
learning. These characteristics — broad domain coverage and multimodal pairing — are directly
aligned with the model’s purpose: to generate high-quality, semantically aligned images from
text prompts and to perform controllable edits across a wide range of scenarios.
To read more about the data used to train MAI-Image-2.5-Flash, please see the public data
summary.

