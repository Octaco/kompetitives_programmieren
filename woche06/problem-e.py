import sys


def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    n = int(next(it))

    districts = []
    P = 0
    for _ in range(n):
        p = int(next(it))
        c = int(next(it))
        districts.append((p, c))
        P += p

    T = (P + 1) // 2  # strict majority threshold (P is guaranteed odd)

    K = n + 1  # encode (cost, count) as cost * K + count
    INF = 1 << 62
    dp = [INF] * (P + 1)
    dp[0] = 0

    for p, c in districts:
        add = c * K + 1
        for j in range(P, p - 1, -1):
            v = dp[j - p] + add
            if v < dp[j]:
                dp[j] = v

    best = min(dp[T:])
    print(best // K, best % K)


if __name__ == "__main__":
    main()
