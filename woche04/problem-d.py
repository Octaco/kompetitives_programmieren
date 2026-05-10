import sys

input = sys.stdin.readline

# 12 star positions on the 5x9 grid.
POSITIONS = [
    (0, 4),
    (1, 1),
    (1, 3),
    (1, 5),
    (1, 7),
    (2, 2),
    (2, 6),
    (3, 1),
    (3, 3),
    (3, 5),
    (3, 7),
    (4, 4),
]

# The 6 lines of the hexagram
LINES = [
    [0, 3, 6, 10],
    [0, 2, 5, 7],
    [7, 8, 9, 10],
    [11, 9, 6, 4],
    [11, 8, 5, 1],
    [1, 2, 3, 4],
]

POSITION_LINES: list[list[int]] = [[] for _ in range(12)]
for line_idx, line in enumerate(LINES):
    for pos_idx in line:
        POSITION_LINES[pos_idx].append(line_idx)


def lines_ok_for_pos(pos: int, values: list[int]) -> bool:
    for line_idx in POSITION_LINES[pos]:
        line = LINES[line_idx]
        s = 0
        complete = True
        for p in line:
            if values[p] == 0:
                complete = False
                break
            s += values[p]
        if complete and s != 26:
            return False
    return True


def explore_star(
    pos: int,
    values: list[int],
    used: list[bool],
    found: list,
) -> None:
    if found[0] is not None:
        return

    if pos == 12:
        found[0] = list(values)
        return

    if values[pos] != 0:
        if lines_ok_for_pos(pos, values):
            explore_star(pos + 1, values, used, found)
        return

    for num in range(1, 13):
        if used[num]:
            continue

        values[pos] = num
        used[num] = True

        if lines_ok_for_pos(pos, values):
            explore_star(pos + 1, values, used, found)
            if found[0] is not None:
                return

        values[pos] = 0
        used[num] = False


def main():
    grid = [input().rstrip("\n").ljust(9) for _ in range(5)]

    values = [0] * 12
    used = [False] * 13  # indices 1..12

    for i, (r, c) in enumerate(POSITIONS):
        ch = grid[r][c]
        if ch != "x":
            num = ord(ch) - ord("A") + 1
            values[i] = num
            used[num] = True

    found: list = [None]
    explore_star(0, values, used, found)

    solution = found[0]
    out_grid = [list("." * 9) for _ in range(5)]
    for i, (r, c) in enumerate(POSITIONS):
        out_grid[r][c] = chr(ord("A") + solution[i] - 1)
    print("\n".join("".join(row) for row in out_grid))


if __name__ == "__main__":
    main()
