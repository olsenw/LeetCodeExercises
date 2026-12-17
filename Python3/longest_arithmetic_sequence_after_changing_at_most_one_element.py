# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array nums.

    A subarray is arithmetic if the difference between consecutive elements in
    the subarray is constant.

    It is possible to replace at most one element in nums with any integer.

    Return an integer denoting the maximum length of the arithmetic subarray
    that can be selected.
    '''
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        # print(nums)
        left = [1] * n
        # left[0] = 0
        left[1] = 2
        right = [1] * n
        # right[n-1] = 0
        right[n-2] = 2
        for i in range(2,n):
            if nums[i-2] - nums[i-1] == nums[i-1] - nums[i]:
                left[i] += left[i-1]
            else:
                left[i] = 2
        for i in range(n-3,-1,-1):
            if nums[i] - nums[i+1] == nums[i+1] - nums[i+2]:
                right[i] += right[i+1]
            else:
                right[i] = 2
        answer = 1 + right[1]
        # print(f'a {answer}')
        answer = max(answer, 1 + left[n-2])
        # print(f'a {answer}')
        for i in range(1,n-1):
            d,m = divmod(nums[i-1] - nums[i+1], 2)
            # print(f'i {i} d {d} m {m}')
            answer = max(answer, 1 + left[i-1] + (m == 0 and 1 < i < n-1 and d == nums[i-2] - nums[i-1]))
            # print(f'a {answer}')
            answer = max(answer, 1 + right[i+1] + (m == 0 and i < n - 2 and d == nums[i+1] - nums[i+2]))
            # print(f'a {answer}')
            if 1 < i < n-2 and nums[i-2] - nums[i-1] == d and nums[i+1] - nums[i+2] == d:
                answer = max(answer, left[i-1] + 1 + right[i+1])
                # print(f'A {answer}')
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [9,7,5,10,1]
        o = 5
        self.assertEqual(s.longestArithmetic(i), o)

    def test_two(self):
        s = Solution()
        i = [1,2,6,7]
        o = 3
        self.assertEqual(s.longestArithmetic(i), o)

    def test_three(self):
        s = Solution()
        #      88498 -11502-11502
        i = [90033,1535,13037,24539,842]
        o = 4
        self.assertEqual(s.longestArithmetic(i), o)

    def test_four(self):
        s = Solution()
        i = [3,3,3,3,3,6,3,3,3,3,3]
        o = 11
        self.assertEqual(s.longestArithmetic(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)