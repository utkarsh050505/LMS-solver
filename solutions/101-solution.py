import sys

def main():
    data = sys.stdin.read().split()
    if len(data) < 2:
        return
    s, t = data[0], data[1]
    n, m = len(s), len(t)
    # Ensure t is the shorter for less memory if desired
    # but we keep as is for simplicity
    prev = list(range(m + 1))
    cur = [0] * (m + 1)
    for i in range(1, n + 1):
        cur[0] = i
        si = s[i - 1]
        for j in range(1, m + 1):
            if si == t[j - 1]:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev, cur = cur, prev
    sys.stdout.write(str(prev[m]))

if __name__ == "__main__":
    main()