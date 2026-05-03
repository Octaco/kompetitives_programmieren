import sys

input = sys.stdin.readline


class SegmentTree:
    def __init__(self, length: int):
        self.length = length
        self.tree = [0] * (4 * self.length)  # max height storage
        self.lazy_set = [None] * (4 * self.length)

    def _apply_set(self, node, value):
        self.tree[node] = value
        self.lazy_set[node] = value

    def _push_down(self, node):
        if self.lazy_set[node] is not None:
            left = 2 * node + 1
            right = 2 * node + 2

            self._apply_set(left, self.lazy_set[node])
            self._apply_set(right, self.lazy_set[node])

            self.lazy_set[node] = None

    def range_max(self, l, r, node=0, start=0, end=None) -> int:
        if end is None:
            end = self.length - 1

        if r < start or end < l:
            return 0

        if l <= start and end <= r:
            return self.tree[node]

        self._push_down(node)

        mid = (start + end) // 2

        left_max = self.range_max(l, r, 2 * node + 1, start, mid)
        right_max = self.range_max(l, r, 2 * node + 2, mid + 1, end)

        return max(left_max, right_max)

    def range_set(self, l, r, value, node=0, start=0, end=None):
        if end is None:
            end = self.length - 1

        if r < start or end < l:
            return

        if l <= start and end <= r:
            self._apply_set(node, value)
            return

        self._push_down(node)

        mid = (start + end) // 2

        self.range_set(l, r, value, 2 * node + 1, start, mid)
        self.range_set(l, r, value, 2 * node + 2, mid + 1, end)

        self.tree[node] = max(
            self.tree[2 * node + 1],
            self.tree[2 * node + 2],
        )


def main():
    n, k = map(int, input().split())

    segment_tree = SegmentTree(n)
    output = []

    for _ in range(k):
        w, h, p = map(int, input().split())

        l = p
        r = p + w - 1

        current_height = segment_tree.range_max(l, r)
        new_height = current_height + h

        segment_tree.range_set(l, r, new_height)

        output.append(str(segment_tree.tree[0]))

    print("\n".join(output))


if __name__ == "__main__":
    main()
