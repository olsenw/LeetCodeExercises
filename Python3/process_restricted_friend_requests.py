# needed for python unit testings
# https://docs.python.org/3/library/unittest.html
from collections import defaultdict
import unittest

# required for type hinting
# https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html
from typing import List, Dict, Set, Optional

class Solution:
    '''
    Given an integer n indicated the number of people in a network. Each person
    is labeled from 0 to n-1.

    Also given a 0-indexed 2D integer array restrictions, where
    restrictions[i] = [xi,yi] means that person xi and person yi cannot become
    friends, either directly or indirectly through other people.

    Initially, no one is friends with each other. Given a list of friend
    requests as a 0-indexed 2D integer array requests, where
    requests[j] = [uj, vj] is a friend request between person uj and person vj.

    A friend request is successful if uj and vj can be friends. Each friend
    request is processed in the given order, and upon a successful request, uj
    and vj become direct friends for all future friend requests.

    Return a boolean array result, where each result[j] is true if the jth
    friend request is successful of false if it is not.

    Note: If uj and vj are already direct friends, the request is still
    successful.
    '''
    def friendRequests_incomplete(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        group = list(range(n))
        restrictions:dict[set] = defaultdict(set)
        for x,y in restrictions:
            restrictions[group[x]].add(y)
            restrictions[group[y]].add(x)
        answer = []
        for u,v in requests:
            # x,y = 
            # if gr
            pass
        return answer

    # based on hint to use Union Find
    def friendRequests_incorrect(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # https://www.geeksforgeeks.org/dsa/introduction-to-disjoint-set-data-structure-or-union-find-algorithm/
        class DSU:
            def __init__(self, n:int) -> None:
                # each element is representative of their own group
                self.parent = list(range(n))

            # Find the group representative by path compression
            def find(self, x:int) -> int:
                if self.parent[x] == x:
                    return x
                self.parent[x] = self.find(self.parent[x])
                return self.parent[x]

            # Merge group containing x into group containing y
            def unionSet(self, x:int, y:int) -> None:
                a = self.find(x)
                b = self.find(y)
                if a != b:
                    self.parent[a] = b
        answer = []
        # Union Find to track friendships
        friends = DSU(n)
        # Union Find to track enemies
        enemies = DSU(n)
        for x,y in restrictions:
            enemies.unionSet(x,y)
        for x,y in requests:
            a = friends.find(x)
            b = friends.find(y)
            ea = enemies.find(a)
            eb = enemies.find(b)
            if ea != eb:
                answer.append(True)
                friends.unionSet(x,y)
            else:
                answer.append(False)
        return answer

    def friendRequests_closer(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # https://www.geeksforgeeks.org/dsa/introduction-to-disjoint-set-data-structure-or-union-find-algorithm/
        class DSU:
            def __init__(self, n:int) -> None:
                # each element is representative of their own group
                self.parent = list(range(n))

            # Find the group representative by path compression
            def find(self, x:int) -> int:
                if self.parent[x] == x:
                    return x
                self.parent[x] = self.find(self.parent[x])
                return self.parent[x]

            # Merge group containing x into group containing y
            def unionSet(self, x:int, y:int) -> None:
                a = self.find(x)
                b = self.find(y)
                if a != b:
                    self.parent[a] = b
        answer = []
        # Union Find to track friendships
        friends = DSU(n)
        # track who direct enemies are
        enemies = [set() for _ in range(n)]
        for x,y in restrictions:
            enemies[x].add(y)
            enemies[y].add(x)
        for x,y in requests:
            a = friends.find(x)
            ea = {friends.find(a) for a in enemies[x]}
            b = friends.find(y)
            eb = {friends.find(b) for b in enemies[y]}
            if a in eb or b in ea:
                answer.append(False)
            else:
                answer.append(True)
                friends.unionSet(x,y)
        return answer

    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # https://www.geeksforgeeks.org/dsa/introduction-to-disjoint-set-data-structure-or-union-find-algorithm/
        class DSU:
            def __init__(self, n:int) -> None:
                # each element is representative of their own group
                self.parent = list(range(n))

            # Find the group representative by path compression
            def find(self, x:int) -> int:
                if self.parent[x] == x:
                    return x
                self.parent[x] = self.find(self.parent[x])
                return self.parent[x]

            # Merge group containing x into group containing y
            def unionSet(self, x:int, y:int) -> None:
                a = self.find(x)
                b = self.find(y)
                if a != b:
                    self.parent[a] = b
        answer = []
        # Union Find to track friendships
        friends = DSU(n)
        # track who direct enemies are
        enemies = {(min(x,y),max(x,y)) for x,y in restrictions}
        for x,y in requests:
            a = friends.find(x)
            b = friends.find(y)
            for ex,ey in enemies:
                ea = friends.find(ex)
                eb = friends.find(ey)
                if (a == ea and b == eb) or (a == eb and b == ea):
                    answer.append(False)
                    break
            else:
                friends.unionSet(x,y)
                answer.append(True)
        return answer

class UnitTesting(unittest.TestCase):
    def test_one(self):
        s = Solution()
        i = 3
        j = [[0,1]]
        k = [[0,2],[2,1]]
        o = [True,False]
        self.assertEqual(s.friendRequests(i,j,k), o)

    def test_two(self):
        s = Solution()
        i = 3
        j = [[0,1]]
        k = [[1,2],[0,2]]
        o = [True,False]
        self.assertEqual(s.friendRequests(i,j,k), o)

    def test_three(self):
        s = Solution()
        i = 5
        j = [[0,1],[1,2],[2,3]]
        k = [[0,4],[1,2],[3,1],[3,4]]
        o = [True,False,True,False]
        self.assertEqual(s.friendRequests(i,j,k), o)

if __name__ == '__main__':
    unittest.main(verbosity=2)