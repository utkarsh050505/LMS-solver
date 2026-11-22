import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    vals = list(map(int, data[1:1 + n]))
    cur = best = vals[0]
    for v in vals[1:]:
        cur = v if cur + v < v else cur + v
        if cur > best:
            best = cur
    sys.stdout.write(str(best))

if __name__ == "__main__":
    main()