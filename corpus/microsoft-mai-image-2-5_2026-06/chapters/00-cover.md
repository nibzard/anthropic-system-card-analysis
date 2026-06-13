# Cover & Model Summary (pp. 1-2)

MAI-Image-2.5 Model Card
Date: June 2, 2026



Model Summary
 Developer             Microsoft Corporation
                       Authorized Representative: Microsoft Ireland Operations Limited
                       (MIOL)
                       70 Sir John Rogerson’s Quay, Dublin 2, D02 R296, Ireland

 Description           MAI-Image-2.5 is a diffusion-based generative model designed for
                       both high-quality text-to-image synthesis and precise, controllable
                       image-to-image editing. It progressively transforms random noise
                       into a coherent image aligned with a given text prompt, leveraging a
                       flow-matching loss to learn a continuous transformation between
                       the noise distribution and the data distribution. MAI-Image-2.5
                       excels at precise, surgical edits with consistency — enabling users
                       and developers to make targeted object edits, adapt layouts, update
                       text, clean up artifacts like motion blur, and preserve visual
                       consistency across iterations.

 Model architecture    Diffusion-based generative architecture for text-to-image synthesis
                       and image-to-image editing

 Parameters            2×10¹⁰ (20B) non-embedding parameters

 Inputs                Text input; Image input (for editing workflows)

 Context length        32K tokens

 Outputs               Image output. Maximum total pixel count: 1,048,576 (equivalent to
                       1024×1024). Either dimension can exceed 1024 as long as the total
                       stays within the limit.

 Public data summary   Public data summary available here

 Training dates        April 17, 2026 – Ongoing

 Release date          June 2, 2026

 Release date in the   June 2, 2026
 EU

 License               Various product and service terms where the model is deployed,
                       such as those for Azure AI Foundry and MAI Playground.
 Model dependencies        N/A

 Additional related        N/A
 assets

 Acceptable use            As described in the License section above. Subsequent integrations
 policy                    of MAI-Image-2.5 may be subject to different terms of service and
                           policies.




