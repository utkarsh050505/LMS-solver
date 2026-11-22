import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    def merge_sort(arr):
        length = len(arr)
        if length <= 1:
            return arr, 0
        mid = length // 2
        left, inv_left = merge_sort(arr[:mid])
        right, inv_right = merge_sort(arr[mid:])
        merged = []
        i = j = 0
        inv_count = inv_left + inv_right
        len_left = len(left)
        while i < len_left and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inv_count += len_left - i
                j += 1
        if i < len_left:
            merged.extend(left[i:])
        if j < len(right):
            merged.extend(right[j:])
        return merged, inv_count
    _, inv = merge_sort(a)
    sys.stdout.write(str(inv))

if __name__ == "__main__":
    solve()