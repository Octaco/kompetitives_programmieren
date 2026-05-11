#!/bin/bash

if [ -z "$1" ]; then
    echo "Usage: ./run_tests.sh <problem-letter>"
    echo "Example: ./run_tests.sh d"
    exit 1
fi

letter="$1"
# a=t1, b=t2, c=t3, ...
index=$(printf '%d' "'$letter")
index=$((index - 96))
test_dir="data/t${index}"
solution="problem-${letter}.py"

if [ ! -d "$test_dir" ]; then
    echo "Test directory $test_dir not found"
    exit 1
fi

if [ ! -f "$solution" ]; then
    echo "Solution file $solution not found"
    exit 1
fi

passed=0
failed=0
total=0

for input_file in "$test_dir"/*.in; do
    ans_file="${input_file%.in}.ans"
    if [ ! -f "$ans_file" ]; then
        continue
    fi

    total=$((total + 1))
    test_name=$(basename "$input_file" .in)

    got=$(python3 "$solution" < "$input_file" 2>/dev/null)
    expected=$(cat "$ans_file")

    match=$(python3 -c "
import sys
got = '''$got'''.split()
exp = '''$expected'''.split()
if len(got) != len(exp):
    print('no')
else:
    try:
        ok = all(abs(float(a) - float(b)) <= max(1e-5, 1e-5 * abs(float(b))) for a, b in zip(got, exp))
        print('yes' if ok else 'no')
    except:
        print('yes' if got == exp else 'no')
")
    if [ "$match" = "yes" ]; then
        echo "Test $test_name: PASS"
        passed=$((passed + 1))
    else
        echo "Test $test_name: FAIL"
        echo "  Expected: $expected"
        echo "  Got:      $got"
        failed=$((failed + 1))
    fi
done

echo ""
echo "$passed/$total passed, $failed failed"
