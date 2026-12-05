# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a string s consisting of lowercase English letters.

    Repeatedly perform the following operation while the string s has at least
    two consecutive characters:
    * Remove the leftmost pair of adjacent characters in the string that are
      consecutive in the alphabet, in either order (e.g. 'a' and 'b', or 'b' and
      'a').
    * Shift the remaining characters to the left to fill the gap.

    Return the resulting string after no more operations can be preformed.

    Note: Consider the alphabet as circular, thus 'a' and 'z' are consecutive.
    '''
    def resultingString_fails(self, s: str) -> str:
        alphabet = "abcdefghijklmnopqrstuvwxyza"
        adjacent = set()
        for i in range(len(alphabet)-1):
            adjacent.add(alphabet[i:i+2])
            adjacent.add(alphabet[i:i+2][::-1])
        while True:
            answer = ""
            i = 0
            while i < len(s):
                if s[i:i+2] not in adjacent:
                    answer += s[i]
                else:
                    i += 1
                i += 1
            if len(answer) == len(s):
                break
            s = answer
        return answer

    def resultingString(self, s: str) -> str:
        alphabet = "abcdefghijklmnopqrstuvwxyza"
        adjacent = set()
        for i in range(len(alphabet)-1):
            adjacent.add(alphabet[i:i+2])
            adjacent.add(alphabet[i:i+2][::-1])
        queue = []
        for c in s:
            queue.append(c)
            if len(queue) > 1 and queue[-2]+queue[-1] in adjacent:
                queue.pop()
                queue.pop()
        return "".join(queue)

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "abc"
        o = "c"
        self.assertEqual(s.resultingString(i), o)

    def test_two(self):
        s = Solution()
        i = "adcb"
        o = ""
        self.assertEqual(s.resultingString(i), o)

    def test_three(self):
        s = Solution()
        i = "zadb"
        o = "db"
        self.assertEqual(s.resultingString(i), o)

    def test_four(self):
        s = Solution()
        i = "llgjfilkhgiil"
        o = "llgil"
        self.assertEqual(s.resultingString(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)