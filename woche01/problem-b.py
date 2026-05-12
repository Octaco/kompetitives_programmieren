import sys


def calcBestTeam(runners: list):
    # runners is a list of (name, a, b)

    # Find the best runner for leg 1:
    # Try each runner as the leg 1 runner, then pick the 3 fastest b-times from the rest
    best_time = float("inf")
    best_team = (runners[0], [])

    for i, (name, a, b) in enumerate(runners):
        # this runner runs leg 1
        rest = runners[:i] + runners[i + 1 :]

        # pick 3 fastest by b-time from the remaining runners
        top3 = sorted(rest, key=lambda r: r[2])[:3]

        total_time = a + sum(r[2] for r in top3)

        if total_time < best_time:
            best_time = total_time
            # sort the 3 relay runners by b-time for output order (legs 2,3,4)
            best_team = (name, a, b), top3

    return best_time, best_team


def main():
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    runners = []
    for i in range(1, n + 1):
        parts = lines[i].split()
        name = parts[0]
        a = float(parts[1])
        b = float(parts[2])
        runners.append((name, a, b))

    best_time, best_team = calcBestTeam(runners)

    leg1, rest = best_team
    print(f"{best_time:.9g}")
    print(leg1[0])
    for r in rest:
        print(r[0])


if __name__ == "__main__":
    main()
