import sys
import math


def search(
    positions: list[tuple[float, float]], lower, upper, depth=100
) -> tuple[float, float]:

    candidate = (lower + upper) / 2
    possible_meet_positions = []

    is_feasable = True
    for x, y in positions:
        if candidate < abs(y):
            is_feasable = False
            break
        pos1 = x - math.sqrt(candidate**2 - y**2)
        pos2 = x + math.sqrt(candidate**2 - y**2)

        possible_meet_positions.append((pos1, pos2))

    if not is_feasable:
        if depth == 0:
            for x, y in positions:
                pos1 = x - math.sqrt(upper**2 - y**2)
                pos2 = x + math.sqrt(upper**2 - y**2)
                possible_meet_positions.append((pos1, pos2))
            max_x = max(pos[0] for pos in possible_meet_positions)
            return upper, max_x
        return search(positions, candidate, upper, depth - 1)

    max_x = max(pos[0] for pos in possible_meet_positions)
    min_y = min(pos[1] for pos in possible_meet_positions)

    if depth == 0:
        return candidate, max_x
    if max_x <= min_y:
        return search(positions, lower, candidate, depth - 1)
    else:
        return search(positions, candidate, upper, depth - 1)


def main():
    debug = 0

    data = sys.stdin.readlines()

    n_houses = int(data[0].strip())

    house_positions: list[tuple[float, float]] = []
    for i in range(1, n_houses + 1):
        x, y = map(float, data[i].strip().split())
        house_positions.append((x, y))

    if debug:
        print(f"n_houses: {n_houses}. \n {house_positions}")

    lower = 0
    upper = 500000
    t, y = search(house_positions, lower, upper)

    print(f"{y:.6f} {t:.6f}")


if __name__ == "__main__":
    main()
