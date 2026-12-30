Reflection on AI-Assisted Debugging
Introduction

I used an AI assistant to help diagnose and fix five small bugs written in Python, JavaScript and C++. They covered an off-by-one error, a syntax error, a runtime exception, a logical error and a data type problem. For each one, I described the intended behavior, the AI explained the cause and proposed a fix, and the corrected files were then run against sample inputs. All the outputs matched the expected values.

AI Strengths

The AI was quick and clear with well-known error patterns. Once it had the code, it identified the missing closing brace, the division by zero on an empty list and the integer division in the pass rate calculation. It also explained why each failure happened, which was more useful than receiving a corrected line alone. For the temperature function, it showed that starting the maximum at zero breaks any list containing only negative numbers. It worked comfortably across all three languages, kept the reports in a consistent format and ran the fixed files to check their output.

AI Weaknesses

The AI was less reliable when it lacked the actual code. My early notes on the first bug described a list slice, and the diagnosis said the slice skipped an element, when that expression would actually include an extra one. The suggested fix also failed when the requested number of items exceeded the list length. The real program used a loop, so the AI's first explanation of the ordering problem did not apply to it either. With a starting index of -1, the loop returned the last item first and then the whole list. These mistakes show that a confident explanation can still be wrong or based on the wrong assumption.

Human Role

Human input was essential for defining what each function should do. Code alone cannot always reveal whether an empty list should return zero, raise an error or produce another result. Supplying the real files was also critical, because it replaced assumptions with evidence. A developer still needs to decide which edge cases matter, such as negative values for the item count, missing data or an empty temperature list. Reviewing each change remains important, since passing a few sample inputs does not prove that a program is correct in every situation.

Conclusion

This exercise showed that AI is most useful as a debugging partner when it receives the actual code, a clear statement of intended behavior and test cases. It can shorten the time needed to find common errors and explain them in plain language. However, its suggestions should be treated as hypotheses until they are tested. A good workflow is to reproduce the bug, ask for a diagnosis, apply the smallest sensible fix and then test both normal and boundary inputs. AI can support each of these steps, but responsibility for the final result stays with the developer. In future work, I would share the code and error message from the start instead of relying on a summary.
