import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    r, c = data[0], data[1]
    vals = data[2:]
    mat = [vals[i*c:(i+1)*c] for i in range(r)]
    best = -10**18
    for top in range(r):
        col_sums = [0] * c
        for bottom in range(top, r):
            row = mat[bottom]
            for j in range(c):
                col_sums[j] += row[j]
            # Kadane's algorithm on col_sums
            cur = col_sums[0]
            max_here = cur
            for v in col_sums[1:]:
                cur = v if cur < 0 else cur + v
                if cur > max_here:
                    max_here = cur
            if max_here > best:
                best = max_here
    sys.stdout.write(str(best))

if __name__ == "__main__":
    solve()