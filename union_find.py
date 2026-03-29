#!/usr/bin/env python3
"""union_find - Disjoint set with path compression and union by rank."""
import sys, argparse, json

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.size = [1] * n
        self.components = n
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.components -= 1
        return True
    def connected(self, x, y):
        return self.find(x) == self.find(y)
    def component_size(self, x):
        return self.size[self.find(x)]

def main():
    p = argparse.ArgumentParser(description="Union-Find CLI")
    p.add_argument("n", type=int, help="Number of elements")
    p.add_argument("--union", nargs="+", help="Pairs to union: a,b a,b ...")
    p.add_argument("--query", nargs="+", help="Check connected: a,b ...")
    args = p.parse_args()
    uf = UnionFind(args.n)
    unions = []
    if args.union:
        for pair in args.union:
            a, b = map(int, pair.split(","))
            merged = uf.union(a, b)
            unions.append({"a": a, "b": b, "merged": merged})
    queries = []
    if args.query:
        for pair in args.query:
            a, b = map(int, pair.split(","))
            queries.append({"a": a, "b": b, "connected": uf.connected(a, b)})
    print(json.dumps({"n": args.n, "components": uf.components, "unions": unions, "queries": queries}, indent=2))

if __name__ == "__main__":
    main()
