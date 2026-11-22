import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    head = int(next(it))
    tail = int(next(it))
    value = [0] * n
    prv = [0] * n
    nxt = [0] * n
    for i in range(n):
        value[i] = int(next(it))
        prv[i] = int(next(it))
        nxt[i] = int(next(it))

    # backward pass, keep running maximum
    cur = tail
    max_val = value[cur]
    cur = prv[cur]  # start with node before tail
    while cur != -1:
        prev = prv[cur]  # store predecessor before any unlinking
        if value[cur] < max_val:
            a = prev
            b = nxt[cur]
            if a != -1:
                nxt[a] = b
            else:
                head = b
            if b != -1:
                prv[b] = a
            # max_val unchanged
        else:
            if value[cur] > max_val:
                max_val = value[cur]
            # node kept
        cur = prev

    # forward traversal from new head
    forward_slots = []
    forward_vals = []
    cur = head
    while cur != -1:
        forward_slots.append(str(cur))
        forward_vals.append(str(value[cur]))
        cur = nxt[cur]

    # backward traversal from tail
    backward_slots = []
    cur = tail
    while cur != -1:
        backward_slots.append(str(cur))
        cur = prv[cur]

    cnt = len(forward_slots)
    out = [
        str(cnt),
        ' '.join(forward_slots),
        ' '.join(backward_slots),
        ' '.join(forward_vals)
    ]
    sys.stdout.write('\n'.join(out))

if __name__ == "__main__":
    main()