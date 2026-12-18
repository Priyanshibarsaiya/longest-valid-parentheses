import unittest

from solution import longest_valid_parentheses


class LongestValidParenthesesTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_valid_parentheses("(()"), 2)
        self.assertEqual(longest_valid_parentheses(")()())"), 4)
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_nested_and_disjoint_substrings(self):
        self.assertEqual(longest_valid_parentheses("()(())"), 6)
        self.assertEqual(longest_valid_parentheses("()(()"), 2)

    def test_no_valid_substring(self):
        self.assertEqual(longest_valid_parentheses("((("), 0)
        self.assertEqual(longest_valid_parentheses(")))"), 0)


if __name__ == "__main__":
    unittest.main()
