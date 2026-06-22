import sys
from itertools import combinations


def rectangle_order(pts: list[tuple[int, int]]) -> list[tuple[int, int]] | None:
    p = pts
    for i in range(1, 4):
        a, c = p[0], p[i]
        b, d = [p[j] for j in range(1, 4) if j != i]
        if a[0] + c[0] == b[0] + d[0] and a[1] + c[1] == b[1] + d[1]:
            dac2 = (a[0] - c[0]) ** 2 + (a[1] - c[1]) ** 2
            dbd2 = (b[0] - d[0]) ** 2 + (b[1] - d[1]) ** 2
            if dac2 == dbd2:
                return [a, d, c, b]
    return None


def disjoint(poly1: list[tuple[int, int]], poly2: list[tuple[int, int]]) -> bool:
    for poly in (poly1, poly2):
        m = len(poly)
        for i in range(m):
            ax, ay = poly[i]
            bx, by = poly[(i + 1) % m]
            nx, ny = -(by - ay), bx - ax
            p1 = [nx * x + ny * y for x, y in poly1]
            p2 = [nx * x + ny * y for x, y in poly2]
            if max(p1) < min(p2) or max(p2) < min(p1):
                return True
    return False


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    pts: list[tuple[int, int]] = []
    for _ in range(n):
        x = int(data[idx])
        idx += 1
        y = int(data[idx])
        idx += 1
        pts.append((x, y))

    for rect_idx in combinations(range(n), 4):
        rect = rectangle_order([pts[i] for i in rect_idx])
        if rect is None:
            continue
        remaining = [i for i in range(n) if i not in rect_idx]
        for tri_idx in combinations(remaining, 3):
            tri = [pts[i] for i in tri_idx]
            if disjoint(rect, tri):
                print("possible")
                for x, y in rect:
                    print(f"{x} {y}")
                for x, y in tri:
                    print(f"{x} {y}")
                return

    print("impossible")


if __name__ == "__main__":
    main()
