import sys

input = sys.stdin.buffer.readline


def main():
    n = int(input())

    LOG = (n + 1).bit_length()

    up = [[0] * (n + 1) for _ in range(LOG)]
    depth = [0] * (n + 1)

    up[0][1] = 1

    for node in range(2, n + 1):
        parent = int(input())
        up[0][node] = parent
        depth[node] = depth[parent] + 1

    for k in range(1, LOG):
        for node in range(1, n + 1):
            up[k][node] = up[k - 1][up[k - 1][node]]

    def lca(a, b):
        if depth[a] < depth[b]:
            a, b = b, a

        diff = depth[a] - depth[b]

        bit = 0
        while diff:
            if diff & 1:
                a = up[bit][a]
            diff >>= 1
            bit += 1

        if a == b:
            return a

        for k in range(LOG - 1, -1, -1):
            if up[k][a] != up[k][b]:
                a = up[k][a]
                b = up[k][b]

        return up[0][a]

    def dist(a, b):
        c = lca(a, b)
        return depth[a] + depth[b] - 2 * depth[c]

    data = list(map(int, input().split()))
    v = data[0]
    visits = data[1:]

    answer = 0
    current = 1

    for target in visits:
        answer += dist(current, target)
        current = target

    print(answer)


if __name__ == "__main__":
    main()
