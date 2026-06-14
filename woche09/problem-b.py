import sys
from collections import deque


def main() -> None:
    sys.setrecursionlimit(10000)
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    m = int(data[idx])
    idx += 1

    graph: list[list[list[int]]] = [[] for _ in range(n)]

    def add_edge(u: int, v: int, cap: int, rcap: int) -> None:
        graph[u].append([v, cap, len(graph[v])])
        graph[v].append([u, rcap, len(graph[u]) - 1])

    for _ in range(m):
        a = int(data[idx]) - 1
        idx += 1
        b = int(data[idx]) - 1
        idx += 1
        w = int(data[idx])
        idx += 1
        if a != b:
            add_edge(a, b, w, w)

    if n == 1:
        print(0)
        return

    s, t = 0, n - 1
    level = [-1] * n
    it = [0] * n
    INF = float("inf")

    def bfs() -> bool:
        for i in range(n):
            level[i] = -1
        level[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v, cap, _ in graph[u]:
                if cap > 0 and level[v] < 0:
                    level[v] = level[u] + 1
                    q.append(v)
        return level[t] >= 0

    def dfs(u: int, pushed: int) -> int:
        if u == t:
            return pushed
        g = graph[u]
        while it[u] < len(g):
            e = g[it[u]]
            v, cap, rev = e
            if cap > 0 and level[v] == level[u] + 1:
                d = dfs(v, min(pushed, cap))
                if d > 0:
                    e[1] -= d
                    graph[v][rev][1] += d
                    return d
            it[u] += 1
        return 0

    flow = 0
    while bfs():
        for i in range(n):
            it[i] = 0
        while True:
            f = dfs(s, INF)
            if f == 0:
                break
            flow += f

    if flow == 0:
        print("impossible")
    else:
        print(flow)


if __name__ == "__main__":
    main()
