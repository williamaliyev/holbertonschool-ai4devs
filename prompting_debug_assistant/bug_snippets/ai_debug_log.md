Bug 1 – bug1.py

AI Diagnosis: start = len(items) - n - 1 begins one index too early, returning an extra item. When n == len(items), start is -1, so the last item also appears first.
Suggested Fix: Change to start = max(len(items) - n, 0).
Alternative Fixes Tested: None.
Result: Traced by hand: n = 2 gives [40, 50] and n = 5 gives all five items in order. Run the script to confirm.
