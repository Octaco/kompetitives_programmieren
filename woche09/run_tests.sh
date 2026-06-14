#!/bin/bash

overall_failed=0

if command -v timeout >/dev/null 2>&1; then
	TIMEOUT_CMD=(timeout 10)
elif command -v gtimeout >/dev/null 2>&1; then
	TIMEOUT_CMD=(gtimeout 10)
else
	TIMEOUT_CMD=()
	echo "Note: 'timeout' not available, running without time limit." >&2
fi

compare() {
	GOT="$1" EXPECTED="$2" python3 - <<'PYEOF'
import os
got = os.environ["GOT"].split()
exp = os.environ["EXPECTED"].split()
if len(got) != len(exp):
    print("no")
else:
    try:
        ok = all(
            abs(float(a) - float(b)) <= max(1e-5, 1e-5 * abs(float(b)))
            for a, b in zip(got, exp)
        )
        print("yes" if ok else "no")
    except ValueError:
        print("yes" if got == exp else "no")
PYEOF
}

run_for_letter() {
	local letter="$1"
	local index
	index=$(printf '%d' "'$letter")
	index=$((index - 96))
	local test_dir="data/t${index}"
	local solution="problem-${letter}.py"

	if [ ! -d "$test_dir" ]; then
		echo "Test directory $test_dir not found"
		return 0
	fi

	if [ ! -f "$solution" ]; then
		echo "Solution file $solution not found"
		return 0
	fi

	if [ ! -s "$solution" ]; then
		echo "=== Problem $letter === (skipped: empty solution)"
		echo ""
		return 0
	fi

	echo "=== Problem $letter ==="

	local passed=0
	local failed=0
	local total=0

	for input_file in "$test_dir"/*.in; do
		local ans_file="${input_file%.in}.ans"
		if [ ! -f "$ans_file" ]; then
			continue
		fi

		total=$((total + 1))
		local test_name
		test_name=$(basename "$input_file" .in)

		local stderr_file
		stderr_file=$(mktemp)
		local got expected exit_code match
		got=$("${TIMEOUT_CMD[@]}" python3 "$solution" <"$input_file" 2>"$stderr_file")
		exit_code=$?
		local stderr_content
		stderr_content=$(cat "$stderr_file")
		rm -f "$stderr_file"
		expected=$(cat "$ans_file")

		if [ "$exit_code" -eq 124 ]; then
			match="timeout"
		elif [ "$exit_code" -ne 0 ]; then
			match="error"
		else
			match=$(compare "$got" "$expected")
		fi

		if [ "$match" = "yes" ]; then
			echo "Test $test_name: PASS"
			passed=$((passed + 1))
		else
			case "$match" in
				timeout) echo "Test $test_name: FAIL (timed out)" ;;
				error)   echo "Test $test_name: FAIL (exit $exit_code)" ;;
				*)       echo "Test $test_name: FAIL" ;;
			esac
			echo "  Expected: $expected"
			echo "  Got:      $got"
			if [ -n "$stderr_content" ]; then
				echo "  Stderr:   $stderr_content"
			fi
			failed=$((failed + 1))
		fi
	done

	echo "$passed/$total passed, $failed failed"
	echo ""

	overall_failed=$((overall_failed + failed))
}

if [ -z "$1" ]; then
	letters=(a b c d e f)
else
	if [[ ! "$1" =~ ^[a-f]$ ]]; then
		echo "Usage: ./run_tests.sh [problem-letter]"
		echo "  problem-letter: a-f (optional, runs all if omitted)"
		echo "Example: ./run_tests.sh d"
		exit 1
	fi
	letters=("$1")
fi

for letter in "${letters[@]}"; do
	run_for_letter "$letter"
done

if [ "$overall_failed" -gt 0 ]; then
	echo "$overall_failed test(s) failed"
	exit 1
fi
