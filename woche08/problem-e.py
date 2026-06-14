import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1

    adj: list[list[int]] = [[] for _ in range(n)]
    for _ in range(n - 1):
        x = int(data[idx])
        idx += 1
        y = int(data[idx])
        idx += 1

        adj[x].append(y)
        adj[y].append(x)

    parent = [-1] * n
    order = []
    stack = [0]
    visited = [False] * n
    visited[0] = True
    while stack:  # DFS
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                stack.append(v)

    size = [1] * n
    max_child = [0] * n
    for u in reversed(order):
        if parent[u] != -1:
            size[parent[u]] += size[u]
            if size[u] > max_child[parent[u]]:
                max_child[parent[u]] = size[u]

    best = -1
    for u in range(n):
        score = max(max_child[u], n - size[u])
        if 2 * score <= n:
            best = u
            break

    if best == -1:
        print("impossible")
    else:
        print(best)


if __name__ == "__main__":
    main()
