import sys

input = sys.stdin.readline


def longest_strictly_decreasing(values: list[int]) -> int:
    tails: list[int] = []

    for key in values:
        lo, hi = 0, len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] > key:
                lo = mid + 1
            else:
                hi = mid

        if lo == len(tails):
            tails.append(key)
        else:
            tails[lo] = key

    return len(tails)


def main():

    n, k = map(int, input().split())

    cards: list[tuple[int, int]] = []

    for _ in range(n):
        x, y = map(int, input().split())
        if x > y:
            x, y = y, x
        cards.append((x, y))

    # Sort by width asc, ties by height asc, then find longest strictly
    # decreasing subsequence of heights.
    cards.sort(key=lambda c: (c[0], c[1]))
    heights = [c[1] for c in cards]

    min_piles = longest_strictly_decreasing(heights)

    if min_piles <= k:
        print("possible")
    else:
        print("impossible")


if __name__ == "__main__":
    main()
