# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from collections import defaultdict
import re
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given two strings s and sub. Also give a 2D character array mappings where
    mappings[i] = [oldi,newi] indicating that the following operation may be
    preformed any number of times:
    * Replace a character oldi of sub with newi.

    Each character in sub cannot be replaced more than once.

    Return true if it is possible to make sub a substring of s by replacing zero
    or more characters according to mappings. Otherwise, return false.

    A substring is a contiguous non-empty sequence of characters within a
    string.
    '''
    def matchReplacement_fails(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        graph = defaultdict(set)
        for a,b in mappings:
            graph[b].add(a)
        regex = ""
        for c in sub:
            regex += "{" + c + "".join(graph[c]) + "}"
        return re.search(regex, s) is not None

    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        graph = defaultdict(set)
        for a,b in mappings:
            graph[a].add(b)
        for a in graph:
            graph[a].add(a)
        regex = ""
        for c in sub:
            regex += "[" + c + "".join(graph[c]) + "]"
        return re.search(regex, s) is not None

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "fool3e7bar"
        j = "leet"
        k = [["e","3"],["t","7"],["t","8"]]
        o = True
        self.assertEqual(s.matchReplacement(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = "fooleetbar"
        j = "f00l"
        k = [["o","0"]]
        o = False
        self.assertEqual(s.matchReplacement(i,j,k), o)

    def test_three(self):
        s = Solution()
        i = "Fool33tbaR"
        j = "leetd"
        k = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
        o = True
        self.assertEqual(s.matchReplacement(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)