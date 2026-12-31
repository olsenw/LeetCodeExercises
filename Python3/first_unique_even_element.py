# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from collections import deque
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import Counter, List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array nums.

    Return an integer denoting the first even integer (earliest by array index)
    that appears exactly once in nums. If no such integer exists, return -1.

    An integer x is considered even if it is divisible by 2.
    '''
    def firstUniqueEven(self, nums: list[int]) -> int:
        c = Counter(nums)
        for n in nums:
            if n % 2 == 0 and c[n] == 1:
                return n
        return -1

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [3,4,2,5,4,6]
        o = 2
        self.assertEqual(s.firstUniqueEven(i), o)

    def test_two(self):
        s = Solution()
        i = [4,4]
        o = -1
        self.assertEqual(s.firstUniqueEven(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)