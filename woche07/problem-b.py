import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    adj: list[list[int]] = [[] for _ in range(n + 1)]
    idx = 1
    for _ in range(n - 1):
        x = int(data[idx]); idx += 1
        y = int(data[idx]); idx += 1
        adj[x].append(y)
        adj[y].append(x)

    root = 1
    parent = [0] * (n + 1)
    parent[root] = -1
    order: list[int] = []
    stack = [root]
    visited = [False] * (n + 1)
    visited[root] = True
    while stack:
        v = stack.pop()
        order.append(v)
        for u in adj[v]:
            if not visited[u]:
                visited[u] = True
                parent[u] = v
                stack.append(u)

    dp0 = [0] * (n + 1)
    dp1 = [0] * (n + 1)

    for v in reversed(order):
        dp1[v] = 1
        for u in adj[v]:
            if u == parent[v]:
                continue
            dp0[v] += max(dp0[u], dp1[u])
            dp1[v] += dp0[u]

    print(max(dp0[root], dp1[root]))


if __name__ == "__main__":
    main()
