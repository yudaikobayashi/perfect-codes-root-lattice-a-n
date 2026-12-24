#!/bin/bash
# All quick checks; outputs go to out/ and are compared with expected/. Python 3; numpy for three of the scripts.
set -e
cd "$(dirname "$0")"
mkdir -p out
for s in mann-table singer-control sigma-points sigma-exhaust finite-tilings; do
  python $s.py > out/$s.out
  diff --strip-trailing-cr expected/$s.out out/$s.out && echo "$s: identical to expected"
done
for d in 6 7 8; do python gen-cnf.py $d B out/b$d.cnf; done > out/gen-cnf.out
diff --strip-trailing-cr expected/gen-cnf.out out/gen-cnf.out && echo "gen-cnf: identical to expected"
