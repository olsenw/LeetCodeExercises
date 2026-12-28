# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer array lights of length n, representing positions 0 through
    n - 1 on a road.

    For each position i:
    * If lights[i] = v, where v > 0, there is a working bulb at position i that
      illuminates every position from max(0, i-v) to min(n-1, i+v), inclusive.
    * If lights[i] = 0, there is no working bulb at position i.

    A position is visible if it is illuminated by at lest one working bulb.

    Additional bulbs may be installed at any position. Each additional bulb
    installed at position j illuminates positions from max(0, j-1) to
    min(n-1, j+1), inclusive

    Return the minimum number of additional bulbs required to make every
    position on the road visible.
    '''
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        j = -1
        for i in range(n):
            if lights[i] > 0:
                j = max(j, i + lights[i])
            if i <= j:
                lights[i] += n
        j = n
        for i in range(n-1,-1,-1):
            if lights[i] > n:
                j = min(j, i - lights[i] + n)
            if j <= i and lights[i] < n:
                lights[i] += n
        answer = 0
        for i in range(1,n-1):
            if lights[i-1] == 0:
                answer += 1
                lights[i-1] = 2*n
                lights[i] = 2*n
                lights[i+1] = 2*n
        if lights[-1] == 0:
            answer += 1
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [0,0,0,0]
        o = 2
        self.assertEqual(s.minLights(i), o)

    def test_two(self):
        s = Solution()
        i = [0,0,0,2,0]
        o = 1
        self.assertEqual(s.minLights(i), o)

    def test_three(self):
        s = Solution()
        i = [0,1,0,0,0]
        o = 1
        self.assertEqual(s.minLights(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)