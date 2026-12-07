# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a 0-indexed string hamsters where hamsters[i] is either:
    * 'H' indicating that there is a hamster at index i or
    * '.' indicating that index i is empty.

    Add some number of food buckets at the empty indices in order to feed the
    hamsters. A hamster can be fed if there is at least one food bucket to its
    left or to its right. More formally, a hamster at index i can be fed if the
    food bucket is placed at index i - 1 and/or at index i + 1.

    Return the minimum number of food buckets that should be placed at empty
    indices to feed all the hamsters or -1 if it is impossible to feed all of
    them.
    '''
    def minimumBuckets(self, hamsters: str) -> int:
        # early cut out corner cases
        if len(hamsters) == 1:
            return -1 if hamsters == "H" else 0
        if hamsters[:2] == 'HH' or hamsters[-2:] == "HH":
            return -1
        n = len(hamsters)
        hamsters = list(hamsters)
        h = 0
        answer = 0
        for i in range(n):
            if hamsters[i] == 'H' or hamsters[i] == 'h':
                h += 1
            else:
                if i > 0 and hamsters[i-1] == 'H':
                    hamsters[i] = 'b'
                    hamsters[i-1] = 'h'
                    answer += 1
                    if i+1 < n and hamsters[i+1] == 'H':
                        hamsters[i+1] = 'h'
                h = 0
            if h == 3:
                return -1
        for i in range(n-1,-1,-1):
            if hamsters[i] == '.' and i+1 < n and hamsters[i+1] == 'H':
                hamsters[i] = 'b'
                hamsters[i+1] = 'h'
                answer += 1 
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "H..H"
        o = 2
        self.assertEqual(s.minimumBuckets(i), o)

    def test_two(self):
        s = Solution()
        i = ".H.H."
        o = 1
        self.assertEqual(s.minimumBuckets(i), o)

    def test_three(self):
        s = Solution()
        i = ".HHH."
        o = -1
        self.assertEqual(s.minimumBuckets(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)