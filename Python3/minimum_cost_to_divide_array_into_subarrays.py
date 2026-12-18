# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from functools import cache
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given two integer arrays, nums and cost, of the same size, and an integer k.

    It is possible to divide nums into subarrays. The cost of the ith subarray
    consisting of elements nums[l..r] is:
    * (nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l+1] + ... 
      + cost[r]).

    Note that i represents the order of the subarray: 1 for the first subarray,
    2 for the second and so on.

    Return the minimum total cost possible form any valid division.
    '''
    def minimumCost_fails(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefixNums = [0]
        for i in nums:
            prefixNums.append(prefixNums[-1] + i)
        prefixCost = [0]
        for c in cost:
            prefixCost.append(prefixCost[-1] + c)
        @cache
        def dp(i:int) -> int:
            if i == 0:
                return (nums[0] + k) * cost[0]
            answer = float('inf')
            for j in range(i-1,-1,-1):
                answer = min(
                    answer,
                    dp(j) + (prefixCost[i+1] - prefixCost[j]) * (prefixNums[i+1] + k)
                )
            return answer
        return dp(n-1)

    # based on LeetCode editorial
    # https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/editorial/?envType=daily-question&envId=2026-12-18
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefixNums = [0]
        prefixCost = [0]
        for i in range(n):
            prefixNums.append(prefixNums[-1] + nums[i])
            prefixCost.append(prefixCost[-1] + cost[i])
        dp = [0] * (n+1)
        for i in range(1,n+1):
            dp[i] = min(
                dp[j] + prefixNums[i] *
                (prefixCost[i] - prefixCost[j]) +
                k * (prefixCost[n] - prefixCost[j])
                for j in range(i)
            )
        return dp[n]

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [3,1,4]
        j = [4,6,6]
        k = 1
        o = 110
        self.assertEqual(s.minimumCost(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = [4,8,5,1,14,2,2,12,1]
        j = [7,2,8,4,2,2,1,1,2]
        k = 7
        o = 985
        self.assertEqual(s.minimumCost(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)