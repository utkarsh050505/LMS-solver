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
    for i in range(n):
        value[i] = int(data[p])
        nxt[i] = int(data[p + 1])
        p += 2

    order = []
    cur = head
    while cur != -1:
        order.append(cur)
        cur = nxt[cur]

    ans = [0] * n
    stack = []
    for idx in order:
        cur_val = value[idx]
        while stack and cur_val > value[stack[-1]]:
            prev = stack.pop()
            ans[prev] = cur_val
        stack.append(idx)

    out = ' '.join(str(ans[idx]) for idx in order)
    sys.stdout.write(out)

if __name__ == "__main__":
    main()