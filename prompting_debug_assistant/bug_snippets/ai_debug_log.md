Bug 1 – bug1.py

AI Diagnosis: start = len(items) - n - 1 begins one index too early, returning an extra item. When n == len(items), start is -1, so the last item also appears first.
Suggested Fix: Change to start = max(len(items) - n, 0).
Alternative Fixes Tested: None.
Result: Traced by hand: n = 2 gives [40, 50] and n = 5 gives all five items in order. Run the script to confirm.

Bug 2 – bug2.js

AI Diagnosis: cartTotal is missing its closing brace, causing a SyntaxError before any code runs.
Suggested Fix: Add } after return total;.
Alternative Fixes Tested: None.
Result: Traced by hand: the fixed script prints 16. Run node bug2.js to confirm.
