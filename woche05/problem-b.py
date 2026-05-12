import sys

input = sys.stdin.readline


def main():

    length, num_lights, radius = map(int, input().split())

    lights = []

    positions = map(int, input().split())

    for pos in positions:
        lights.append((pos - radius, pos + radius))

    lights.sort(key=lambda x: x[0])

    i, n, covered, count = 0, num_lights, 0, 0

    while covered < length:
        best = covered

        while i < n and lights[i][0] <= covered:
            best = max(best, lights[i][1])
            i += 1

        if best == covered:  # no new best found
            break

        covered = best
        count += 1

    if covered >= length:
        print(count)
    else:
        print("impossible")


if __name__ == "__main__":
    main()
