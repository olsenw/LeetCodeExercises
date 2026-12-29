# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n-1,
    represented by a 2D array edges, where edges[i] = [ui, vi] indicates a
    directed edge from node ui to vi. Each node has an associated score given in
    an array score, where score[i] represents the score of node i.

    Process the nodes in a valid topological order. Each node is assigned a
    1-based position in the processing order.

    The profit is calculated by summing up the product of each node's score and
    its position in the ordering.

    Return the maximum possible profit achievable with an optimal topological
    order.

    A topological order of a DAG is a linear ordering of its nodes such that for
    every directed edge u -> v, node u comes before v in the ordering.
    '''
    # Topological sort does not necessarily result in a unique ordering
    # additionally it may be worth having a low score if successor nodes are
    # high value
    # 
    # based on leetcode editorial
    # https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/editorial/?envType=daily-question&envId=2026-12-29
    # because n <= 22 can represents sets using bitmask
    # can then find the best score for given sets in given order using dp
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # sets of nodes u with directed edge to v
        previous = [0] * n
        for u,v in edges:
            previous[v] |= 1 << u
        nodes = [(1 << v, previous[v], score[v]) for v in range(n)]
        # maximum profit obtainable after processing exactly f[S] nodes (S is binary encoded)
        f = [-1] * ( 1 << n)
        # no processed nodes -> score of zero
        f[0] = 0
        for s,profit in enumerate(f):
            if profit == -1:
                continue
            pos = s.bit_count() + 1
            for bit, need, val in nodes:
                if s & bit or s & need != need:
                    continue
                t = s | bit
                candidate = profit + pos * val
                if candidate > f[t]:
                    f[t] = candidate
        return f[-1]

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = 2
        j = [[0,1]]
        k = [2,3]
        o = 8
        self.assertEqual(s.maxProfit(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = 3
        j = [[0,1],[0,2]]
        k = [1,6,3]
        o = 25
        self.assertEqual(s.maxProfit(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)