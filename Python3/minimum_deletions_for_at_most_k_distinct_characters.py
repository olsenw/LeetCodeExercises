# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import Counter, List, Dict, Set, Optional

class Solution:
    '''
    Given a string s consisting of lowercase English letters, and an integer k.

    Delete some (possibly none) of the characters in the string so that the
    number of distinct characters in the resulting string is at most k.

    Return the minimum number of deletions required to achieve this
    '''
    def minDeletion(self, s: str, k: int) -> int:
        answer = 0
        c = Counter(s)
        indices = sorted((i for i in c), key = lambda x: c[x], reverse=True)
        for i in range(k, len(c)):
            answer += c[indices[i]]
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "abc"
        j = 2
        o = 1
        self.assertEqual(s.minDeletion(i,j), o)

    def test_two(self):
        s = Solution()
        i = "aabb"
        j = 2
        o = 0
        self.assertEqual(s.minDeletion(i,j), o)

    def test_three(self):
        s = Solution()
        i = "yyyzz"
        j = 1
        o = 2
        self.assertEqual(s.minDeletion(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)