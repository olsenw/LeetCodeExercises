# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given four integers length, width, and mass, representing the dimensions and
    mass of a box, respectively, return a string representing the category of
    the box.
    * The box is "Bulky" if:
      * Any of the dimensions of the box is greater or equal to 10^4.
      * Or, the volume of the box is greater or equal to 10^9.
    * If the mass of the box is greater or equal to 100, it is "Heavy".
    * If the box is both "Bulky" and "Heavy", then its category is "Both".
    * If the box is neither "Bulky" nor "Heavy", then its category is "Neither".
    * If the box is "Bulky" but not "Heavy", then its category is "Bulky".
    * If the box is "Heavy" but not "Bulky", then its category is "Heavy".

    Note that the volume of the box is the product of its length, width and
    height.
    '''
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky = any(d >= 10**4 for d in [length, width, height]) or (length * width * height >= 10**9)
        heavy = mass >= 100
        if bulky and heavy:
            return "Both"
        elif bulky:
            return "Bulky"
        elif heavy:
            return "Heavy"
        else:
            return "Neither"

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = 1000, 35, 700, 300
        o = "Heavy"
        self.assertEqual(s.categorizeBox(*i), o)

    def test_two(self):
        s = Solution()
        i = 200, 50, 800, 50
        o = "Neither"
        self.assertEqual(s.categorizeBox(*i), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)