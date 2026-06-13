# Benchmarking Methodology & Public Data Summary (pp. 6)

Benchmarking methodology
SWE-Bench Verified, SWE-Bench Pro, and SWE-Bench Multilingual were evaluated in the
same VS Code-based harness used to evaluate production GitHub Copilot workflows. Pass
rates are measured end to end, with repository context, tool calls, and verification
included, rather than in a stripped-down benchmark environment. Solution length is
reported as the average number of tokens used per completed task; shorter responses are
better when pass rates are comparable. All compared models were evaluated in the same
harness with the same settings to keep the comparison consistent.

Public data summary
Pre-training used a data mixture combining diverse, high-quality sources — including web
text, code, books, and technical documents — carefully deduplicated and filtered to
maximize knowledge coverage while reducing memorization of low-quality content. Post-
training used synthetic and open-source coding datasets spanning SWE task completion
(SWE-Bench variants, repository sampling, and bug-bounty data), codebase question
answering (repository- and file-level QA), and instruction following for developer workflows
(debug, explain, build, and improve). To read more about the data used to train MAI-Code-
1-Flash, please see the public data summary here.
