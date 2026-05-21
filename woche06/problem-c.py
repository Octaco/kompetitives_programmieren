import sys
from bisect import bisect_left

input = sys.stdin.readline


def main():
    n = int(input())
    tours = []
    for _ in range(n):
        a, b, p = map(int, input().split())
        tours.append((b, a, p))

    tours.sort()
    ends = [t[0] for t in tours]

    dp = [0] * n
    for i in range(n):
        b, a, p = tours[i]
        # latest j with ends[j] < a
        j = bisect_left(ends, a) - 1
        take = p + (dp[j] if j >= 0 else 0)
        skip = dp[i - 1] if i > 0 else 0
        dp[i] = max(take, skip)

    print(dp[n - 1])


if __name__ == "__main__":
    main()
