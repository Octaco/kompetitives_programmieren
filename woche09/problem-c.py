import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    k = int(data[idx])
    idx += 1

    dishes: dict[bytes, int] = {}

    def get_dish(name: bytes) -> int:
        i = dishes.get(name)
        if i is None:
            i = len(dishes)
            dishes[name] = i
        return i

    edges: list[tuple[int, int, int]] = []

    for _ in range(n):
        rule = data[idx]
        idx += 1
        a = get_dish(data[idx])
        idx += 1
        b = get_dish(data[idx])
        idx += 1
        t = int(data[idx])
        idx += 1
        if rule == b"SIM":
            edges.append((a, b, t))
            edges.append((b, a, t))
        else:
            edges.append((b, a, -t))

    nd = len(dishes)
    s = nd
    for i in range(nd):
        edges.append((s, i, k))
        edges.append((i, s, 0))

    V = nd + 1
    INF = float("inf")
    dist = [INF] * V
    dist[s] = 0

    for _ in range(V - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break

    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            print("NO")
            return

    print("YES")


if __name__ == "__main__":
    main()
