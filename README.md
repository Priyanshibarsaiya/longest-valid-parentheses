# Longest Valid Parentheses

Given a string containing only `(` and `)`, find the length of its longest valid (well-formed) parentheses substring.

## Approach

Keep a stack of unmatched opening-parenthesis indices, with a sentinel index marking the last unmatched closing parenthesis. When a closing parenthesis matches an opening one, the distance to the new stack top is the length of the current valid suffix. This takes **O(n)** time and **O(n)** space.

## Run

```sh
printf '(()\n' | python3 solution.py
```

The program prints `2`. An empty input line prints `0`.

## Test

```sh
python3 -m unittest
```
