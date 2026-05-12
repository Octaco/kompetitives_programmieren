import sys

input = sys.stdin.readline


def choose_best(
    items: list[tuple[str, int, int]],
    # max_time: int,
):

    best = ("", 0, 0)

    for item in items:
        if item[1] > best[1]:
            best = item
        elif item[1] == best[1] and item[2] > best[2]:
            best = item

    return best


def main():

    n, m = map(int, input().split())

    items = []

    for _ in range(n):
        item, fun_per_min, time = input().split()

        items.append((item, int(fun_per_min), int(time)))

    items.sort(key=lambda x: (-x[1], -x[2]))
    total_fun = 0
    total_time = m * 60

    for _, funs_per_min, time in items:
        if time <= 0:
            break
        used = min(time, total_time)
        total_fun += used * funs_per_min
        total_time -= used

    print(total_fun)


if __name__ == "__main__":
    main()
