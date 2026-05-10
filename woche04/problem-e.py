import sys

input = sys.stdin.readline


def explore_carpets(
    grid: list[list[int]],
    W: int,
    H: int,
    carpets: list[tuple[int, int]],
    used: list[bool],
    start: int,
) -> bool:
    # Find topmost-leftmost uncovered cell, scanning from start.
    target = -1
    for idx in range(start, W * H):
        y, x = divmod(idx, W)
        if grid[y][x] == 0:
            target = idx
            break

    if target == -1:
        return True

    target_y, target_x = divmod(target, W)

    for i in range(len(carpets)):
        if used[i]:
            continue

        w, h = carpets[i]
        orientations = [(w, h), (h, w)] if w != h else [(w, h)]

        for cw, ch in orientations:
            if target_x + cw > W or target_y + ch > H:
                continue

            # The carpet must have its top-left at target (anywhere else
            # would leave the cell at target empty or cover something earlier).
            fits = True
            for dy in range(ch):
                row = grid[target_y + dy]
                for dx in range(cw):
                    if row[target_x + dx] != 0:
                        fits = False
                        break
                if not fits:
                    break

            if not fits:
                continue

            mark = i + 1
            for dy in range(ch):
                row = grid[target_y + dy]
                for dx in range(cw):
                    row[target_x + dx] = mark
            used[i] = True

            if explore_carpets(grid, W, H, carpets, used, target + 1):
                return True

            for dy in range(ch):
                row = grid[target_y + dy]
                for dx in range(cw):
                    row[target_x + dx] = 0
            used[i] = False

    return False


def main():
    W, H = map(int, input().split())
    c = int(input())

    carpets: list[tuple[int, int]] = []
    for _ in range(c):
        a, w, h = map(int, input().split())
        for _ in range(a):
            carpets.append((w, h))

    grid = [[0] * W for _ in range(H)]
    used = [False] * len(carpets)

    print("yes" if explore_carpets(grid, W, H, carpets, used, 0) else "no")


if __name__ == "__main__":
    main()
