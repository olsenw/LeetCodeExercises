# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given three strings: s1, s2, and s3. In one operation choose one of these
    strings and delete its rightmost character. Note that a string cannot be
    completely emptied.

    Return the minimum number of operations required to mke the strings equal.
    If it is impossible to make them equal, return -1.
    '''
    def findMinimumOperations(self, s1: str, s2: str, s3: str) -> int:
        # if s1[0] != s2[0] or s1[0] != s3[0]:
        #     return -1
        i = 0
        for a,b,c in zip(s1,s2,s3):
            if a != b or a != c:
                break
            i += 1
        if i == 0:
            return -1
        return (len(s1) - i) + (len(s2) - i) + (len(s3) - i)

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "abc"
        j = "abb"
        k = "ab"
        o = 2
        self.assertEqual(s.findMinimumOperations(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = "dac"
        j = "bac"
        k = "cac"
        o = -1
        self.assertEqual(s.findMinimumOperations(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)