#!/bin/bash
# The local problem B(7) with a checked proof, and the controls B(6), B(8).
# Usage: CADICAL=path/to/cadical DRAT_TRIM=path/to/drat-trim bash run-sat.sh
# Writes about 170 MB to out/. CaDiCaL exits with 10 (SAT) or 20 (UNSAT).
cd "$(dirname "$0")"
mkdir -p out
CADICAL=${CADICAL:-cadical}; DRAT_TRIM=${DRAT_TRIM:-drat-trim}
for d in 6 7 8; do python gen-cnf.py $d B out/b$d.cnf; done
for d in 6 8; do echo "B($d): $("$CADICAL" -q -n out/b$d.cnf | grep '^s ')"; done
echo "B(7): $("$CADICAL" -q out/b7.cnf out/b7.drat | grep '^s ')"
"$DRAT_TRIM" out/b7.cnf out/b7.drat | tr '\r' '\n' | tee out/drat-trim-b7.out | grep '^s '
