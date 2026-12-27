# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a 2D matrix grid of size m x n. Check if each cell grid[i][j] is:
    * Equal to the cell below it.
    * Different from the cell to its right.

    Return True if all the cells satisfy these conditions, otherwise return
    false.
    '''
    def satisfiesConditions(self, grid: List[List[int]]) -> bool:
        m,n = len(grid), len(grid[0])
        if any(grid[0][j-1] == grid[0][j] for j in range(1,n)):
            return False
        if not all(grid[i][-1] == grid[0][-1] for i in range(1,m)):
            return False
        for i in range(1,m):
            for j in range(n-1):
                if grid[i][j] == grid[i][j+1] or grid[i][j] != grid[i-1][j]:
                    return False
        return True

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [[1,0,2],[1,0,2]]
        o = True
        self.assertEqual(s.satisfiesConditions(i), o)

    def test_two(self):
        s = Solution()
        i = [[1,1,1],[0,0,0]]
        o = False
        self.assertEqual(s.satisfiesConditions(i), o)

    def test_thee(self):
        s = Solution()
        i = [[1],[2],[3]]
        o = False
        self.assertEqual(s.satisfiesConditions(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)