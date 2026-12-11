import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    head = int(data[1])
    value = [0] * n
    nxt = [0] * n
    p = 2
    for _ in range(n):
        v = int(data[p]); nx = int(data[p + 1])
        value[_] = v
        nxt[_] = nx
        p += 2

    # traverse the list to get current order of slots
    order = []
    cur = head
    while cur != -1:
        order.append(cur)
        cur = nxt[cur]

    result = []
    i = 0
    group_size = 1
    total = len(order)
    while i < total:
        actual = group_size
        if i + actual > total:
            actual = total - i
        segment = order[i:i+actual]
        if actual % 2 == 0:
            segment.reverse()
        result.extend(segment)
        i += actual
        group_size += 1

    out_slots = ' '.join(str(s) for s in result)
    out_vals = ' '.join(str(value[s]) for s in result)
    sys.stdout.write(out_slots + '\n' + out_vals)

if __name__ == "__main__":
    main()