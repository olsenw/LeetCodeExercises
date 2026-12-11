# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given two strings s and t consisting of lowercase English letters.

    Choose at most one index in s and replace the character with any lowercase
    English letter.

    Return true if it is possible to make s a subsequence of t; otherwise,
    return false.
    '''
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 1:
            return True
        # hint 1
        if len(s) > len(t):
            return False
        # hint 2
        # if s in t:
        #     return True
        # hint 3
        m,n = len(s),len(t)
        early = [-1] * m
        i = 0
        for j in range(n):
            if s[i] == t[j]:
                early[i] = j
                i += 1
                if i == m:
                    break
        late = [-1] * m
        i = m-1
        for j in range(n-1,-1,-1):
            if s[i] == t[j]:
                late[i] = j
                i -= 1
                if i < 0:
                    break
        # hint 2 (try 2)
        if (early[-2] < n-1 and early[-2] != -1) or (late[1] > 0 and late[1] != -1):
            return True
        # hint 4
        for i in range(1,m-1):
            if early[i-1] != -1 and early[i-1]+1 < late[i+1]:
                return True
        return False

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "cat"
        j = "chat"
        o = True
        self.assertEqual(s.canMakeSubsequence(i,j), o)

    def test_two(self):
        s = Solution()
        i = "plane"
        j = "apple"
        o = False
        self.assertEqual(s.canMakeSubsequence(i,j), o)

    def test_three(self):
        s = Solution()
        i = "cat"
        j = "catcat"
        o = True
        self.assertEqual(s.canMakeSubsequence(i,j), o)

    def test_four(self):
        s = Solution()
        i = "qo"
        j = "npnmq"
        o = False
        self.assertEqual(s.canMakeSubsequence(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)