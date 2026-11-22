import sys, math

def solve():
    data = sys.stdin.read().strip()
    if not data:
        print("true")
        return
    # Remove surrounding brackets if present
    data = data.strip()
    if data and data[0] == '[' and data[-1] == ']':
        data = data[1:-1]
    if not data.strip():
        print("true")
        return
    parts = data.split(',')
    vals = []
    for p in parts:
        token = p.strip()
        if token.lower() in ('null', 'none', ''):
            vals.append(None)
        else:
            try:
                vals.append(int(token))
            except:
                # fallback for possible stray characters
                vals.append(None)
    n = len(vals)
    if n == 0 or vals[0] is None:
        print("true")
        return
    stack = [(0, -math.inf, math.inf)]
    while stack:
        idx, low, high = stack.pop()
        if idx >= n:
            continue
        v = vals[idx]
        if v is None:
            continue
        if not (low < v < high):
            print("false")
            return
        left = 2 * idx + 1
        right = 2 * idx + 2
        stack.append((right, v, high))
        stack.append((left, low, v))
    print("true")

if __name__ == "__main__":
    solve()