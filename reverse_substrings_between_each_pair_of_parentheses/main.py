from __future__ import annotations

from typing import *
from collections import defaultdict, Counter, deque
from functools import lru_cache, cache
from itertools import accumulate
from bisect import bisect_left, bisect_right
from heapq import heappush, heappop, heapify
from math import inf, gcd
import sys


# Change this to the LeetCode method name
METHOD = "reverseParentheses"


class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        res = ""

        for ch in s:
            if ch == "(":
                stack.append(res)
                res = ""
            elif ch == ")":
                res = stack.pop() + res[::-1]
            else:
                res += ch

        return res


TESTS = [
    (("(abcd)"), "dcba"),
    (("(u(love)i)"), "iloveu"),
    (("(ed(et(oc))el)"), "leetcode"),
]


def run_tests():
    solution = Solution()
    fn = getattr(solution, METHOD)

    if not TESTS:
        print("No tests yet.")
        return

    for i, (args, expected) in enumerate(TESTS, 1):
        got = fn(*args)

        if got == expected:
            print(f"Test {i}: OK")
        else:
            print(f"Test {i}: FAIL")
            print(f"  got:      {got}")
            print(f"  expected: {expected}")


if __name__ == "__main__":
    run_tests()
