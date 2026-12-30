class UnionFind:
    
    def __init__(self, n: int):
        self.par = {}
        self.rank = {}
        self.num_components = n

        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0

    def find(self, x: int) -> int:
        p = x
        while p != self.par[p]:
            self.par[p]= self.par[self.par[p]]
            p = self.par[p]

        return p
    def isSameComponent(self, x: int, y: int) -> bool:
        currOne, currTwo = self.find(x), self.find(y)

        return currOne == currTwo

    def union(self, x: int, y: int) -> bool:
        n1, n2 = self.find(x), self.find(y)

        if n1 == n2:
            return False
        elif self.rank[n1] < self.rank[n2]:
            self.par[n1] = n2
        elif self.rank[n1] > self.rank[n2]:
            self.par[n2] = n1
        else:
            self.par[n2] = n1
            self.rank[n1] += 1

        self.num_components -= 1
        return True

    def getNumComponents(self) -> int:
        return self.num_components
