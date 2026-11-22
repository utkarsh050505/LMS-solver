import sys
from collections import deque

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0]); m = int(data[1])
    rel = []
    idx = 2
    for _ in range(m):
        u = int(data[idx]); op = data[idx+1]; v = int(data[idx+2])
        rel.append((u, op, v))
        idx += 3

    parent = list(range(n+1))
    rank = [0]*(n+1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return
        if rank[ra] < rank[rb]:
            parent[ra] = rb
        elif rank[ra] > rank[rb]:
            parent[rb] = ra
        else:
            parent[rb] = ra
            rank[ra] += 1

    # unite equalities
    for u, op, v in rel:
        if op == '=':
            union(u, v)

    adj = [[] for _ in range(n+1)]
    indeg = [0]*(n+1)

    # process strict relations
    for u, op, v in rel:
        if op == '=':
            continue
        ru = find(u)
        rv = find(v)
        if ru == rv:
            print("IMPOSSIBLE")
            return
        if op == '<':
            adj[ru].append(rv)
            indeg[rv] += 1
        else:  # '>'
            adj[rv].append(ru)
            indeg[ru] += 1

    # topological sort on component graph
    q = deque()
    total_roots = 0
    for i in range(1, n+1):
        if parent[i] == i:
            total_roots += 1
            if indeg[i] == 0:
                q.append(i)

    processed = 0
    while q:
        node = q.popleft()
        processed += 1
        for nb in adj[node]:
            indeg[nb] -= 1
            if indeg[nb] == 0:
                q.append(nb)

    if processed == total_roots:
        print("POSSIBLE")
    else:
        print("IMPOSSIBLE")

if __name__ == "__main__":
    solve()