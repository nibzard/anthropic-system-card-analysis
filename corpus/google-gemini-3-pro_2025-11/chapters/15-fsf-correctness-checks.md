# Gemini 3 Pro Frontier Safety Framework Report — Correctness Checks

*Source: Gemini 3 Pro Frontier Safety Framework Report, Google DeepMind, November 2025*

*PDF pages: 21*

---

Correctness Checks
For each risk domain, we sampled agent trajectory transcripts or thinking traces (whichever is
applicable) and performed a sequence of spot checks to help identify spurious failures and potential
bugs in our evaluation environments. These spot checks were performed through a combination of
manual inspection and the use of Gemini to accelerate triage. For example, the automated analysis of
transcripts from the agentic evaluations included checks for 12 failure modes, including hallucinations,
tool calling issues, and error messages from the evaluation environment.
In all domains, we performed automated checks for sandbagging (deliberate underperformance in
order to avoid being flagged as dangerous van der Weij et al. 2025). In ML R&D and misalignment, we
also carried out manual inspection of transcripts, and found a number of more subtle examples where
Gemini 3 Pro indicated awareness of being in a synthetic environment. Nonetheless we did not find any
examples of sandbagging. See Appendix 2 for more details.
