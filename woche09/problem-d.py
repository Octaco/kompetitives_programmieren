import sys
from heapq import heappush, heappop


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    m = int(data[idx])
    idx += 1

    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for _ in range(m):
        a = int(data[idx]) - 1
        idx += 1
        b = int(data[idx]) - 1
        idx += 1
        w = int(data[idx])
        idx += 1
        adj[a].append((b, w))
        adj[b].append((a, w))

    INF = float("inf")
    total = 0

    for s in range(n):
        dist = [INF] * n
        dist[s] = 0
        pq = [(0, s)]
        while pq:
            d, u = heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(pq, (nd, v))
        # add sum of distances from s to all t > s (each unordered pair once)
        for t in range(s + 1, n):
            total += dist[t]

    print(4 * total)


if __name__ == "__main__":
    main()
