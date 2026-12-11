import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    target = int(data[1])
    coins = list(map(int, data[2:2 + n]))
    INF = target + 1
    dp = [INF] * (target + 1)
    dp[0] = 0
    for c in coins:
        if c > target:
            continue
        for amt in range(c, target + 1):
            prev = dp[amt - c] + 1
            if prev < dp[amt]:
                dp[amt] = prev
    ans = dp[target]
    if ans > target:
        ans = -1
    sys.stdout.write(str(ans))

if __name__ == "__main__":
    main()