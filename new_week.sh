#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

prev=$(ls -d woche?? 2>/dev/null | sort | tail -n 1 || true)
if [[ -z "${prev:-}" ]]; then
	next_num=1
else
	next_num=$((10#${prev#woche} + 1))
fi
new=$(printf "woche%02d" "$next_num")

if [[ -e "$new" ]]; then
	echo "Error: $new already exists." >&2
	exit 1
fi

echo "Creating $new..."
mkdir "$new"

for letter in a b c d e f; do
	touch "$new/problem-$letter.py"
done

if [[ -n "${prev:-}" && -f "$prev/run_tests.sh" ]]; then
	cp "$prev/run_tests.sh" "$new/run_tests.sh"
fi

mkdir "$new/data"
for i in 1 2 3 4 5 6; do
	mkdir "$new/data/t$i"
done

letters=(A B C D E F)
for i in "${!letters[@]}"; do
	letter=${letters[$i]}
	src="$HOME/Downloads/samples-$letter.zip"
	dest="$new/data/t$((i + 1))"
	if [[ -f "$src" ]]; then
		mv "$src" "$dest/"
		(cd "$dest" && unzip -q "samples-$letter.zip")
	else
		echo "Warning: $src not found, skipping t$((i + 1))." >&2
	fi
done

workflow=".github/workflows/tests.yml"
if [[ -f "$workflow" ]]; then
	tmp=$(mktemp)
	if grep -qE 'week: *\[\]' "$workflow"; then
		sed -E "s/week: *\[\]/week: [$new]/" "$workflow" >"$tmp"
	else
		sed -E "s/(week: *\[[^]]*)\]/\1, $new]/" "$workflow" >"$tmp"
	fi
	mv "$tmp" "$workflow"
	echo "Added $new to $workflow"
else
	echo "Warning: $workflow not found, skipping workflow update." >&2
fi

echo "Done: $new"
