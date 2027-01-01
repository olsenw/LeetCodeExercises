# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a string array events.

    Initially, score = 0 and counter = 0. Each element in events is one of the
    following:
    * "0", "1", "2", "3", "4", "6": Add that value to the total score.
    * "W": Increase the counter by 1. No score is added.
    * "WD": Add 1 to the total score.
    * "NB": Add 1 to the total score.

    Process the array from left to right. Stop processing when either:
    * All elements in events have been processed, or
    * The counter becomes 10.

    Return an integer array [score, counter], where:
    * score is the final total score.
    * counter is the final counter value.
    '''
    def scoreValidator(self, events: list[str]) -> list[int]:
        score = 0
        counter = 0
        for e in events:
            if e == 'W':
                counter += 1
            elif e == "WD" or e == "NB":
                score += 1
            else:
                score += int(e)
            if counter == 10:
                break
        return [score, counter]

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = ["1","4","W","6","WD"]
        o = [12,1]
        self.assertEqual(s.scoreValidator(i), o)

    def test_two(self):
        s = Solution()
        i = ["WD","NB","0","4","4"]
        o = [10,0]
        self.assertEqual(s.scoreValidator(i), o)

    def test_three(self):
        s = Solution()
        i = ["W","W","W","W","W","W","W","W","W","W","W"]
        o = [0,10]
        self.assertEqual(s.scoreValidator(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)