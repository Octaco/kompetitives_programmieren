import sys
import math


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    a = float(data[idx])
    idx += 1
    n = int(data[idx])
    idx += 1
    xs: list[int] = []
    ys: list[int] = []
    for _ in range(n):
        xs.append(int(data[idx]))
        idx += 1
        ys.append(int(data[idx]))
        idx += 1

    area2 = 0
    for i in range(n):
        j = (i + 1) % n
        area2 += xs[i] * ys[j] - xs[j] * ys[i]
    area = abs(area2) / 2.0

    t = 0.0
    for i in range(n):
        p = (i - 1) % n
        q = (i + 1) % n
        ux, uy = xs[p] - xs[i], ys[p] - ys[i]  # u to previous
        wx, wy = xs[q] - xs[i], ys[q] - ys[i]  # w to next
        t += abs(ux * wy - uy * wx) / 2.0

    s = math.sqrt(t / (area * (1.0 - a)))  # T / s^2 = (1-a) * A
    print(f"{s:.6f}")


if __name__ == "__main__":
    main()
