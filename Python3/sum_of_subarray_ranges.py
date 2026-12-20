# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array nums. The range of a subarray of nums is the
    difference between the largest and smallest element in the subarray.

    Return the sum of all subarray ranges of nums.

    A subarray is a contiguous non-empty sequence of elements within an array.
    '''
    def subArrayRange_brute(self, nums: list[int]) -> int:
        answer = 0
        n = len(nums)
        for i in range(n):
            # min, max tracking
            a,b = float('inf'), float('-inf')
            for j in range(i,n):
                a = min(a, nums[j])
                b = max(b, nums[j])
                answer += abs(a-b)
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [1,2,3]
        o = 4
        self.assertEqual(s.subArrayRanges(i), o)

    def test_two(self):
        s = Solution()
        i = [1,3,3]
        o = 4
        self.assertEqual(s.subArrayRanges(i), o)

    def test_three(self):
        s = Solution()
        i = [4,-2,-3,4,1]
        o = 59
        self.assertEqual(s.subArrayRanges(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)