#!/usr/bin/env bash
# Run from round6. CaDiCaL 2.1.2, Python >= 3.10, C++17.
set -eu
mode=${1:-binary}
n=${2:-210}
case "$mode" in
    binary|any) ;;
    *) exit 2 ;;
esac
out=$(mktemp -d ./replay.XXXXXXXX)
echo "Replay directory $out"
python3 scripts/halfdisc.py "$mode-cnf" "$n" > "$out/problem.cnf"
"${CADICAL:-cadical}" -q --lrat --no-binary "$out/problem.cnf" "$out/proof.lrat" && exit 1 || status=$?
test "$status" = 20
sha256sum "$out/problem.cnf" "$out/proof.lrat"
g++ -std=c++17 -O3 scripts/rup.cpp -o "$out/check"
"$out/check" "$out/problem.cnf" "$out/proof.lrat"
