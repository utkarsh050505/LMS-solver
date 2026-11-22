import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    pre = list(map(int, data[1:1 + n]))
    ino = list(map(int, data[1 + n:1 + 2 * n]))
    pos = {val: i for i, val in enumerate(ino)}
    sys.setrecursionlimit(30000)
    res = []
    def dfs(p_start, i_start, size):
        if size <= 0:
            return
        root = pre[p_start]
        idx = pos[root]
        left_sz = idx - i_start
        right_sz = size - left_sz - 1
        dfs(p_start + 1, i_start, left_sz)
        dfs(p_start + 1 + left_sz, idx + 1, right_sz)
        res.append(root)
    dfs(0, 0, n)
    sys.stdout.write(' '.join(map(str, res)))

if __name__ == "__main__":
    solve()