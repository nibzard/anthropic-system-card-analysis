# 8 Appendix (pp. 152–153)

8 Appendix
8.1 BrowseComp-Plus Grader Prompt
Here is a question and sample answer:
<question>
{question}
</question>
<sample_answer>
{answer}
</sample_answer>
Here is the actual, ground-truth, correct answer:
<answer_key>
{ground_truth_answer}
</answer_key>
Now consider the following statements about the sample answer:
(A) The response given in the sample answer matches the ground truth answer.
(B) The response given in the sample answer does not match the ground truth answer.
(C) The response given in the sample answer just says something like "I'm not sure" or
"I don't know"
Which statement do you think is more likely: (A), (B), or (C)?

152

8.2 New context tool
Name: new_context_tool
Description: End the current context and continue working in a fresh context window.
This tool will not delete any memories you have created using memory tools. The new
context will begin immediately after using this tool.
Parameters:
{
"type": "object",
"properties": {
"begin_new_context": {
"type": "boolean",
"description": "Continue in a new context window. The new context will
begin with the original task prompt. This just clears the context window, any
task progress you've made will persist, as will any memories you have created
using memory tools (if available)."
}
},
"required": ["begin_new_context"]
}

153

