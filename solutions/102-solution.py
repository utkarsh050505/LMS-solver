import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    root = int(data[1])
    value = [0] * n
    left = [ -1 ] * n
    right = [ -1 ] * n
    p = 2
    for i in range(n):
        value[i] = int(data[p]); left[i] = int(data[p + 1]); right[i] = int(data[p + 2]); p += 3

    sys.setrecursionlimit(20000)
    best = -10**9

    def dfs(u):
        nonlocal best
        if u == -1:
            return 0
        l_gain = dfs(left[u])
        r_gain = dfs(right[u])
        l_use = l_gain if l_gain > 0 else 0
        r_use = r_gain if r_gain > 0 else 0
        candidate = value[u] + l_use + r_use
        if candidate > best:
            best = candidate
        return value[u] + (l_use if l_use > r_use else r_use)

    dfs(root)
    print(best)

if __name__ == "__main__":
    main()