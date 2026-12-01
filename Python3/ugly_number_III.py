# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import heapq
import math
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    An ugly number is a positive integer that is divisible by a, b, or c.

    Given four integers n, a, b, and c, return the nth ugly number.
    '''
    # brute force, but the search range is very big
    def nthUglyNumber_tle(self, n: int, a: int, b: int, c: int) -> int:
        heap = [(a,a),(b,b),(c,c)]
        heapq.heapify(heap)
        answer = 0
        for _ in range(n):
            answer, _ = heapq.heapreplace(heap, (heap[0][0]+heap[0][1],heap[0][1]))
            pass
            while heap[0][0] == answer:
                heapq.heapreplace(heap, (heap[0][0]+heap[0][1],heap[0][1]))
        return answer

    # based on Leetcode editorial
    # https://leetcode.com/problems/ugly-number-iii/editorial/?envType=daily-question&envId=2026-12-01
    # very math theory to generate how many ugly numbers exist in sequence [1,x]
    # due to problem constraints, it is possible to binary search the answer
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # precompute four least common multiples needed to calculate f(x)
        lab = math.lcm(a,b)
        lac = math.lcm(a,c)
        lbc = math.lcm(b,c)
        labc = math.lcm(lab,c)
        # inclusion-exclusion to count ugly numbers in [1,x]
        def countUgly(x:int) -> int:
            return (
                x // a # number of positive integers divisible by a
                + x // b # number of positive integers divisible by b
                + x // c # number of positive integers divisible by c
                - x // lab # number of positive integers divisible by a and b (double counted)
                - x // lac # number of positive integers divisible by a and c (double counted)
                - x // lbc # number of positive integers divisible by b and c (double counted)
                + x // labc # number of positive integers divisible by a, b and c (need re-added as triple removed above)
            )
        # binary search the possible answer range (which is limited by problem constraints)
        i,j = 1, 2*10**9
        while i < j:
            k = (i + j) // 2
            if countUgly(k) >= n:
                j = k
            else:
                i = k + 1
        return i

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = 3,2,3,5
        o = 4
        self.assertEqual(s.nthUglyNumber(*i), o)

    def test_two(self):
        s = Solution()
        i = 4, 2, 3, 4
        o = 6
        self.assertEqual(s.nthUglyNumber(*i), o)

    def test_three(self):
        s = Solution()
        i = 5, 2, 11, 13
        o = 10
        self.assertEqual(s.nthUglyNumber(*i), o)

    def test_four(self):
        s = Solution()
        i = 100000000, 2, 3, 5
        o = 136363636
        self.assertEqual(s.nthUglyNumber(*i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)