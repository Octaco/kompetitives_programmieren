from collections import defaultdict
import sys
from typing import Iterator

NEIGHBORS = [(0, -1), (-1, 0), (-1, 1), (0, 1), (1, 0), (1, -1)]
COLOURS: tuple[int, ...] = (1, 2, 3, 4, 5)


def add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return a[0] + b[0], a[1] + b[1]


def colour_tile(
    tiles: dict[tuple[int, int], int],
    colour_counts: dict[int, int],
    pos: tuple[int, int],
) -> int:

    used_colours = set()
    for step in NEIGHBORS:
        neighbor = add(pos, step)
        if neighbor in tiles:
            used_colours.add(tiles[neighbor])

    available_colours = (colour for colour in COLOURS if colour not in used_colours)
    return min(available_colours, key=colour_counts.__getitem__)

    # colour_counts_found = []
    # for step in NEIGHBORS:
    #     neighbor = add(pos, step)
    #
    #     if neighbor in tiles:
    #         colour_counts_found.append(tiles[neighbor])
    #
    # available_colour_counts = set(COLOURS) - set(colour_counts_found)
    #
    # return min(available_colour_counts, key=lambda x: colour_counts[x])


def hex_ring(radius: int) -> Iterator[tuple[int, int]]:
    """
    Yield the ring with given radius.
    """
    if radius < 1:
        return

    # First tile of this ring
    pos = (radius, -1)
    yield pos

    walks: tuple[tuple[tuple[int, int], int], ...] = (
        ((0, -1), radius - 1),
        ((-1, 0), radius),
        ((-1, 1), radius),
        ((0, 1), radius),
        ((1, 0), radius),
        ((1, -1), radius),
    )

    for direction, steps in walks:
        for _ in range(steps):
            pos = add(pos, direction)
            yield pos


def spiral_order(num_rings: int) -> Iterator[tuple[int, int]]:
    """
    Yield axial coordinates in spiral order.
    """
    if num_rings < 1:
        raise ValueError("num_rings must be >= 1")

    yield (0, 0)

    for radius in range(1, num_rings):
        yield from hex_ring(radius)


def main() -> None:

    n = int(sys.stdin.readline())

    tiles: dict[tuple[int, int], int] = {}
    colour_counts: dict[int, int] = defaultdict(int)

    for i, pos in enumerate(spiral_order(n)):
        if pos in tiles:
            raise RuntimeError(f"Error in tile {i} Spiral hit tile {pos} twice!")

        colour = colour_tile(tiles, colour_counts, pos)
        tiles[pos] = colour
        colour_counts[colour] += 1
        # print(f"tile {pos} has colour {colour}")
        if i + 1 == n:
            print(colour)
            return


if __name__ == "__main__":
    main()
