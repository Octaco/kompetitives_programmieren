import sys

input = sys.stdin.readline


def main():
    n, c = map(int, input().split())
    v = list(map(int, input().split()))

    INF = float("inf")
    dp = [INF] * (c + 1)
    parent = [-1] * (c + 1)
    dp[0] = 0

    for i in range(1, c + 1):
        for j in range(n):
            vj = v[j]
            if vj > i:
                break
            if dp[i - vj] + 1 < dp[i]:
                dp[i] = dp[i - vj] + 1
                parent[i] = j

    counts = [0] * n
    cur = c
    while cur > 0:
        j = parent[cur]
        counts[j] += 1
        cur -= v[j]

    print(*counts)


if __name__ == "__main__":
    main()
