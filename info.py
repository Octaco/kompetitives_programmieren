import argparse
from datetime import date, timedelta
from pathlib import Path


DEFAULT_FILE = "points.txt"
TOTAL_COURSE_POINTS = 300
MIN_PERCENT_FOR_PASS = 33
MAX_PERCENT_FOR_BEST = 66


def read_weeks(file_path: Path) -> list[tuple[int, float, float]]:
    if not file_path.exists():
        return []

    weeks = []

    with file_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            week, got, total = line.split()
            weeks.append((int(week), float(got), float(total)))

    return weeks


def add_week(
    file_path: Path, week: int | None, got: float, total: float
) -> tuple[int, bool]:
    weeks = read_weeks(file_path)

    if week is None:
        week = max((w for w, _, _ in weeks), default=0) + 1

    existing_index = next((i for i, (w, _, _) in enumerate(weeks) if w == week), None)

    if existing_index is not None:
        old_got, old_total = weeks[existing_index][1], weeks[existing_index][2]
        answer = (
            input(
                f"Week {week} already exists ({old_got:g} / {old_total:g}). Update? [y/N]: "
            )
            .strip()
            .lower()
        )

        if answer not in ("y", "yes"):
            return week, False

        weeks[existing_index] = (week, got, total)
        with file_path.open("w", encoding="utf-8") as file:
            for w, g, t in weeks:
                file.write(f"{w} {g:g} {t:g}\n")
        return week, True

    with file_path.open("a", encoding="utf-8") as file:
        file.write(f"{week} {got:g} {total:g}\n")
    return week, True


def percentage(got: float, total: float) -> float:
    if total == 0:
        return 0.0

    return got / total * 100


VALID_GRADES = [1.0, 1.3, 1.7, 2.0, 2.3, 2.7, 3.0, 3.3, 3.7, 4.0]


def estimate_grade(percent: float) -> float | None:
    """
    33% -> 4.0
    66% -> 1.0

    Linear interpolation between these values, snapped to the
    nearest valid grade. Below 33% means failed.
    Above 66% stays at 1.0.
    """

    if percent < MIN_PERCENT_FOR_PASS:
        return None

    if percent >= MAX_PERCENT_FOR_BEST:
        return 1.0

    progress = (percent - MIN_PERCENT_FOR_PASS) / (
        MAX_PERCENT_FOR_BEST - MIN_PERCENT_FOR_PASS
    )

    raw_grade = 4.0 - progress * 3.0
    return min(g for g in VALID_GRADES if g >= raw_grade)


def print_grade(label: str, percent: float) -> None:
    grade = estimate_grade(percent)

    if grade is None:
        print(f"{label}: failed")
    else:
        print(f"{label}: {grade:.2f}")


def query(file_path: Path) -> None:
    weeks = read_weeks(file_path)

    if not weeks:
        print("No data yet.")
        return

    total_got = sum(got for _, got, _ in weeks)
    total_possible_so_far = sum(total for _, _, total in weeks)

    current_effort_percent = percentage(total_got, total_possible_so_far)

    current_course_percent = percentage(total_got, TOTAL_COURSE_POINTS)

    projected_points = TOTAL_COURSE_POINTS * current_effort_percent / 100
    projected_course_percent = percentage(projected_points, TOTAL_COURSE_POINTS)

    print(f"File: {file_path}")
    print()

    col_w = max(len(str(w)) for w, _, _ in weeks)
    col_g = max(len(f"{g:g}") for _, g, _ in weeks)
    col_t = max(len(f"{t:g}") for _, _, t in weeks)
    col_w, col_g, col_t = max(col_w, 4), max(col_g, 3), max(col_t, 5)
    sep = f"{'─' * (col_w + 1)}┼{'─' * (col_g + 2)}┼{'─' * (col_t + 2)}┼{'─' * 7}"
    print(f"{'Week':>{col_w}} │ {'Got':>{col_g}} │ {'Total':>{col_t}} │    %")
    print(sep)
    for w, g, t in weeks:
        pct = percentage(g, t)
        print(f"{w:{col_w}g} │ {g:{col_g}g} │ {t:{col_t}g} │ {pct:5.1f}%")
    print(sep)
    print(
        f"{'Sum':>{col_w}} │ {total_got:{col_g}g} │ {total_possible_so_far:{col_t}g} │ {current_effort_percent:5.1f}%"
    )
    print()

    print(f"Current course progress: {total_got:g} / {TOTAL_COURSE_POINTS}")
    print(f"Current course percentage: {current_course_percent:.2f}%")
    print_grade("Grade with current points", current_course_percent)
    print()

    print(f"Projected final points: {projected_points:.1f} / {TOTAL_COURSE_POINTS}")
    print(f"Projected final percentage: {projected_course_percent:.2f}%")
    print_grade("Grade if you continue with current effort", projected_course_percent)

    non_first = [(w, g, t) for w, g, t in weeks if w != 1]
    if len(non_first) >= 2:
        mean_total = sum(t for _, _, t in non_first) / len(non_first)
        mean_earned = sum(g for _, g, _ in non_first) / len(non_first)
        estimated_total_weeks = round(TOTAL_COURSE_POINTS / mean_total)
        remaining = estimated_total_weeks - len(weeks)
        end_date = date.today() + timedelta(weeks=remaining)

        print()
        print(f"Estimated course length: ~{estimated_total_weeks} weeks")
        print(
            f"Weeks remaining: ~{remaining}  (est. end: {end_date.strftime('%Y-%m-%d')})"
        )

        if remaining > 0:
            print()
            print("Grade if you skip future weeks (0 pts for skipped weeks):")
            for skip in range(1, 4):
                if skip >= remaining:
                    break
                pts = total_got + (remaining - skip) * mean_earned
                pct = percentage(pts, TOTAL_COURSE_POINTS)
                grade = estimate_grade(pct)
                grade_str = f"{grade:.1f}" if grade is not None else "failed"
                print(f"  Skip {skip}: {pts:.1f} pts  ({pct:.1f}%)  ->  {grade_str}")


def main() -> None:
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--file",
        default=DEFAULT_FILE,
        help=f"Path to the points file. Default: {DEFAULT_FILE}",
    )

    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("week", type=int, nargs="?", default=None)
    add_parser.add_argument("got", type=float)
    add_parser.add_argument("total", type=float)

    args = parser.parse_args()
    file_path = Path(args.file)

    if args.command == "add":
        week, changed = add_week(file_path, args.week, args.got, args.total)
        if changed:
            print(f"Saved week {week}: {args.got:g} / {args.total:g}")
        else:
            print(f"Week {week} unchanged.")
    else:
        query(file_path)


if __name__ == "__main__":
    main()
