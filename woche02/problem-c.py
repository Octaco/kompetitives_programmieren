import sys
import math


def get_max_persons_per_box(
    populations: list[int], available__boxes: int, lower: int, upper: int
):

    if lower >= upper:
        return lower
    candidate = (lower + upper) // 2

    min_boxes = []  # per city
    for population in populations:
        min_boxes.append(math.ceil(population / candidate))

    summed_boxes = sum(min_boxes)

    if summed_boxes <= available__boxes:
        return get_max_persons_per_box(populations, available__boxes, lower, candidate)
    elif summed_boxes > available__boxes:
        return get_max_persons_per_box(
            populations, available__boxes, candidate + 1, upper
        )


def main():
    debug = 0
    data = sys.stdin.readlines()

    # info = [num for num in data[0].strip().split()]
    n_cities, n_boxes = map(int, data[0].strip().split())

    if debug:
        print(f"# cities: {n_cities}, #boxes: {n_boxes}")

    populations_per_city = []
    for i in range(1, n_cities + 1):
        populations_per_city.append(int(data[i].strip()))

    if debug:
        print(f"# cities: {n_cities}, #boxes: {n_boxes}")
        print("populations:")
        print(populations_per_city)

    max_per_box = get_max_persons_per_box(
        populations_per_city, n_boxes, 1, max(populations_per_city)
    )
    print(max_per_box)


if __name__ == "__main__":
    main()
