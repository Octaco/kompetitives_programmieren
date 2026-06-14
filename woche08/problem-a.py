import sys
from collections import deque


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    h = int(data[idx])
    idx += 1

    adj: list[list[int]] = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)
    seen = set()
    for _ in range(h):
        a = int(data[idx])
        idx += 1
        b = int(data[idx])
        idx += 1

        if (a, b) in seen:
            continue

        seen.add((a, b))
        adj[a].append(b)
        indeg[b] += 1

    q: deque[int] = deque(i for i in range(1, n + 1) if indeg[i] == 0)

    order: list[int] = []
    unique = True

    while q:
        if len(q) > 1:
            unique = False

        u = q.popleft()
        order.append(u)

        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    if len(order) < n:
        print("recheck hints")
    elif not unique:
        print("missing hints")
    else:
        sys.stdout.write(" ".join(map(str, order)))


if __name__ == "__main__":
    main()
