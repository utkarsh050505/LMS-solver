import sys
from collections import deque

def solve():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    q = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(n - 1):
        u = next(it); v = next(it)
        adj[u].append(v)
        adj[v].append(u)
    LOG = (n).bit_length()
    parent = [0] * n
    depth = [0] * n
    visited = [False] * n
    dq = deque([0])
    visited[0] = True
    parent[0] = 0
    while dq:
        v = dq.popleft()
        for to in adj[v]:
            if not visited[to]:
                visited[to] = True
                depth[to] = depth[v] + 1
                parent[to] = v
                dq.append(to)
    up = [[0] * n for _ in range(LOG)]
    up[0] = parent[:]
    for k in range(1, LOG):
        prev = up[k - 1]
        cur = up[k]
        for v in range(n):
            cur[v] = prev[prev[v]]
    out_lines = []
    for _ in range(q):
        u = next(it); v = next(it)
        if depth[u] < depth[v]:
            u, v = v, u
        diff = depth[u] - depth[v]
        bit = 0
        while diff:
            if diff & 1:
                u = up[bit][u]
            diff >>= 1
            bit += 1
        if u == v:
            out_lines.append(str(u))
            continue
        for k in range(LOG - 1, -1, -1):
            if up[k][u] != up[k][v]:
                u = up[k][u]
                v = up[k][v]
        out_lines.append(str(parent[u]))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()