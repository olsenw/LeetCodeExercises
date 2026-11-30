# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an m x n matrix M initialized with all 0's and an array of operations
    ops, where ops[i] = [ai,bi] means M[x][y] should be incremented by one for
    all 0 <= x < ai and 0 <= y < bi.

    Count and return the number of maximum integers in the matrix after
    performing all the operations.
    '''
    # memory limit exceeded
    def maxCount_brute(self, m: int, n: int, ops: list[list[int]]) -> int:
        grid = [[0] * n for _ in range(m)]
        for a,b in ops:
            for i in range(a):
                for j in range(b):
                    grid[i][j] += 1
        mx = grid[0][0]
        # answer = 0
        # for i in range(m):
        #     for j in range(n):
        #         answer += grid[i][j] == mx
        # return answer
        return sum(grid[i][j] == mx for i in range(m) for j in range(n))

    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:
        x,y = m,n
        for a,b in ops:
            x = min(x, a)
            y = min(y, b)
        return x * y

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = 3
        j = 3
        k = [[2,2],[3,3]]
        o = 4
        self.assertEqual(s.maxCount(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = 3
        j = 3
        k = [[2,2],[3,3],[3,3],[3,3],[2,2],[3,3],[3,3],[3,3],[2,2],[3,3],[3,3],[3,3]]
        o = 4
        self.assertEqual(s.maxCount(i,j,k), o)

    def test_three(self):
        s = Solution()
        i = 3
        j = 3
        k = []
        o = 9
        self.assertEqual(s.maxCount(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)