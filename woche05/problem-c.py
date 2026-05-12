import sys

input = sys.stdin.readline


def main():
    n = int(input())

    nap_events = []

    for _ in range(n):
        day, start_time, duration = input().split()

        day, duration = int(day), int(duration)
        hours, minutes = start_time.split(":")
        hours, minutes = int(hours), int(minutes)

        start = (day - 1) * 24 * 60 + hours * 60 + minutes
        end = start + duration

        nap_events.append((start, +1))
        nap_events.append((end, -1))

    nap_events.sort(key=lambda e: (e[0], e[1]))

    current_rooms = 0
    max_rooms = 0

    for time, delta in nap_events:
        current_rooms += delta
        max_rooms = max(max_rooms, current_rooms)

    print(max_rooms * 500)


if __name__ == "__main__":
    main()
