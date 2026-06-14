import sys


def main() -> None:
    sys.setrecursionlimit(300000)
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    m = int(data[idx])
    idx += 1

    adj: list[list[int]] = [[] for _ in range(n)]
    for _ in range(m):
        a = int(data[idx]) - 1
        idx += 1
        b = int(data[idx]) - 1
        idx += 1
        adj[a].append(b)
        adj[b].append(a)

    num = [-1] * n
    low = [0] * n
    curnum = 0
    bridges: list[tuple[int, int]] = []

    def find_bridges(u: int, p: int) -> None:
        nonlocal curnum
        low[u] = num[u] = curnum
        curnum += 1
        for j in adj[u]:
            if j != p:
                if num[j] == -1:
                    find_bridges(j, u)
                    low[u] = min(low[u], low[j])
                else:
                    low[u] = min(low[u], num[j])
                if low[j] > num[u]:
                    bridges.append((u, j))

    for i in range(n):
        if num[i] == -1:
            find_bridges(i, -1)

    print("Yes" if bridges else "No")


if __name__ == "__main__":
    main()
