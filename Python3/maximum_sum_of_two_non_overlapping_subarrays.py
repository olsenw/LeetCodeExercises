# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from functools import cache
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array nums and two integers firstLen and secondLen, return
    the maximum sum of elements in two non-overlapping subarrays with lengths
    firstLen and secondLen.

    The array with length firstLen could occur before or after array with length
    secondLen, but they have to be non-overlapping.

    A subarray is a contiguous part of an array.
    '''
    def maxSumTwoNoOverlap(self, nums: list[int], firstLen: int, secondLen: int) -> int:
        n = len(nums)
        front = [-1] * (secondLen-1)
        front.append(sum(nums[:secondLen]))
        for i in range(secondLen,n):
            s = front[-1]
            s += nums[i]
            s -= nums[i - secondLen]
            front.append(s)
        for i in range(1,n):
            front[i] = max(front[i], front[i-1])
        end = [sum(nums[:secondLen])]
        for i in range(1,n - secondLen+1):
            s = end[-1]
            s += nums[i+secondLen-1]
            s -= nums[i-1]
            end.append(s)
        for _ in range(secondLen-1):
            end.append(-1)
        for i in range(n-2,-1,-1):
            end[i] = max(end[i],end[i+1])
        s = sum(nums[:firstLen])
        answer = s + end[firstLen]
        for i in range(1,n-firstLen+1):
            s += nums[i+firstLen-1]
            s -= nums[i-1]
            a = -1
            if i >= secondLen:
                a = front[i-1]
            b = -1
            if i + firstLen + secondLen - 1 < n:
                b = end[i+firstLen]
            answer = max(answer, s+a, s+b)
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [0,6,5,2,2,5,1,9,4]
        j = 1
        k = 2
        o = 20
        self.assertEqual(s.maxSumTwoNoOverlap(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = [3,8,1,3,2,1,8,9,0]
        j = 3
        k = 2
        o = 29
        self.assertEqual(s.maxSumTwoNoOverlap(i,j,k), o)

    def test_three(self):
        s = Solution()
        i = [2,1,5,6,0,9,5,0,3,8]
        j = 4
        k = 3
        o = 31
        self.assertEqual(s.maxSumTwoNoOverlap(i,j,k), o)

    def test_four(self):
        s = Solution()
        i = [12,8,12,18,19,10,17,20,6,8,13,1,19,11,5]
        j = 3
        k = 6
        o = 131
        self.assertEqual(s.maxSumTwoNoOverlap(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)