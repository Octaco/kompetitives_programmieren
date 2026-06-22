import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    pts: list[tuple[float, float]] = []
    for _ in range(n):
        x = float(data[idx])
        idx += 1
        y = float(data[idx])
        idx += 1
        pts.append((x, y))

    eps = 1e-9
    count = 0
    for i in range(n):
        ax, ay = pts[i]
        bx, by = pts[(i + 1) % n]
        pos = neg = False
        for j in range(n):
            if j == i or j == (i + 1) % n:
                continue
            cx, cy = pts[j]
            cr = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
            if cr > eps:
                pos = True
            elif cr < -eps:
                neg = True
            else:
                pos = neg = True
                break
        if pos ^ neg:
            count += 1

    print(count)


if __name__ == "__main__":
    main()
