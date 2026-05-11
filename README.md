# Kompetitives Programmieren

Solutions and tooling for the **Kompetitives Programmieren** master's module at **Ulm University** (Computer Science). Each week brings a fresh set of problems; this repo organises the solutions, sample data, and a few helper scripts for running tests and tracking points.

## Repository structure

```
.
├── wocheNN/                    # one folder per week (woche01, woche02, …)
│   ├── problem-{a..f}.py       # one Python solution per problem
│   ├── data/t{1..6}/           # sample tests, t1 = problem a, t2 = b, …
│   │   ├── N.in                # sample input
│   │   └── N.ans               # expected output
│   └── run_tests.sh            # test runner for that week
├── new_week.sh                 # scaffolds the next wocheNN/ folder
├── info.py                     # points + grade projection
├── points.txt                  # backing store for info.py (one line per week)
├── .github/workflows/tests.yml # CI: runs each week's run_tests.sh on push/PR
└── CLAUDE.md                   # notes for the Claude Code assistant
```

Notes:

- Week 01 still uses `problem_a.py` (underscore). From week 02 onward the convention is `problem-a.py` (hyphen).
- The mapping between problem letter and data folder is by position: `a ↔ t1`, `b ↔ t2`, …, `f ↔ t6`.

## Scripts

### `new_week.sh` — scaffold a new week

```bash
./new_week.sh
```

What it does:

1. Finds the highest existing `wocheNN/` folder and creates the next one (e.g. `woche05` → `woche06`).
2. Creates empty `problem-{a..f}.py` files.
3. Copies `run_tests.sh` over from the previous week.
4. Creates `data/t{1..6}/` directories.
5. Looks for `~/Downloads/samples-{A..F}.zip` and unzips each into the matching `data/tK/` folder. Missing zips are skipped with a warning — handy when a week has fewer than six problems.
6. Appends the new week to the `week:` matrix in `.github/workflows/tests.yml` so CI picks it up automatically (skipped with a warning if the workflow file is missing).

Typical workflow: download the sample zips into `~/Downloads/`, then run the script.

### `wocheNN/run_tests.sh` — run sample tests

Run from inside a week folder:

```bash
cd woche05
./run_tests.sh          # run all problems (a–f)
./run_tests.sh d        # run only problem d
```

For each `*.in` / `*.ans` pair in the matching `data/tK/` folder, it pipes the input into `python3 problem-<letter>.py` and compares the output against the expected answer.

- Whitespace-insensitive comparison (tokens are split and compared).
- Numeric output is matched with `1e-5` relative/absolute tolerance, so floating-point answers don't need manual rounding.
- Output per test is `PASS` or `FAIL` (with expected vs. got for failures), followed by a summary.
- Empty `problem-<letter>.py` files are skipped (treated as "not attempted") so a freshly scaffolded week doesn't fail CI before any solutions are written.
- Exit code is non-zero if any sample failed, so this script is also what runs in CI.

### `info.py` — points and grade projection

```bash
python3 info.py                            # show current points + projected grade
python3 info.py add <got> <total>          # append the next week
python3 info.py add <week> <got> <total>   # add or overwrite a specific week
```

`points.txt` is a plain text file with one line per week: `<week> <got> <total>`. The script prints:

- Points so far and current effort (% of available points achieved).
- Current course percentage (out of 300 total points) and the resulting grade.
- Projected final points and grade assuming the same effort continues.

Grade scale (linear between the anchors, snapped to a valid German grade):

- `< 33 %` → failed
- `33 %`   → 4.0
- `66 %+`  → 1.0

Override the file location with `--file <path>` if you want to track multiple semesters separately.

## Continuous integration

`.github/workflows/tests.yml` runs `run_tests.sh` for each enrolled week on every push and pull request, using a matrix over the `week:` list. New weeks are added automatically by `new_week.sh`; if you ever need to add or remove one by hand, just edit that list.

A week stays green as long as every non-empty solution passes its samples — empty `problem-<letter>.py` files are skipped, so unfinished problems don't break the build.

## Writing solutions

- Python 3, standard library only (matches the judge environment).
- Read input with `sys.stdin.readline` or `sys.stdin.buffer.read().split()` for performance.
- Convert 1-based indices in the input to 0-based internally; convert back when printing.
- Keep the entry point in a `main()` and guard with `if __name__ == "__main__": main()`.
- See `woche03/problem-b.py` for a more involved example (segment tree with lazy propagation).

## Typical week

```bash
./new_week.sh                  # scaffold woche06/ with samples
cd woche06
# … write problem-a.py …
./run_tests.sh a               # verify against samples
# … repeat for b–f …
cd ..
python3 info.py add 18 24      # record this week's grading result
```
