import sys

MOD = 1000000007

def mod_pow(base, exp):
    result = 1
    base %= MOD
    while exp:
        if exp & 1:
            result = (result * base) % MOD
        base = (base * base) % MOD
        exp >>= 1
    return result

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    q = int(data[0])
    out = []
    idx = 1
    for _ in range(q):
        x = int(data[idx]); n = int(data[idx + 1])
        idx += 2
        out.append(str(mod_pow(x, n)))
    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()