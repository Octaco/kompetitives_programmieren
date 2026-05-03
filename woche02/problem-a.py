import sys
import math


def lcm(a: int, b: int):
    return a // math.gcd(a, b) * b


def lcm_list(nums: list[int]):
    result = 1

    for x in nums:
        result = lcm(x, result)

    return result


def all_subset_sums(frind_takes, n) -> list[int]:
    sums = []

    for mask in range(1 << n):
        sum = 0

        for i in range(n):
            if mask & (1 << i):
                sum += frind_takes[i]

        if sum > 0:
            sums.append(sum + 1)

    return sums


def main():

    data = sys.stdin.readlines()
    # data = "2\n3 5"

    n_friends = int(data[0].strip())
    frind_takes = [int(amount) for amount in data[1].strip().split()]

    relevant_numbers = all_subset_sums(frind_takes, n_friends)
    # print(relevant_numbers)
    print(lcm_list(relevant_numbers))


if __name__ == "__main__":
    main()
