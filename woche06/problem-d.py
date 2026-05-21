import sys

input = sys.stdin.readline


def main():
    h, n = map(int, input().split())

    bases: dict[tuple[int, int], int] = {}
    for _ in range(n):
        x, y, z = map(int, input().split())
        for a, b, height in ((x, y, z), (x, z, y), (y, z, x)):
            bx, by = (a, b) if a <= b else (b, a)
            if bases.get((bx, by), 0) < height:
                bases[(bx, by)] = height

    items = sorted((bx, by, ht) for (bx, by), ht in bases.items())
    N = len(items)
    dp = [0] * N
    for i in range(N):
        bx, by, ht = items[i]
        best = 0
        for j in range(i):
            jx, jy, _ = items[j]
            if jx < bx and jy < by and dp[j] > best:
                best = dp[j]
        dp[i] = best + ht
        if dp[i] >= h:
            print("yes")
            return

    print("no")


if __name__ == "__main__":
    main()
