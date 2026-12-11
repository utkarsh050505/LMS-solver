import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0]); head = int(data[1])
    value = [0] * n
    nxt = [0] * n
    p = 2
    for i in range(n):
        value[i] = int(data[p]); nxt[i] = int(data[p + 1]); p += 2
    k = int(data[p])

    # traverse list to collect values in order
    order = []
    cur = head
    while cur != -1:
        order.append(value[cur])
        cur = nxt[cur]

    L = len(order)
    base = L // k
    extra = L % k

    out_lines = []
    idx = 0
    for i in range(k):
        size = base + (1 if i < extra else 0)
        if size == 0:
            out_lines.append("EMPTY")
        else:
            part = order[idx:idx+size]
            out_lines.append(' '.join(map(str, part)))
            idx += size

    sys.stdout.write('\n'.join(out_lines))

if __name__ == "__main__":
    main()