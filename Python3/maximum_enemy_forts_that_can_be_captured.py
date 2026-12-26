# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a 0-indexed integer array forts of length n representing he positions
    of several forts. forts[i] can be -1, 0, or 1 where:
    * -1 represents there is no fort at the ith position.
    * 0 indicates there is an enemy fort at the ith position.
    * 1 indicates the fort at the ith position is an allied fort.

    Move an army from one allied fort at position i to an empty position j such
    that:
    0 <= i,j <= n-1
    * The army travels over enemy forts only. Formally, for all k where
      min(i,j) < k < max(i,j), forts[k] == 0.
    
    While moving the army, all the enemy forts in the way are captured.

    Return the maximum number of enemy forts that can be captured. In case it is
    impossible to move the army, or there are no allied forts, return 0.
    '''
    # invalid, army travel incorrect
    def captureForts_fails(self, forts: list[int]) -> int:
        n = len(forts)
        answer = 0
        i = 0
        while i < n:
            if forts[i] == 1:
                j = i + 1
                c = 0
                f = 1001
                while j < n and forts[j] != 1:
                    if forts[j] == 0:
                        f = min(f, j)
                        c += 1
                    else:
                        answer = max(answer, c)
                    j += 1
                i = f
            elif forts[i] == -1:
                j = i + 1
                c = 0
                while j < n:
                    if forts[j] == 0:
                        c += 1
                    elif forts[j] == 1:
                        answer = max(answer, c)
                        break
                    j += 1
                i = j
            else:
                i += 1
        return answer

    def captureForts(self, forts: list[int]) -> int:
        n = len(forts)
        answer = 0
        i = 0
        while i < n:
            if forts[i] == 1:
                j = i + 1
                while j < n and forts[j] == 0:
                    j += 1
                if j < n and forts[j] == -1:
                    answer = max(answer, j - i - 1)
                i = j
            elif forts[i] == -1:
                j = i + 1
                while j < n and forts[j] == 0:
                    j += 1
                if j < n and forts[j] == 1:
                    answer = max(answer, j - i - 1)
                i = j
            else:
                i += 1
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = [1,0,0,-1,0,0,0,0,1]
        o = 4
        self.assertEqual(s.captureForts(i), o)

    def test_two(self):
        s = Solution()
        i = [0,0,1,-1]
        o = 0
        self.assertEqual(s.captureForts(i), o)

    def test_three(self):
        s = Solution()
        i = [1,0,0,-1,0,0,-1,0,0,1]
        o = 2
        self.assertEqual(s.captureForts(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)