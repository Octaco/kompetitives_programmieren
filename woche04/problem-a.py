import sys

input = sys.stdin.readline


def explore_path(
    adj: list[list[int]],
    current_city: int,
    visited: set[int] = set(),
    current_distance=0,
    max_distance=sys.maxsize,
):

    visited.

    min = sys.maxsize
    idx = -1
    for i in range(len(adj)):
        if adj[current_city][i] < min:
            min = adj[current_city][i]
            idx = i


def main():

    num_citys = int(input())
    adjacency_matrix: list[list[int]] = []

    for i in range(num_citys):
        distances = [int(x) for x in input().split()]
        adjacency_matrix.append(distances)

    best_min = sys.maxsize

    available_citys = set(list(range(1, num_citys)))

    for i in range(num_citys):
        visited = []
        distance = 0

        next_city = find_next_city(adjacency_matrix, i, visited, distance)


if __name__ == "__main__":
    main()
