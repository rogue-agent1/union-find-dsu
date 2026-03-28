#!/usr/bin/env python3
"""Union-Find (Disjoint Set Union) with path compression and union by rank."""
import sys

class UnionFind:
    def __init__(self, n=0):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n
    def add(self, x):
        while x >= len(self.parent):
            self.parent.append(len(self.parent))
            self.rank.append(0)
            self.count += 1
    def find(self, x):
        if self.parent[x] != x: self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        self.count -= 1
        return True
    def connected(self, x, y): return self.find(x) == self.find(y)
    def components(self):
        groups = {}
        for i in range(len(self.parent)):
            r = self.find(i)
            groups.setdefault(r, []).append(i)
        return list(groups.values())

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    uf = UnionFind(n)
    if '--demo' in sys.argv:
        import random
        edges = [(random.randint(0,n-1), random.randint(0,n-1)) for _ in range(n)]
        for u, v in edges:
            uf.union(u, v)
            print(f"union({u},{v}) → {uf.count} components")
        print(f"\nComponents: {uf.components()}")
    else:
        print(f"Union-Find (n={n}). Commands: union <x> <y>, find <x>, connected <x> <y>, components, quit")
        while True:
            try: line = input('> ').split()
            except EOFError: break
            if not line: continue
            if line[0] == 'quit': break
            elif line[0] == 'union': print("Merged" if uf.union(int(line[1]),int(line[2])) else "Already connected")
            elif line[0] == 'find': print(uf.find(int(line[1])))
            elif line[0] == 'connected': print(uf.connected(int(line[1]),int(line[2])))
            elif line[0] == 'components': print(uf.components())
