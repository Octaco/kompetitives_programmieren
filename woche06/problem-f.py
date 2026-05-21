import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    p = list(map(int, data[1 : 1 + n]))
    c = list(map(int, data[1 + n : 1 + 2 * n]))

    P = [0] * (n + 1)
    for i in range(n):
        P[i + 1] = P[i] + p[i]

    # dp[i] = min cost to serve villages 0..i with a tower at i,
    # where every village 0..i is served by some chosen tower at index <= i.
    # Initial: tower at i is the only tower so far -> all of 0..i-1 reach to it.
    dp = [c[i] + i * p[i] - P[i] for i in range(n)]

    # Transition: previous tower at j < i, in-between villages split by midpoint.
    # For fixed j, the split index k* (largest k with 2*p_k <= p_j + p_i) is
    # non-decreasing in i, so we sweep with a two-pointer.
    for j in range(n - 1):
        pj = p[j]
        dpj = dp[j]
        Pj1 = P[j + 1]
        cj_dp = dpj  # local
        k_ptr = j
        for i in range(j + 1, n):
            pi = p[i]
            threshold = pj + pi
            kp = k_ptr
            while kp + 1 < i and p[kp + 1] * 2 <= threshold:
                kp += 1
            k_ptr = kp
            sum1 = (P[kp + 1] - Pj1) - pj * (kp - j)
            sum2 = pi * (i - 1 - kp) - (P[i] - P[kp + 1])
            cand = cj_dp + c[i] + sum1 + sum2
            if cand < dp[i]:
                dp[i] = cand

    # Final: tower at i is the rightmost; villages i+1..n-1 served by it.
    Pn = P[n]
    ans = min(dp[i] + (Pn - P[i + 1]) - p[i] * (n - 1 - i) for i in range(n))
    print(ans)


if __name__ == "__main__":
    main()
