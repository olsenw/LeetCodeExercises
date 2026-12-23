# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    The appeal of a string is the number of distinct characters found in the
    string.

    Given a string s, return the total appeal of all of its substrings.

    A substring is a contiguous sequence of characters within a string.
    '''
    def appealSum_incomplete(self, s: str) -> int:
        n = len(s)
        indices = [[n] * 26 for _ in range(n)]
        indices[0][ord(s[0])-ord('a')] = 0
        for i in range(1,n):
            c = ord(s[i]) - ord('a')
            for j in range(26):
                indices[i][j] = i if c == j else indices[i-1][j]
        answer = 0
        for i in range(n):
            pass
        return answer

    # Based on LeetCode editorial
    # https://leetcode.com/problems/total-appeal-of-a-string/editorial/?envType=daily-question&envId=2026-12-23
    def appealSum(self, s: str) -> int:
        # last index a character was seen
        last = [-1] * 26
        n = len(s)
        answer = 0
        # iterate over the string
        for i in range(n):
            c = ord(s[i]) - ord('a')
            # the last time saw character s[i]
            # contributes to all strings last[i] to end of the string
            answer += (i - last[c]) * (n-i)
            # update last
            last[c] = i
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "abbca"
        o = 28
        self.assertEqual(s.appealSum(i), o)

    def test_two(self):
        s = Solution()
        i = "code"
        o = 20
        self.assertEqual(s.appealSum(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)