# Code

- `mann-table.py`: the table for Corollary 1.2 (n ≤ 59) and the count for d = n + 1 ≤ 2000. Controls: no prime power n is excluded, and −1 is a power of ℓ modulo p′ᵇ for b = 1, 2, 3 for all pairs that occur.
- `singer-control.py`: cyclic planar difference sets of orders 2, 3, 4, 5, 7, 8, 9 (these do give codes); checks Proposition 2.2 and Lemmas 3.2 and 3.3 at all non-trivial characters.
- `sigma-exhaust.py`: all points of Σ_d with coordinates in the m-th roots of unity for d = 5, 4, 3 and small m; checks the types and the equation α·ᾱ = d − 1.
- `sigma-points.py`: explicit points of Σ_5, Σ_19 and Σ_29. The last two concern n = 18 and n = 28, which are not excluded.
- `finite-tilings.py`: analogues of Lemma 2.1 and Proposition 2.2 for all tilings of small cyclic groups by a set of given size.
- `gen-cnf.py`: the local problem B(d) of Section 4 as a CNF file, with its SHA-256.
- `run.sh`: all of the above; writes `out/` and compares with `expected/`.
- `run-sat.sh`: solves B(6), B(7), B(8) and checks the proof for B(7).

Requirements: Python 3; numpy for `sigma-exhaust.py`, `sigma-points.py` and `finite-tilings.py`. The tests with complex numbers use floating point. The proof of Theorem 1.1 does not depend on any of these programs.

## The satisfiability proof for n = 6

```
python gen-cnf.py 7 B out/b7.cnf          # 2562 variables, 154812 clauses
cadical out/b7.cnf out/b7.drat            # s UNSATISFIABLE, about one minute, 161 MB
drat-trim out/b7.cnf out/b7.drat          # s VERIFIED, about one minute
```

or `CADICAL=... DRAT_TRIM=... bash run-sat.sh`, which also runs the controls B(6) and B(8) (satisfiable). Used: CaDiCaL 1.9.5 and [drat-trim](https://github.com/marijnheule/drat-trim). The output of drat-trim is in `expected/drat-trim-b7.out`; the proof file itself is not included. The checksums of the CNF files are in `expected/gen-cnf.out`.

Source licence: MIT (`LICENSE` in this directory).
