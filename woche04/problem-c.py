import sys


def explore_clique(
    player: int,
    n: int,
    adj: list[int],
    current_clique: list[int],
    current_mask: int,
    best: list,
) -> None:
    if player == n:
        if len(current_clique) > best[0]:
            best[0] = len(current_clique)
            best[1] = list(current_clique)
        return

    # Pruning: even adding all remaining players can't beat best.
    if len(current_clique) + (n - player) <= best[0]:
        return

    # Option 1: include this player, if connected to everyone already in clique.
    if (current_mask & adj[player]) == current_mask:
        current_clique.append(player)
        explore_clique(
            player + 1,
            n,
            adj,
            current_clique,
            current_mask | (1 << player),
            best,
        )
        current_clique.pop()

    # Option 2: skip this player.
    explore_clique(
        player + 1,
        n,
        adj,
        current_clique,
        current_mask,
        best,
    )


def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    n = int(data[idx])
    idx += 1
    m = int(data[idx])
    idx += 1

    adj = [0] * n
    for _ in range(m):
        a = int(data[idx]) - 1
        idx += 1
        b = int(data[idx]) - 1
        idx += 1
        adj[a] |= 1 << b
        adj[b] |= 1 << a

    best = [0, []]  # [size, list of player indices]

    explore_clique(0, n, adj, [], 0, best)

    print(best[0])
    if best[0] > 0:
        print(" ".join(str(p + 1) for p in best[1]))


if __name__ == "__main__":
    main()
