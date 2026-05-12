import sys


def solve(hotel_data, n_participants: int, n_hotels: int, n_weekends: int, budget: int):

    min_price = float("inf")
    for idx in range(0, n_hotels):
        price = int(hotel_data[idx * 2])
        free_beds_per_weekend = hotel_data[idx * 2 + 1]

        if price < min_price:
            free_beds_per_weekend = [
                int(free_beds) for free_beds in free_beds_per_weekend.split()
            ]
            for free_beds in free_beds_per_weekend:
                if free_beds >= n_participants:
                    total_price = n_participants * price
                    if total_price <= budget:
                        min_price = price

    if min_price == float("inf"):
        return "stay home"

    return n_participants * min_price


def main():

    data = sys.stdin.read().splitlines()

    first_line_data = [int(datum) for datum in data[0].split()]

    n_participants = first_line_data[0]  # 0 - 200
    budget = first_line_data[1]  # 1 - 5e10
    n_hotels = first_line_data[2]  # 1 - 18
    n_weekends = first_line_data[3]  # 1 - 13

    print(solve(data[1:], n_participants, n_hotels, n_weekends, budget))


if __name__ == "__main__":
    main()
