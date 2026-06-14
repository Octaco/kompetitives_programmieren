import sys
from collections import deque


def can_win(t: int, n: int, wins: list[int], matches: list[tuple[int, int]]) -> bool:
    # best case: t wins every match it plays
    target = wins[t] + sum(1 for a, b in matches if a == t or b == t)
    # any other team already past target -> t is eliminated
    for i in range(n):
        if i != t and wins[i] > target:
            return False

    # matches not involving t still need a winner assigned
    remaining = [(a, b) for a, b in matches if a != t and b != t]
    if not remaining:
        return True

    # flow network: source -> match -> team -> sink
    s = 0
    sink = 1 + n + len(remaining)
    V = sink + 1

    graph: list[list[list[int]]] = [[] for _ in range(V)]

    def add_edge(u: int, v: int, cap: int) -> None:
        graph[u].append([v, cap, len(graph[v])])
        graph[v].append([u, 0, len(graph[u]) - 1])

    # each match contributes exactly 1 win to one of its two teams
    for m_idx, (a, b) in enumerate(remaining):
        match_node = 1 + n + m_idx
        add_edge(s, match_node, 1)
        add_edge(match_node, 1 + a, 1)
        add_edge(match_node, 1 + b, 1)

    # team i can absorb up to (target - wins[i]) more wins
    for i in range(n):
        if i == t:
            continue
        add_edge(1 + i, sink, target - wins[i])

    # --- Dinic's max-flow ---
    level = [-1] * V
    it = [0] * V
    INF = float("inf")

    def bfs() -> bool:
        # build layered graph by distance from source
        for i in range(V):
            level[i] = -1
        level[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v, cap, _ in graph[u]:
                if cap > 0 and level[v] < 0:
                    level[v] = level[u] + 1
                    q.append(v)
        return level[sink] >= 0

    def dfs(u: int, pushed: int) -> int:
        # push flow along strictly increasing levels; it[u] skips dead edges
        if u == sink:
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
            f = dfs(s, INF)
            if f == 0:
                break
            flow += f

    # feasible iff every remaining match got assigned without overflowing any team
    return flow == len(remaining)


def main() -> None:
    sys.setrecursionlimit(5000)
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    m = int(data[idx])
    idx += 1
    wins = [int(data[idx + i]) for i in range(n)]
    idx += n
    matches: list[tuple[int, int]] = []
    for _ in range(m):
        a = int(data[idx]) - 1
        idx += 1
        b = int(data[idx]) - 1
        idx += 1
        matches.append((a, b))

    out = []
    for t in range(n):
        out.append("yes" if can_win(t, n, wins, matches) else "no")
    print("\n".join(out))


if __name__ == "__main__":
    main()
