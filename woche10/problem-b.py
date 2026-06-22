import sys


def ccw(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    # cross product beteween AB BC
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def convex_hull(poly: list[tuple[int, int]]) -> list[tuple[int, int]]:
    poly = sorted(set(poly))
    n = len(poly)
    if n <= 1:
        return poly
    h: list[tuple[int, int]] = [(0, 0)] * (2 * n)
    k = 0
    for i in range(n):
        while k > 1 and ccw(h[k - 2], h[k - 1], poly[i]) <= 0:
            k -= 1
        h[k] = poly[i]
        k += 1
    t = k
    for i in range(n - 1, -1, -1):
        while k > t and ccw(h[k - 2], h[k - 1], poly[i]) <= 0:
            k -= 1
        h[k] = poly[i]
        k += 1
    return h[: k - 1 if k > 1 else k]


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
        idx += 2
        pts.append((x, y))

    hull = convex_hull(pts)
    hull.sort()
    out = [str(len(hull))]
    for x, y in hull:
        out.append(f"{x} {y}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
