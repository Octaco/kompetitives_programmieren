import sys

input = sys.stdin.readline


best = sys.maxsize
best_path = []


def explore_path(
    adj: list[list[int]],
    start: int,
    current_city: int,
    visited: set[int],
    current_distance,
    path: list[int],
):
    global best, best_path

    if len(visited) == len(adj):
        return_dist = adj[current_city][start]
        total = current_distance + return_dist

        if total < best:
            best = total
            best_path = path[:]

        return

    for next_city in range(len(adj)):
        if next_city in visited:
            continue

        dist = adj[current_city][next_city]

        if current_distance + dist >= best:
            continue

        visited.add(next_city)
        path.append(next_city)

        explore_path(adj, start, next_city, visited, current_distance + dist, path)

        visited.remove(next_city)
        path.pop()

    return


def main():

    num_citys = int(input())
    adjacency_matrix: list[list[int]] = []

    for i in range(num_citys):
        distances = [int(x) for x in input().split()]
        adjacency_matrix.append(distances)

    start = 0
    visited = {start}

    explore_path(adjacency_matrix, start, start, visited, 0, [start])

    print(" ".join(str(x + 1) for x in best_path))


if __name__ == "__main__":
    main()
