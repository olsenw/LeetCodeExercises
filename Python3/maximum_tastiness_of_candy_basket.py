# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an array of positive integers price where price[i] denotes the price
    of the ith candy and a positive integer k.

    The store sells baskets of k distinct candies. The tastiness of a candy
    basket is the smallest absolute difference of the prices of any two candies
    in the basket.

    Return the maximum tastiness of a candy basket.
    '''
    # based on hints
    def maximumTastiness(self, price: list[int], k: int) -> int:
        n = len(price)
        price.sort()
        def tasty(x:int) -> int:
            last = price[0]
            pieces = 1
            for i in range(1, n):
                if price[i] - last >= x:
                    last = price[i]
                    pieces += 1
            return pieces
        answer = 0
        i, j = 0, price[-1] - price[0]
        while i <= j:
            x = (i + j) // 2
            if tasty(x) >= k:
                answer = x
                i = x + 1
            else:
                j = x - 1
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        #    1,2,5,8,13,21
        i = [13,5,1,8,21,2]
        j = 3
        o = 8
        self.assertEqual(s.maximumTastiness(i,j), o)

    def test_two(self):
        s = Solution()
        i = [1,3,1]
        j = 2
        o = 2
        self.assertEqual(s.maximumTastiness(i,j), o)

    def test_three(self):
        s = Solution()
        i = [7,7,7,7]
        j = 2
        o = 0
        self.assertEqual(s.maximumTastiness(i,j), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)