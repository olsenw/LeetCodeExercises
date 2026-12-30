# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a 0-indexed integer array nums whose length is a power of 2.

    Apply the following algorithm on nums:
    1. Let n be the length of nums. If n == 1, end the process. Otherwise,
       create a new 0-indexed integer array newNums of length n / 2.
    2. For every even index i where 0 <= i < n / 2, assign the value of
       newNums[i] as min(nums[2 * i], nums[2 * i + 1]).
    3. For every odd index i where 0 <= i < n / 2, assign the value of
       newNums[i] as max(nums[2 * i], nums[2 * i + 1])
    4. Replace the array nums with newNums.
    5. Repeat the entire process starting from step 1.

    Return the last number that remains in nums after applying the algorithm.
    '''
    def minMaxGame(self, nums: list[int]) -> int:
        while len(nums) > 1:
            newNums = []
            for i in range(len(nums) // 2):
                if i % 2:
                    newNums.append(max(nums[2*i], nums[2*i+1]))
                else:
                    newNums.append(min(nums[2*i], nums[2*i+1]))
            nums = newNums
        return nums[0]

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [1,3,5,2,4,8,2,2]
        o = 1
        self.assertEqual(s.minMaxGame(i), o)

    def test_two(self):
        s = Solution()
        i = [3]
        o = 3
        self.assertEqual(s.minMaxGame(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)