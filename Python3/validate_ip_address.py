# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import re
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a string queryIP, return "IPv4" if IP is a valid IPv4 address, "IPv6"
    if IP is a valid IPv6 address or "Neither" if IP is not a correct IP of any
    type.

    A valid IPv4 address is an IP in the form "x1.x2.x3.x4" where 0 <= xi <= 255
    and xi cannot contain leading zeros.

    A valid IPv6 address is an IP in the form "x1:x2:x3:x4:x5:x6:x7:x8: where:
    * 1 <= xi.length <= 4
    * xi is a hexadecimal string which may contain digits, lowercase English
      letters ('a' to 'f') and upper-case English letters ('A' to 'F').
    * Leading zeros are allowed in xi.
    '''
    def validIPAddress(self, queryIP: str) -> str:
        def validIPv4(queryIP: str) -> bool:
            regex = r"^([0-9]+\.){3}[0-9]+$"
            match = re.search(regex, queryIP)
            if match:
                for seg in queryIP.split('.'):
                    if len(seg) > 1 and int(seg) == 0:
                        return False
                    elif (len(seg) > 1 and seg[0] == '0') or int(seg) > 255:
                        return False
                return True
            return False
        def validIPv6(queryIP: str) -> bool:
            regex = r"^([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}$"
            match = re.search(regex, queryIP)
            return match is not None
        if validIPv4(queryIP):
            return "IPv4"
        if validIPv6(queryIP):
            return "IPv6"
        return "Neither"

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = "172.16.254.1"
        o = "IPv4"
        self.assertEqual(s.validIPAddress(i), o)

    def test_two(self):
        s = Solution()
        i = "2001:0db8:85a3:0:0:8A2E:0370:7334"
        o = "IPv6"
        self.assertEqual(s.validIPAddress(i), o)

    def test_three(self):
        s = Solution()
        i = "256.256.256.256"
        o = "Neither"
        self.assertEqual(s.validIPAddress(i), o)

    def test_four(self):
        s = Solution()
        i = "01.01.01.01"
        o = "Neither"
        self.assertEqual(s.validIPAddress(i), o)

    def test_five(self):
        s = Solution()
        i = "0.0.0.0"
        o = "IPv4"
        self.assertEqual(s.validIPAddress(i), o)

    def test_six(self):
        s = Solution()
        i = "2001:0db8:85a3:00000:0:8A2E:0370:7334"
        o = "Neither"
        self.assertEqual(s.validIPAddress(i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)