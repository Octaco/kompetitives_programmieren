import sys

input = sys.stdin.readline


def main():
    d, c, m = map(int, input().split())
    car = list(map(int, input().split()))
    bike = list(map(int, input().split()))

    seg = c + 1
    total = 0

    for day in range(d):
        a = car[day * seg : (day + 1) * seg]
        b = bike[day * seg : (day + 1) * seg]

        best = min(sum(a), sum(b))

        pa = [0] * (seg + 1)
        pb = [0] * (seg + 1)
        for i in range(seg):
            pa[i + 1] = pa[i] + a[i]
            pb[i + 1] = pb[i] + b[i]

        for k in range(c):
            t1 = pa[k + 1] + m + (pb[seg] - pb[k + 1])
            t2 = pb[k + 1] + m + (pa[seg] - pa[k + 1])
            if t1 < best:
                best = t1
            if t2 < best:
                best = t2

        total += best

    print(total)


if __name__ == "__main__":
    main()
