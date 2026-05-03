import sys

input = sys.stdin.readline


class SegmentTree:
    def __init__(self, length: int):
        self.length = length
        self.tree = [0] * (4 * self.length)  # sum storage
        self.lazy_clear = [False] * (4 * self.length)

    def _apply_clear(self, node):
        self.tree[node] = 0
        self.lazy_clear[node] = True

    def _push_down(self, node):
        if self.lazy_clear[node]:
            left = 2 * node + 1
            right = 2 * node + 2

            self._apply_clear(left)
            self._apply_clear(right)

            self.lazy_clear[node] = False

    def add(self, idx, value, node=0, start=0, end=None):
        if end is None:
            end = self.length - 1

        if start == end:
            self.tree[node] = max(0, self.tree[node] + value)
            self.lazy_clear[node] = False
            return
        self._push_down(node)

        mid = (start + end) // 2

        if idx <= mid:
            self.add(idx, value, 2 * node + 1, start, mid)
        else:
            self.add(idx, value, 2 * node + 2, mid + 1, end)

        self.tree[node] = self.tree[2 * node + 1] + self.tree[2 * node + 2]

    def range_sum(self, l, r, node=0, start=0, end=None) -> int:
        if end is None:
            end = self.length - 1

        if r < start or end < l:
            return 0

        if l <= start and end <= r:
            return self.tree[node]

        self._push_down(node)

        mid = (start + end) // 2

        sum = self.range_sum(l, r, 2 * node + 1, start, mid) + self.range_sum(
            l, r, 2 * node + 2, mid + 1, end
        )

        return sum

    def range_clear(self, l, r, node=0, start=0, end=None):
        if end is None:
            end = self.length - 1
        if r < start or end < l:
            return

        if l <= start and end <= r:
            self._apply_clear(node)
            return

        self._push_down(node)

        mid = (start + end) // 2

        self.range_clear(l, r, 2 * node + 1, start, mid)
        self.range_clear(l, r, 2 * node + 2, mid + 1, end)

        self.tree[node] = self.tree[2 * node + 1] + self.tree[2 * node + 2]


def main():
    debug = False

    n, k = map(int, input().split())
    segment_tree = SegmentTree(n)

    if debug:
        print(f"n: {n}, k: {k}")
    total = 0
    for _ in range(k):
        line = input().split()

        if line[0] == "s":
            idx = int(line[1]) - 1
            segment_tree.add(idx, 1)
        elif line[0] == "d":
            idx = int(line[1]) - 1
            segment_tree.add(idx, -1)
        else:
            l, r = int(line[1]) - 1, int(line[2]) - 1
            total += segment_tree.range_sum(l, r)
            segment_tree.range_clear(l, r)

    print(total)


if __name__ == "__main__":
    main()
