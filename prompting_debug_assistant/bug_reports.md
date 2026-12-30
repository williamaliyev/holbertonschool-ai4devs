 Bug Report – bug1.py
Summary: Off-by-one error in the loop's start index.
Root Cause: start = len(items) - n - 1 began one position too early, and became -1 when n == len(items).
Resolution: Changed to start = max(len(items) - n, 0).
Lesson Learned: Test boundaries, such as n equal to or larger than the list length.
Bug Report – bug2.js
Summary: Syntax error prevented the script from running.
Root Cause: cartTotal was missing its closing brace.
Resolution: Added } after return total;.
Lesson Learned: Consistent indentation and an editor's bracket matching help catch missing braces.
Bug Report – bug3.py
Summary: Empty list caused a ZeroDivisionError.
Root Cause: The function divided by len(scores) without checking for zero.
Resolution: Return 0 early when the list is empty.
Lesson Learned: Check for empty input before dividing by its length.
Bug Report – bug4.js
Summary: Wrong maximum for all-negative temperatures.
Root Cause: highest started at 0, which wasn't a value from the list.
Resolution: Initialized highest to temps[0].
Lesson Learned: Start a maximum search with a real element, and test negative values.
Bug Report – bug5.cpp
Summary: Pass rate was truncated by integer division.
Root Cause: passed / total was evaluated with integers before multiplying by 100.
Resolution: Changed to 100.0 * passed / total.
Lesson Learned: Storing a result in a double doesn't stop integer division on the right-hand side.
