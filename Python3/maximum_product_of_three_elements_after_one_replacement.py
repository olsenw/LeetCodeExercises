# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import heapq
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array nums.

    Replace exactly one element in the array with any integer value in the range
    [-10^5, 10^5] (inclusive).

    After performing this single replacement, determine the maximum possible
    product of any three elements at distinct indices from the modified array.

    Return an integer denoting the maximum product achievable.
    '''
    def maxProduct(self, nums: List[int]) -> int:
        heap = []
        heapq.heappush(heap, abs(nums[0]))
        heapq.heappush(heap, abs(nums[1]))
        for n in nums[2:]:
            heapq.heappushpop(heap, abs(n))
        return heap[0] * heap[1] * (10**5)

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [-5,7,0]
        o = 3500000
        self.assertEqual(s.maxProduct(i), o)

    def test_two(self):
        s = Solution()
        i = [-4,-2,-1,-3]
        o = 1200000
        self.assertEqual(s.maxProduct(i), o)

    def test_three(self):
        s = Solution()
        i = [0,10,0]
        o = 0
        self.assertEqual(s.maxProduct(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)