import sys
from collections import deque

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    numCourses = int(next(it))
    numPrereqs = int(next(it))
    adj = [[] for _ in range(numCourses)]
    indeg = [0] * numCourses
    for _ in range(numPrereqs):
        a = int(next(it))
        b = int(next(it))
        adj[b].append(a)
        indeg[a] += 1
    q = deque([i for i in range(numCourses) if indeg[i] == 0])
    visited = 0
    while q:
        node = q.popleft()
        visited += 1
        for nei in adj[node]:
            indeg[nei] -= 1
            if indeg[nei] == 0:
                q.append(nei)
    sys.stdout.write("true" if visited == numCourses else "false")

if __name__ == "__main__":
    solve()