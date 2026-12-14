# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    A farmer has a rectangular grid of land with m rows and n columns that can
    be divided into unit cells. Each cell is either fertile (represented by a 1)
    or barren (represented by a 0). All cells outside the grid are considered
    barren.

    A pyramidal plot of land can be defined as a set of cells with the following
    criteria:
    1. The number of cells in the set has to be greater than 1 and all cells
       must be fertile.
    2. The apex of a pyramid is the topmost cell of the pyramid. The height of a
       pyramid is the number of rows is covers. Let (r, c) be the apex of the
       pyramid, and its height be h. Then, the plot comprises of cells (i,j)
       where r <= i <= r + h - 1 and c - (i - r) <= j <= c + (i - r)
    
    An inverse pyramidal plot of land can be defined as a set of cells with
    similar criteria:
    1. The number of cells in the set has to be greater than 1 and all cells
       must be fertile.
    2. The apex of an inverse pyramid is the bottommost cell of the inverse
       pyramid. The height of an inverse pyramid is the number of rows it
       covers. Let (r,c) be the apex of the pyramid and its height be h. Then,
       the plot comprises of cells (i,j) where r - h + 1 <= i <= r and 
       c - (r - i) <= j <= c + (r - i).

    Given a 0-indexed m x n binary matrix grid representing the farmland, return
    the total number of pyramidal and inverse pyramidal plots that can be found
    in grid.
    '''
    # based on editorial by LeetCode
    # https://leetcode.com/problems/count-fertile-pyramids-in-a-land/editorial/?envType=daily-question&envId=2026-12-14
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n = len(grid), len(grid[0])
        # track the tallest pyramid for a given cell
        f = [[0] * n for _ in range(m)]
        answer = 0
        # upright pyramid (iterate bottom up)
        for i in range(m-1,-1,-1):
            for j in range(n):
                # barren square
                if grid[i][j] == 0:
                    f[i][j] = -1
                # make sure not leaving bounds
                elif i == m-1 or j == 0 or j == n-1:
                    f[i][j] = 0
                # dynamic programming to check row below
                else:
                    f[i][j] = 1 + min(
                        f[i+1][j-1],
                        f[i+1][j],
                        f[i+1][j+1]
                    )
                    answer += f[i][j]
        # inverse pyramid (iterate top down)
        for i in range(m):
            for j in range(n):
                # barren square
                if grid[i][j] == 0:
                    f[i][j] = -1
                # make sure not leaving bounds
                elif i == 0 or j == 0 or j == n-1:
                    f[i][j] = 0
                # dynamic programming to check row above
                else:
                    f[i][j] = 1 + min(
                        f[i-1][j-1],
                        f[i-1][j],
                        f[i-1][j+1]
                    )
                    answer += f[i][j]
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [[0,1,1,0],[1,1,1,1]]
        o = 2
        self.assertEqual(s.countPyramids(i), o)

    def test_two(self):
        s = Solution()
        i = [[1,1,1],[1,1,1]]
        o = 2
        self.assertEqual(s.countPyramids(i), o)

    def test_three(self):
        s = Solution()
        i = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
        o = 13
        self.assertEqual(s.countPyramids(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)