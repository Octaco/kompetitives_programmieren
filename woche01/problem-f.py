import sys


class Leaf:
    def __init__(self, weight: int):
        self.weight = weight


class Node:
    def __init__(self, left, right):
        self.left = left
        self.right = right


def print_tree(node, indent=0):
    space = "  " * indent

    if isinstance(node, Leaf):
        print(f"{space}Leaf({node.weight})")
    elif isinstance(node, Node):
        print(f"{space}Node")
        print_tree(node.left, indent + 1)
        print_tree(node.right, indent + 1)


def parse_expr(s: str, i: int = 0):
    """
    Returns: (tree, next_index)
    """
    if s[i].isdigit():
        j = i
        while j < len(s) and s[j].isdigit():
            j += 1
        return Leaf(int(s[i:j])), j
    else:
        assert s[i] == "["
        left, i = parse_expr(s, i + 1)
        assert s[i] == ","
        right, i = parse_expr(s, i + 1)
        assert s[i] == "]"

        return Node(left, right), i + 1


def solve(node):
    """
    Returns:
        keep: dict[total_weight, min_changes]
        leaves: int
    """

    if isinstance(node, Leaf):
        keep = {node.weight: 0}
        leaves = 1
        return keep, leaves

    left_keep, left_leaves = solve(node.left)
    right_keep, right_leaves = solve(node.right)

    leaves = left_leaves + right_leaves

    new_keep = {}
    candidates = set(left_keep) | set(right_keep)

    for x in candidates:
        left_cost = left_keep.get(x, left_leaves)
        right_cost = right_keep.get(x, right_leaves)

        cost = left_cost + right_cost
        total = 2 * x

        if cost < leaves:
            if total not in new_keep:
                new_keep[total] = cost
            else:
                new_keep[total] = min(new_keep[total], cost)

    return new_keep, leaves


def main():
    s = sys.stdin.readline().strip()
    # s = "[[3,7],6]"

    root, pos = parse_expr(s)

    assert pos == len(s)
    # print_tree(root)

    keep, _ = solve(root)

    answer = min(keep.values())

    print(answer)


if __name__ == "__main__":
    main()
