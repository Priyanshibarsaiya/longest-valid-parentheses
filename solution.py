#!/usr/bin/env python3
"""Find the longest well-formed parentheses substring."""

import sys


def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest valid parentheses substring in s."""
    unmatched = [-1]
    longest = 0

    for index, char in enumerate(s):
        if char == "(":
            unmatched.append(index)
        else:
            unmatched.pop()
            if not unmatched:
                unmatched.append(index)
            else:
                longest = max(longest, index - unmatched[-1])

    return longest


def main() -> None:
    s = sys.stdin.readline().rstrip("\r\n")
    print(longest_valid_parentheses(s))


if __name__ == "__main__":
    main()
