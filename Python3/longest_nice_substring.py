# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import Counter, List, Dict, Set, Optional

class Solution:
    '''
    A string s is nice if, for every letter of the alphabet that s contains, it
    appears both in uppercase and lowercase.

    Given a string s, return the longest substring of s that is nice. If there
    are multiple, return the substring of the earliest occurrence. If there are
    none, return an empty string.
    '''
    def longestNiceSubstring(self, s: str) -> str:
        n = len(s)
        answer = ""
        for i in range(n):
            if n - len(answer) < i:
                break
            c = Counter()
            for j in range(i,n):
                c[s[j]] += 1
                if all(k.upper() in c and k.lower() in c for k in c) and j-i+1 > len(answer):
                    answer = s[i:j+1]
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "YazaAay"
        o = "aAa"
        self.assertEqual(s.longestNiceSubstring(i), o)

    def test_two(self):
        s = Solution()
        i = "Bb"
        o = "Bb"
        self.assertEqual(s.longestNiceSubstring(i), o)

    def test_three(self):
        s = Solution()
        i = "c"
        o = ""
        self.assertEqual(s.longestNiceSubstring(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)