import sys

input = sys.stdin.readline


def explore_lineups(
    possible_positions: list[str],
    player: int,
    assigned_positions: list[str],
    num_goalkeepers: int,
) -> int:
    if num_goalkeepers > 1:
        return 0

    if player == 11:
        return 1 if num_goalkeepers == 1 else 0

    total = 0
    shirt_number = player + 1

    for position in possible_positions[player]:
        if position == "G" and num_goalkeepers == 1:
            continue

        conflicting_shirt_number = 13 - shirt_number

        if 1 <= conflicting_shirt_number <= 11:
            conflicting_index = conflicting_shirt_number - 1

            if (
                conflicting_index < player
                and assigned_positions[conflicting_index] == position
            ):
                continue

        assigned_positions[player] = position

        total += explore_lineups(
            possible_positions,
            player + 1,
            assigned_positions,
            num_goalkeepers + (1 if position == "G" else 0),
        )

        assigned_positions[player] = ""

    return total


def main():
    possible_positions: list[str] = []

    for _ in range(11):
        possible_positions.append(input().strip())

    assigned_positions = [""] * 11

    count = explore_lineups(
        possible_positions,
        0,
        assigned_positions,
        0,
    )

    print(count)


if __name__ == "__main__":
    main()
