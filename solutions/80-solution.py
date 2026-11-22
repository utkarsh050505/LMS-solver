import sys

sys.setrecursionlimit(10000)

def count_n_queens(n):
    if n == 0:
        return 1
    all_mask = (1 << n) - 1
    def dfs(cols, d1, d2):
        if cols == all_mask:
            return 1
        cnt = 0
        # positions available in current row
        avail = ~(cols | d1 | d2) & all_mask
        while avail:
            bit = avail & -avail
            avail -= bit
            cnt += dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1)
        return cnt
    return dfs(0, 0, 0)

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    q = int(data[0])
    ns = list(map(int, data[1:1+q]))
    max_n = max(ns) if ns else 0
    pre = [0] * (max_n + 1)
    for n in range(max_n + 1):
        pre[n] = count_n_queens(n)
    out_lines = [str(pre[n]) for n in ns]
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()