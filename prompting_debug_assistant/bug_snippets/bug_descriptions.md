# Bug Descriptions

## Bug 1 - bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: Returns one item too many, and the wrong order when n == len(items).

## Bug 2 - bug2.js
**Intended Behavior**: Return the total price of all items in a cart.
**Issue Type**: Syntax error.
**Notes**: The script fails to run because cartTotal is missing a closing brace.

## Bug 3 - bug3.py
**Intended Behavior**: Return the average score, or 0 for an empty list.
**Issue Type**: Runtime exception.
**Notes**: An empty list raises ZeroDivisionError.

## Bug 4 - bug4.js
**Intended Behavior**: Return the highest temperature in a non-empty list.
**Issue Type**: Logical error.
**Notes**: Returns 0 when all temperatures are negative.

## Bug 5 - bug5.cpp
**Intended Behavior**: Return the percentage of students who passed.
**Issue Type**: Misuse of data types.
**Notes**: Integer division turns 3 / 4 into 0 before multiplying by 100.
