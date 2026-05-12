import sys

input = sys.stdin.readline


LETTER_TO_INDEX = {
    "A": 0,
    "C": 1,
    "T": 2,
    "G": 3,
}


def main():

    n, m = map(int, input().split())

    human = []
    dolphin = []

    for _ in range(n):
        human.append(input().strip())

    for _ in range(m):
        dolphin.append(input().strip())

    length = len(human[0])

    score_counts = [[0] * 4 for _ in range(4)]  # (A, C, T, G)

    for pos in range(length):
        human_count = [0] * 4
        dolphin_count = [0] * 4

        for dna in human:
            human_count[LETTER_TO_INDEX[dna[pos]]] += 1

        print(human_count)

        for dna in dolphin:
            dolphin_count[LETTER_TO_INDEX[dna[pos]]] += 1

        for x in range(4):
            for y in range(4):
                score_counts[x][y] += human_count[x] * dolphin_count[y]

    for line in score_counts:
        print(line)

    variables = []

    # diagonal entrys: allowed values: 1..10
    for x in range(4):
        objective_coeff = score_counts[x][x]
        sum_coeff = 1
        allowed_values = range(1, 11)

        variables.append((objective_coeff, sum_coeff, allowed_values))

    # off-diagonals
    for x in range(4):
        for y in range(x + 1, 4):
            objective_coeff = score_counts[x][y] + score_counts[y][x]
            sum_coeff = 2
            allowed_values = range(-10, 11)

            variables.append((objective_coeff, sum_coeff, allowed_values))

    # dp[sum_of_matrix_elements] = best achivable score
    dp = {0: 0}

    for objective_coeff, sum_coeff, allowed_values in variables:
        next_dp = {}

        for current_sum, current_score in dp.items():
            for value in allowed_values:
                new_sum = current_sum + sum_coeff * value
                new_score = current_score + objective_coeff * value

                if new_sum not in next_dp or new_score > next_dp[new_sum]:
                    next_dp[new_sum] = new_score

        dp = next_dp

    print(dp[0])


if __name__ == "__main__":
    main()
