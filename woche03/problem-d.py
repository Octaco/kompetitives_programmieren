import sys

input = sys.stdin.readline


class FenwickTree:
    def __init__(self, size: int):
        self.size = size
        self.tree = [0] * (size + 1)

    def add(self, idx: int, value: int):
        while idx <= self.size:
            self.tree[idx] += value
            idx += idx & -idx

    def prefix_sum(self, idx: int) -> int:
        result = 0
        while idx > 0:
            result += self.tree[idx]
            idx -= idx & -idx
        return result


def main():
    n, m = map(int, input().split())
    requests = list(map(int, input().split()))

    size = n + m
    tree = FenwickTree(size)

    position = [0] * (n + 1)

    # Initial positions:
    # movie 1 is at m+1, movie 2 at m+2, ..., movie n at m+n
    for movie in range(1, n + 1):
        pos = m + movie
        position[movie] = pos
        tree.add(pos, 1)

    next_top = m
    answers = []

    for movie in requests:
        old_pos = position[movie]

        # Count occupied positions above this movie
        above = tree.prefix_sum(old_pos - 1)
        answers.append(str(above))

        # Remove movie from old position
        tree.add(old_pos, -1)

        # Move movie to new top position
        position[movie] = next_top
        tree.add(next_top, 1)

        next_top -= 1

    print(" ".join(answers))


if __name__ == "__main__":
    main()
