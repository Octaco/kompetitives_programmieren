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
    edges: list[tuple[int, int]] = []
    for _ in range(m):
        a = int(data[idx]) - 1
        idx += 1
        b = int(data[idx]) - 1
        idx += 1
        adj[a].append(b)
        edges.append((a, b))

    low = [-1] * n
    num = [-1] * n
    comp = [-1] * n
    st: list[int] = []
    ccomp = 0
    curnum = 0

    def scc(u: int) -> None:
        nonlocal ccomp, curnum
        st.append(u)
        low[u] = num[u] = curnum
        curnum += 1
        for i in adj[u]:
            if num[i] == -1:
                scc(i)
                low[u] = min(low[u], low[i])
            elif comp[i] == -1:
                low[u] = min(low[u], num[i])
        if num[u] == low[u]:
            while True:
                cur = st.pop()
                comp[cur] = ccomp
                if cur == u:
                    break
            ccomp += 1

    for i in range(n):
        if num[i] == -1:
            scc(i)

    has_incoming = [False] * ccomp
    for a, b in edges:
        if comp[a] != comp[b]:
            has_incoming[comp[b]] = True

    ans = sum(1 for c in range(ccomp) if not has_incoming[c])
    print(ans)


if __name__ == "__main__":
    main()
