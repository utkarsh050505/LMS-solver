import sys

def max_profit(values):
    if not values:
        return 0
    min_price = values[0]
    best = 0
    for price in values[1:]:
        if price - min_price > best:
            best = price - min_price
        if price < min_price:
            min_price = price
    return best

data = list(map(int, sys.stdin.read().split()))
if not data:
    print(0)
else:
    n = data[0]
    values = data[1:1 + n]
    print(max_profit(values))