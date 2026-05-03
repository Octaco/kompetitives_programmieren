import sys

input = sys.stdin.buffer.readline


class SegmentTree:
    def __init__(self, euler, depth):
        self.n = len(euler)
        self.euler = euler
        self.depth = depth
        self.tree = [0] * (4 * self.n)
        self._build(0, 0, self.n - 1)

    def _better(self, a, b):
        """Return the node with smaller depth."""
        if self.depth[a] <= self.depth[b]:
            return a
        return b

    def _build(self, node, left, right):
        if left == right:
            self.tree[node] = self.euler[left]
            return

        mid = (left + right) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        self._build(left_child, left, mid)
        self._build(right_child, mid + 1, right)

        self.tree[node] = self._better(
            self.tree[left_child],
            self.tree[right_child],
        )

    def query(self, ql, qr, node=0, left=0, right=None):
        if right is None:
            right = self.n - 1

        # No overlap
        if qr < left or right < ql:
            return None

        # Full overlap
        if ql <= left and right <= qr:
            return self.tree[node]

        mid = (left + right) // 2

        left_result = self.query(ql, qr, 2 * node + 1, left, mid)
        right_result = self.query(ql, qr, 2 * node + 2, mid + 1, right)

        if left_result is None:
            return right_result
        if right_result is None:
            return left_result

        return self._better(left_result, right_result)


def build_euler_tour(children, root=1):
    n = len(children) - 1
    euler = []
    first = [-1] * (n + 1)

    stack = [(root, 0)]

    while stack:
        node, child_idx = stack[-1]

        # First time we enter this node
        if child_idx == 0:
            first[node] = len(euler)
            euler.append(node)

        # Visit next child
        if child_idx < len(children[node]):
            child = children[node][child_idx]
            stack[-1] = (node, child_idx + 1)
            stack.append((child, 0))

        # All children done, return to parent
        else:
            stack.pop()

            if stack:
                parent = stack[-1][0]
                euler.append(parent)

    return euler, first


def main():
    n = int(input())

    children = [[] for _ in range(n + 1)]
    depth = [0] * (n + 1)

    for node in range(2, n + 1):
        parent = int(input())
        children[parent].append(node)
        depth[node] = depth[parent] + 1

    euler, first = build_euler_tour(children)

    segtree = SegmentTree(euler, depth)

    def lca(a, b):
        left = first[a]
        right = first[b]

        if left > right:
            left, right = right, left

        return segtree.query(left, right)

    def distance(a, b):
        ancestor = lca(a, b)
        return depth[a] + depth[b] - 2 * depth[ancestor]

    remaining = list(map(int, sys.stdin.buffer.read().split()))
    visits = remaining[1:]

    answer = 0
    current = 1

    for target in visits:
        answer += distance(current, target)
        current = target

    print(answer)


if __name__ == "__main__":
    main()
