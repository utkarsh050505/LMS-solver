import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    a.sort()
    reach = 0
    for v in a:
        if v > reach + 1:
            break
        reach += v
    print(reach + 1)

if __name__ == "__main__":
    main()