import sys

input = sys.stdin.readline


def main():
    n, k = map(int, input().split())

    # BIT (1-indexed)
    tree = [0] * (n + 1)

    def update(i, value):
        while i <= n:
            tree[i] += value
            i += i & (-i)

    def prefix_sum(i):
        sum = 0
        while i > 0:
            sum += tree[i]
            i -= i & (-i)
        return sum

    out = []
    for _ in range(k):
        line = input().split()
        if line[0] == "q":
            a = int(line[1])
            out.append(prefix_sum(a))
        else:  # 'i'
            l, r, v = int(line[1]), int(line[2]), int(line[3])
            update(l, v)
            update(r + 1, -v)

    print("\n".join(map(str, out)))


main()
