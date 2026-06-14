import sys


class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def unite(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def mst(n: int, edges: list[tuple[int, int, int]]) -> int:
    uf = UnionFind(n)
    edges.sort(key=lambda e: e[2])
    total = 0
    for u, v, w in edges:
        if uf.unite(u, v):
            total += w
    return total


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    e = int(data[idx])
    idx += 1

    INF = float("inf")
    rem = [[0] * n for _ in range(n)]
    best_keep_delta = [[INF] * n for _ in range(n)]

    base = 0

    for _ in range(e):
        v1 = int(data[idx]) - 1
        idx += 1
        v2 = int(data[idx]) - 1
        idx += 1
        d = int(data[idx])
        idx += 1
        r = int(data[idx])
        idx += 1
        if v1 == v2:
            base += d
            continue
        rem[v1][v2] += d
        rem[v2][v1] += d
        delta = r - d
        if delta < best_keep_delta[v1][v2]:
            best_keep_delta[v1][v2] = best_keep_delta[v2][v1] = delta

    construct = [[INF] * n for _ in range(n)]
    for _ in range(n * (n - 1) // 2):
        v1 = int(data[idx]) - 1
        idx += 1
        v2 = int(data[idx]) - 1
        idx += 1
        c = int(data[idx])
        idx += 1
        if c < construct[v1][v2]:
            construct[v1][v2] = construct[v2][v1] = c

    edges: list[tuple[int, int, int]] = []
    for i in range(n):
        for j in range(i + 1, n):
            base += rem[i][j]
            w = min(best_keep_delta[i][j], construct[i][j])
            edges.append((i, j, w))

    if n == 1:
        print(base)
        return

    print(base + mst(n, edges))


if __name__ == "__main__":
    main()
