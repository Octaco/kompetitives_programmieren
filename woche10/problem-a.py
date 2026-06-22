import sys
from collections import defaultdict


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    px = int(data[idx])
    idx += 1
    py = int(data[idx])
    idx += 1
    n = int(data[idx])
    idx += 1

    adj: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for _ in range(n):
        x1 = int(data[idx])
        idx += 1
        y1 = int(data[idx])
        idx += 1
        x2 = int(data[idx])
        idx += 1
        y2 = int(data[idx])
        idx += 1
        a, b = (x1, y1), (x2, y2)
        adj[a].append(b)
        adj[b].append(a)

    start = next(iter(adj))
    poly = [start]
    prev = None
    cur = start
    for _ in range(n - 1):
        nbrs = adj[cur]
        nxt = nbrs[0] if nbrs[0] != prev else nbrs[1]
        poly.append(nxt)
        prev, cur = cur, nxt

    num_above = 0
    num_intersects = 0
    m = len(poly)
    for i in range(m):
        p0 = poly[i]
        p1 = poly[(i + 1) % m]
        if p0[1] <= py and p1[1] <= py:
            continue
        if p0[1] > py and p1[1] > py:
            continue
        dx, dy = px - p0[0], py - p0[1]
        d1x, d1y = p1[0] - p0[0], p1[1] - p0[1]
        if d1y < 0:
            d1y = -d1y
            dy = -dy
        if dy * d1x > dx * d1y:
            if (p0[1] - py) * (p1[1] - py) < 0:
                num_intersects += 1
            else:
                num_above += 1

    inside = ((num_intersects + (num_above % 2)) % 2) != 0
    print("jackpot" if inside else "too bad")


if __name__ == "__main__":
    main()
