# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a m x n binary matrix mat, find the 0-indexed position of the row that
    contains the maximum count of ones, and the number of ones in that row.

    In case there are multiple rows that have the maximum count of ones, the row 
    with the smallest row number should be selected.

    Return an array containing the index of the row, and the number of ones in
    it.
    '''
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        answer = [-1,-1]
        for row in range(len(mat)):
            ones = mat[row].count(1)
            if ones > answer[-1]:
                answer = [row, ones]
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [[0,1],[1,0]]
        o = [0,1]
        self.assertEqual(s.rowAndMaximumOnes(i), o)

    def test_two(self):
        s = Solution()
        i = [[0,0,0],[0,1,1]]
        o = [1,2]
        self.assertEqual(s.rowAndMaximumOnes(i), o)

    def test_three(self):
        s = Solution()
        i = [[0,0],[1,1],[0,0]]
        o = [1,2]
        self.assertEqual(s.rowAndMaximumOnes(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)