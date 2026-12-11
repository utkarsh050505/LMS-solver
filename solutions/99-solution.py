import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    activities = []
    for _ in range(n):
        s = int(next(it))
        f = int(next(it))
        activities.append((f, s))
    activities.sort()
    count = 0
    last_end = -1
    for f, s in activities:
        if s >= last_end:
            count += 1
            last_end = f
    sys.stdout.write(str(count))

if __name__ == "__main__":
    solve()