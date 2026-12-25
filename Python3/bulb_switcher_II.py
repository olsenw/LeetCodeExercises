# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from functools import cache
import itertools
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import Counter, List, Dict, Set, Optional

class Solution:
    '''
    There is a room with n bulbs labeled from 1 to n that all are turned on
    initially, and four buttons on the wall. Each of the four buttons has a
    different functionality where:
    * Button 1: Flips the status of all the bulbs.
    * Button 2: Flips the status of all the bulbs with even labels (ie, 2, 4, ...)
    * Button 3: Flips the status of all the bulbs with odd labels (ie, 1, 3, ...)
    * Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where
      k = 0,1,2,... (ie 1, 4, 7, 10, ...)

    Make exactly presses button presses in total. For each press, it is possible
    to select any of the four buttons to press.

    Given the two integers n and presses, return the number of different
    possible statuses after performing all presses button presses.
    '''
    def flipLights_tle(self, n: int, presses: int) -> int:
        c = Counter()
        def dfs(bulbs:str,presses:int) -> None:
            if presses == 0:
                c[bulbs] += 1
                return
            dfs(("".join("1" if i == "0" else "0" for i in bulbs)), presses-1)
            dfs(("".join(("1" if j == "0" else "0") if i % 2 == 0 else j for i,j in enumerate(bulbs))), presses-1)
            dfs(("".join(("1" if j == "0" else "0") if i % 2 == 1 else j for i,j in enumerate(bulbs))), presses-1)
            b = ""
            k = 0
            for i,j in enumerate(bulbs):
                if i == 3*k:
                    b += "1" if j == "0" else "0"
                    k += 1
                else:
                    b += j
            dfs(b, presses-1)
        dfs(("1" * n), presses)
        # return sum(c[i] for i in c)
        return len(c)

    # based on LeetCode editorial 
    # https://leetcode.com/problems/bulb-switcher-ii/editorial/?envType=daily-question&envId=2026-12-25
    # the first six digits represent all possible cases
    # each operation are commutative (order does not matter)
    # each operation is its own inverse (only need to consider if done 0/1 times)
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()
        # (0,0,0,0), (0,0,0,1), (0,0,1,0), ... (1,1,1,1)
        for cand in itertools.product((0,1), repeat = 4):
            # fits in restricted search space
            if sum(cand) % 2 == presses % 2 and sum(cand) <= presses:
                A = []
                for i in range(min(n,3)):
                    # all lights on
                    light = 1
                    # flip all lights
                    light ^= cand[0]
                    # flip even lights
                    light ^= cand[1] and i % 2
                    # flip odd lights
                    light ^= cand[2] and i % 2 == 0
                    # flip every 3k+1 lights
                    light ^= cand[3] and i % 3 == 0
                    A.append(light)
                seen.add(tuple(A))
        return len(seen)

    '''
    There is a cooler formal math proof version too
    '''

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = 1
        j = 1
        o = 2
        self.assertEqual(s.flipLights(i,j), o)

    def test_two(self):
        s = Solution()
        i = 2
        j = 1
        o = 3
        self.assertEqual(s.flipLights(i,j), o)

    def test_three(self):
        s = Solution()
        i = 3
        j = 1
        o = 4
        self.assertEqual(s.flipLights(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)