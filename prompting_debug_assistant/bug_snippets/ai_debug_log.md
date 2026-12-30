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

Bug 3 – bug3.py

AI Diagnosis: With an empty list, len(scores) is 0, so the division raises ZeroDivisionError.
Suggested Fix: Add this as the first line inside average_score:

python
if not scores:
    return 0

Alternative Fixes Tested: None.
Result: Traced by hand: the calls print 90.0 and 0.

Bug 4 – bug4.js

AI Diagnosis: highest starts at 0, which is greater than any negative temperature, so [-8, -3, -15] returns 0.
Suggested Fix: Change let highest = 0; to let highest = temps[0];.
Alternative Fixes Tested: None.
Result: Traced by hand: the calls print 25 and -3. This relies on the list being non-empty, as your intended behavior states.

Bug 5 – bug5.cpp

AI Diagnosis: passed / total uses integer division, so 3 / 4 becomes 0 before multiplying by 100. Declaring rate as double doesn't help because the truncation has already happened.
Suggested Fix: Change to double rate = 100.0 * passed / total;.
Alternative Fixes Tested: None.
Result: Traced by hand: the calls print 75 and 100.
