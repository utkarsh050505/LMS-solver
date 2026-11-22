import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    V = int(next(it))
    E = int(next(it))
    adj = [[] for _ in range(V)]
    for _ in range(E):
        u = int(next(it))
        v = int(next(it))
        if u == v:
            print("NO")
            return
        adj[u].append(v)
        adj[v].append(u)
    M = int(next(it))

    if M >= V:
        print("YES")
        return
    if M == 1:
        print("YES" if E == 0 else "NO")
        return
    if M == 2:
        color = [-1] * V
        from collections import deque
        for start in range(V):
            if color[start] != -1:
                continue
            color[start] = 0
            q = deque([start])
            while q:
                v = q.popleft()
                for nb in adj[v]:
                    if color[nb] == -1:
                        color[nb] = color[v] ^ 1
                        q.append(nb)
                    elif color[nb] == color[v]:
                        print("NO")
                        return
        print("YES")
        return

    # General case (3 <= M < V)
    degree = [len(adj[i]) for i in range(V)]
    order = sorted(range(V), key=lambda x: -degree[x])

    colors = [-1] * V          # assigned colour index
    forbid = [0] * V           # bitmask of colours used by coloured neighbours

    sys.setrecursionlimit(10000)

    def dfs(colored_cnt, used):
        if colored_cnt == V:
            return True

        # MRV: choose vertex with fewest available colours
        best_v = -1
        best_opts = M + 1
        for v in order:
            if colors[v] != -1:
                continue
            # colours already used: bits 0..used-1
            existing_mask = ((1 << used) - 1) & ~forbid[v]
            opts = existing_mask.bit_count()
            if used < M:
                opts += 1          # possibility of a new colour
            if opts == 0:
                return False
            if opts < best_opts:
                best_opts = opts
                best_v = v
                if opts == 1:
                    break
        v = best_v

        # try existing colours first
        existing_mask = ((1 << used) - 1) & ~forbid[v]
        col = 0
        while col < used:
            if (existing_mask >> col) & 1:
                colors[v] = col
                changed = []
                for nb in adj[v]:
                    if colors[nb] == -1 and not (forbid[nb] >> col) & 1:
                        forbid[nb] |= 1 << col
                        changed.append(nb)
                if dfs(colored_cnt + 1, used):
                    return True
                for nb in changed:
                    forbid[nb] &= ~(1 << col)
                colors[v] = -1
            col += 1

        # try a new colour
        if used < M:
            col = used
            colors[v] = col
            changed = []
            for nb in adj[v]:
                if colors[nb] == -1 and not (forbid[nb] >> col) & 1:
                    forbid[nb] |= 1 << col
                    changed.append(nb)
            if dfs(colored_cnt + 1, used + 1):
                return True
            for nb in changed:
                forbid[nb] &= ~(1 << col)
            colors[v] = -1

        return False

    print("YES" if dfs(0, 0) else "NO")

if __name__ == "__main__":
    solve()