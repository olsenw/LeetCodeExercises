# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given two strings s1 and s2 of the same length.

    A mismatched segment is a maximal contiguous range of indices where the
    characters of s1 and s2 differ at every index.

    Return a 2D array containing [sub1, sub2] for each mismatched segment, where
    sub1 and sub2 are the corresponding substrings from s1 and s2, respectively.
    Return the segments in increasing order of their starting indices. If there
    are no mismatched segments, return an empty array.
    '''
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        s1 += 'a'
        s2 += 'a'
        answer = []
        i = 0
        for j in range(len(s1)):
            if s1[j] == s2[j]:
                if j - i > 0:
                    answer.append([s1[i:j],s2[i:j]])
                i = j+1
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "earth"
        j = "empty"
        o = [["ar","mp"],["h","y"]]
        self.assertEqual(s.findMismatchedSegments(i,j), o)

    def test_two(self):
        s = Solution()
        i = "action"
        j = "nation"
        o = [["ac","na"]]
        self.assertEqual(s.findMismatchedSegments(i,j), o)

    def test_three(self):
        s = Solution()
        i = "hot"
        j = "hot"
        o = []
        self.assertEqual(s.findMismatchedSegments(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)