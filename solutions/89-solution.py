import sys

def count_upto(N, k):
    digits = list(map(int, str(N)))
    dp_tight = [0] * k
    dp_free = [0] * k
    dp_tight[0] = 1  # empty prefix
    for limit in digits:
        new_tight = [0] * k
        new_free = [0] * k
        # transitions from tight states
        if any(dp_tight):
            for rem, cnt in enumerate(dp_tight):
                if cnt == 0:
                    continue
                for d in range(limit + 1):
                    nr = (rem + d) % k
                    if d == limit:
                        new_tight[nr] += cnt
                    else:
                        new_free[nr] += cnt
        # transitions from free states
        if any(dp_free):
            for rem, cnt in enumerate(dp_free):
                if cnt == 0:
                    continue
                for d in range(10):
                    nr = (rem + d) % k
                    new_free[nr] += cnt
        dp_tight, dp_free = new_tight, new_free
    return dp_tight[0] + dp_free[0]

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    q = int(data[0])
    out_lines = []
    idx = 1
    for _ in range(q):
        N = int(data[idx]); k = int(data[idx + 1]); idx += 2
        total = count_upto(N, k) - 1  # exclude 0
        out_lines.append(str(total))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()