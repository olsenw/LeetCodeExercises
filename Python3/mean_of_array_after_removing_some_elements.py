# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array arr, return the mean of the remaining integers after
    removing the smallest 5% and the largest 5% of the elements.

    Answers within 10^-5 of the actual answer will be considered accepted.
    '''
    def trimMean(self, arr: list[int]) -> float:
        n = len(arr)
        five = len(arr) // 20
        arr.sort()
        return sum(arr[five:-five]) / (n - five - five)

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3]
        o = 2.0
        self.assertEqual(s.trimMean(i), o)

    def test_two(self):
        s = Solution()
        i = [6,2,7,5,1,2,0,3,10,2,5,0,5,5,0,8,7,6,8,0]
        o = 4.0
        self.assertEqual(s.trimMean(i), o)

    def test_three(self):
        s = Solution()
        i = [6,0,7,0,7,5,7,8,3,4,0,7,8,1,6,8,1,1,2,4,8,1,9,5,4,3,8,5,10,8,6,6,1,0,6,10,8,2,3,4]
        o = 4.77778
        self.assertEqual(s.trimMean(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)