import sys
from collections import deque


def feasible(
    x: int,
    a: list[int],
    owned: list[int],
    is_border: list[bool],
    adj: list[str],
    A: int,
) -> bool:
    # demand per owned region: x if border, 1 if interior
    L = {}
    total_L = 0
    for i in owned:
        L[i] = x if is_border[i] else 1
        total_L += L[i]
    if A < total_L:
        return False

    # nodes: 0=S, 1..n_own=in, n_own+1..2*n_own=out, 2*n_own+1=T
    n_own = len(owned)
    S = 0
    T = 2 * n_own + 1
    V = T + 1

    graph: list[list[list[int]]] = [[] for _ in range(V)]

    def add_edge(u: int, v: int, cap: int) -> None:
        graph[u].append([v, cap, len(graph[v])])
        graph[v].append([u, 0, len(graph[u]) - 1])

    # supply a[r] from S to in-node, demand L[r] from out-node to T
    for k, r in enumerate(owned):
        add_edge(S, 1 + k, a[r])
        add_edge(1 + n_own + k, T, L[r])

    # army at ri can stay (ri == rj) or move to adjacent owned rj
    for ki, ri in enumerate(owned):
        for kj, rj in enumerate(owned):
            if ri == rj or adj[ri][rj] == "Y":
                add_edge(1 + ki, 1 + n_own + kj, A)

    # find max-flow
    level = [-1] * V
    it = [0] * V
    INF = float("inf")

    def bfs() -> bool:
        for i in range(V):
            level[i] = -1
        level[S] = 0
        q = deque([S])
        while q:
            u = q.popleft()
            for v, cap, _ in graph[u]:
                if cap > 0 and level[v] < 0:
                    level[v] = level[u] + 1
                    q.append(v)
        return level[T] >= 0

    def dfs(u: int, pushed: int) -> int:
        if u == T:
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
        for i in range(V):
            it[i] = 0
        while True:
            f = dfs(S, INF)
            if f == 0:
                break
            flow += f

    # feasible iff every region got its required minimum
    return flow == total_L


def main() -> None:
    sys.setrecursionlimit(10000)
    data = sys.stdin.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    a = [int(data[idx + i]) for i in range(n)]
    idx += n
    adj = [data[idx + i] for i in range(n)]
    idx += n

    owned = [i for i in range(n) if a[i] > 0]
    is_border = [False] * n
    for i in owned:
        for j in range(n):
            if adj[i][j] == "Y" and a[j] == 0:
                is_border[i] = True
                break

    A = sum(a)

    # binary search on the largest feasible minimum
    lo, hi = 1, A
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if feasible(mid, a, owned, is_border, adj, A):
            lo = mid
        else:
            hi = mid - 1

    print(lo)


if __name__ == "__main__":
    main()
