import sys

def solve():
    s = sys.stdin.read().strip()
    if not s:
        return
    chars = sorted(s)
    n = len(chars)
    used = [False] * n
    res = []
    cur = []

    def backtrack():
        if len(cur) == n:
            res.append(''.join(cur))
            return
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and chars[i] == chars[i-1] and not used[i-1]:
                continue
            used[i] = True
            cur.append(chars[i])
            backtrack()
            cur.pop()
            used[i] = False

    backtrack()
    sys.stdout.write(' '.join(res))

if __name__ == "__main__":
    solve()