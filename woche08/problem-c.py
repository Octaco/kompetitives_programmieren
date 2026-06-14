import sys
from collections import deque


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    m = int(data[idx])
    idx += 1
    l = int(data[idx])
    idx += 1

    adj: list[list[int]] = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)
    for _ in range(m):
        a = int(data[idx])
        idx += 1
        b = int(data[idx])
        idx += 1
        adj[a].append(b)
        indeg[b] += 1

    undirected: list[tuple[int, int]] = []
    for _ in range(l):
        a = int(data[idx])
        idx += 1
        b = int(data[idx])
        idx += 1
        undirected.append((a, b))

    order = [0] * (n + 1)
    q: deque[int] = deque(i for i in range(1, n + 1) if indeg[i] == 0)
    t = 0
    while q:
        u = q.popleft()
        t += 1
        order[u] = t
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    if t < n:
        print("impossible")
        return

    out = ["possible"]
    for a, b in undirected:
        if order[a] < order[b]:
            out.append(f"{a} {b}")
        else:
            out.append(f"{b} {a}")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
