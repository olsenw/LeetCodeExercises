# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a 0-indexed array nums that consists of n distinct positive integers.
    Apply m operations to the array, where in the ith operation replace the
    number operations[i][0] with operations[i][1].

    It is guaranteed that in the ith operation:
    * operations[i][0] exists in nums.
    * operations[i][1] does not exist in nums.

    Return the array obtained after applying all the operations.
    '''
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        indices = {j:i for i,j in enumerate(nums)}
        for a,b in operations:
            nums[indices[a]] = b
            indices[b] = indices[a]
        return nums

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [1,2,4,6]
        j = [[1,3],[4,7],[6,1]]
        o = [3,2,7,1]
        self.assertEqual(s.arrayChange(i,j), o)

    def test_two(self):
        s = Solution()
        i = [1,2]
        j = [[1,3],[2,1],[3,2]]
        o = [2,1]
        self.assertEqual(s.arrayChange(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)