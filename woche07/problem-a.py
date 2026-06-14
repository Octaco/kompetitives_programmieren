import sys
from bisect import bisect_left


def main() -> None:
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    farmers = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]

    farmers.sort(key=lambda p: (p[0], -p[1]))

    tails: list[int] = []
    for _, w in farmers:
        x = -w
        pos = bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x

    print(len(tails))


if __name__ == "__main__":
    main()
