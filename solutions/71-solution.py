import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it)); m = int(next(it)); src = int(next(it)); dst = int(next(it)); k = int(next(it))
    edges = [(int(next(it)), int(next(it)), int(next(it))) for _ in range(m)]
    max_legs = k + 1  # allowed number of legs
    INF = 10**18
    dp = [[INF] * n for _ in range(max_legs + 1)]
    dp[0][src] = 0
    for t in range(1, max_legs + 1):
        cur = dp[t]
        prev = dp[t - 1]
        for u, v, w in edges:
            pu = prev[u]
            if pu != INF:
                nv = pu + w
                if nv < cur[v]:
                    cur[v] = nv
    best_cost = INF
    best_legs = -1
    for t in range(1, max_legs + 1):
        c = dp[t][dst]
        if c < best_cost:
            best_cost = c
            best_legs = t
    if best_cost == INF:
        sys.stdout.write("-1 -1")
    else:
        sys.stdout.write(f"{best_cost} {best_legs}")

if __name__ == "__main__":
    solve()