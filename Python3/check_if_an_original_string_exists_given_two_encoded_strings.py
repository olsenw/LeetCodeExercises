# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from functools import cache
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    An original string, consisting of lowercase English letters, can be encoded
    by the following steps:
    * Arbitrarily split it into a sequence of some number of non-empty
      substrings.
    * Arbitrarily choose some elements (possibly none) of the sequence, and
      replace each with its length (as a numeric string).
    * Concatenate the sequence as the encoded string.

    Given two encoded strings s1 and s2, consisting of lowercase English letters
    and digits 1-9 (inclusive), return true if there exists an original length
    string that code be encoded as both s1 and s2. Otherwise, return false.

    Note: The test cases are generated such that the number consecutive digits
    in s1 and s2 does not exceed 3.
    '''
    def possiblyEquals_incomplete(self, s1: str, s2: str) -> bool:
        digits = "123456789"
        def decode(s:str) -> list[str]:
            answer = []
            curr = ""
            for c in s:
                if curr == "":
                    curr += c
                elif curr[-1] in digits:
                    if c in digits:
                        curr += c
                    else:
                        answer.append(curr)
                        curr = c
                else:
                    if c in digits:
                        answer.append(curr)
                        curr = c
                    else:
                        curr += c
            answer.append(curr)
            return answer
        s1 = decode(s1)
        s2 = decode(s2)
        def compare(s1:str, s2:str) -> bool:
            if s1[0] in digits:
                # numerical compare
                return False
            elif s2[0] in digits:
                # numerical 
                return False
            else:
                return s1 == s2
        return

    # based on LeetCode editorial
    # https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/editorial/?envType=daily-question&envId=2026-12-21
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m,n = len(s1),len(s2)
        # indicate the remaining suffixes of s1 and s2 match
        # i character of s1
        # j character of s2
        # which (0 for s1, 1 for s2) is ahead by,
        # rest characters (ie unmatched characters from digits)
        @cache
        def dfs(i:int, j:int, which:int, rest:int) -> bool:
            # s1 has more characters so far
            if which == 0:
                # no more characters in s2
                if j == n:
                    return i == m and rest == 0
                elif s2[j].isalpha():
                    # s1 character to s2 character match
                    if rest == 0 and i != m and s1[i].isalpha():
                        if s1[i] == s2[j]:
                            return dfs(i+1, j+1, 0, 0)
                        else:
                            return False
                    else:
                        # have a free character to match against
                        if rest >= 1:
                            return dfs(i, j+1, 0, rest-1)
                        else:
                            return dfs(i, j+1, 1, 1)
                else:
                    x,k = 0,j
                    while k < n and s2[k].isdigit():
                        x = x * 10 + int(s2[k])
                        if (rest >= x and dfs(i, k+1, 0, rest-x)) or (rest < x and dfs(i, k+1, 1 , x-rest)):
                            return True
                        k += 1
                    return False
            # s2 has more characters so far 
            else:
                if i == m:
                    return j == n and rest == 0
                elif s1[i].isalpha():
                    if rest == 0 and j != n and s2[j].isalpha():
                        if s1[i] == s2[j]:
                            return dfs(i+1, j+1, 0, 0)
                        else:
                            False
                    else:
                        if rest >= 1:
                            return dfs(i+1, j, 1, rest-1)
                        else:
                            return dfs(i+1, j, 0, 1)
                else:
                    x,k = 0,i
                    while k < m and s1[k].isdigit():
                        x = x * 10 + int(s1[k])
                        if (rest >= x and dfs(k+1, j, 1, rest-x)) or (rest < x and dfs(k+1, j, 0, x - rest)):
                            return True
                        k += 1
                    return False
        answer = dfs(0,0,0,0)
        # needed between runs because cache can be large
        dfs.cache_clear()
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "internationalization"
        j = "i18n"
        o = True
        self.assertEqual(s.possiblyEquals(i,j), o)

    def test_two(self):
        s = Solution()
        i = "l123e"
        j = "44"
        o = True
        self.assertEqual(s.possiblyEquals(i,j), o)

    def test_three(self):
        s = Solution()
        i = "a5b"
        j = "c5b"
        o = False
        self.assertEqual(s.possiblyEquals(i,j), o)

    def test_three(self):
        s = Solution()
        i = "a999b999a999b999a999b999a999b999"
        j = "a998bb998aa998bb998aa998bb998aa998bb999"
        o = True
        self.assertEqual(s.possiblyEquals(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)