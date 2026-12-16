# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array nums.

    It is possible to replace at most one element in the array with any other
    integer value.

    Return the length of the longest non-decreasing subarray that can be
    obtained after performing at most one replacement.

    An array is said to be non-decreasing if each element is greater than or
    equal to its previous one (it it exists).
    '''
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        # if n < 3:
        #     return n
        right = [1] * n
        left = [1] * n
        for i in range(1,n):
            if nums[i-1] <= nums[i]:
                right[i] += right[i-1]
        for i in range(n-2,-1,-1):
            if nums[i+1] >= nums[i]:
                left[i] += left[i+1]
        answer = max(left[0],right[n-1])
        for i in range(n):
            # answer = max(
            #     answer,
            #     right[i-1] + 1,
            #     left[i+1] + 1,
            # )
            if 0 < i:
                answer = max(answer, right[i-1] + 1)
            if i < n-1:
                answer = max(answer, left[i+1] + 1)
            if 0 < i < n-1 and nums[i-1] <= nums[i+1]:
                answer = max(answer, right[i-1] + 1 + left[i+1])
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [1,2,3,1,2]
        o = 4
        self.assertEqual(s.longestSubarray(i), o)

    def test_two(self):
        s = Solution()
        i = [2,2,2,2,2]
        o = 5
        self.assertEqual(s.longestSubarray(i), o)

    def test_three(self):
        s = Solution()
        i = [8,-8]
        o = 2
        self.assertEqual(s.longestSubarray(i), o)

    def test_four(self):
        s = Solution()
        i = [-3,8,-7]
        o = 3
        self.assertEqual(s.longestSubarray(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)