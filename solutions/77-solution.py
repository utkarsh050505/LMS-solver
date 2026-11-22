import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    target_value = int(next(it))
    k = int(next(it))
    n = int(next(it))
    root = int(next(it))  # not used directly
    value = [0] * n
    left = [-1] * n
    right = [-1] * n
    for i in range(n):
        value[i] = int(next(it))
        left[i] = int(next(it))
        right[i] = int(next(it))
    # parent pointers
    parent = [-1] * n
    for i in range(n):
        if left[i] != -1:
            parent[left[i]] = i
        if right[i] != -1:
            parent[right[i]] = i
    # map value to index
    val_to_idx = {value[i]: i for i in range(n)}
    start = val_to_idx[target_value]
    visited = [False] * n
    visited[start] = True
    frontier = [start]
    for _ in range(k):
        nxt = []
        for node in frontier:
            for nb in (left[node], right[node], parent[node]):
                if nb != -1 and not visited[nb]:
                    visited[nb] = True
                    nxt.append(nb)
        frontier = nxt
        if not frontier:
            break
    if not frontier:
        sys.stdout.write("NONE")
    else:
        res = sorted(value[i] for i in frontier)
        sys.stdout.write(" ".join(map(str, res)))

if __name__ == "__main__":
    main()