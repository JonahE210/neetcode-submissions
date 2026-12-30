class UnionFind:

    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(1, n + 1):
            self.par[i] = i
            self.rank[i] = 0

    def find(self, x):
        p = x
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p

    def union(self, x, y):

        n1, n2 = self.find(x), self.find(y)

        if n1 == n2:
            return False
        elif self.rank[n1] > self.rank[n2]:
            self.par[n2] = n1
        elif self.rank[n2] > self.rank[n1]:
            self.par[n1] = n2
        else:
            self.par[n1] = n2
            self.rank[n1] += 1

        return True



class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        num_edges = len(edges)

        sol = UnionFind(num_edges)

        for vertexOne, vertexTwo in edges:
    
            canUnion = sol.union(vertexOne, vertexTwo)
            if not canUnion:
                return [vertexOne, vertexTwo]
                
        return []



