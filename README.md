# Nonexistence of 1-perfect codes in the root lattice A_n for some n

**Theorem 1.1.** Let n ≥ 2 and let N = n² + n + 1 be a prime power or a product of two different primes. If A_n has a 1-perfect code (linear or not), then for every prime p′ dividing N there are b ≥ 1 and α ∈ **Z**[ζ], ζ a primitive p′ᵇ-th root of unity, with **α·ᾱ = n**.

**Corollary 1.2.** With N as above, suppose that for some prime p′ | N and some prime ℓ the exponent of ℓ in n is odd and the order of ℓ modulo p′ is even. Then there is no 1-perfect code in A_n. In particular **there is no 1-perfect code, linear or nonlinear, in A_n for n = 6, 10, 12, 14, 15, 20, 21, 26, 33, 34, 35, 38, 39, 40, 42, 51, 54, 57.**

In words: take the integer vectors with n + 1 coordinates and coordinate sum 0, and call two of them neighbours if one is obtained from the other by adding 1 to one coordinate and subtracting 1 from another. A ball of radius 1 is a vector together with its n(n + 1) neighbours. The question is whether such balls can fill the whole lattice without overlap. They can if n is a prime power, with the centres forming a lattice. The corollary says that for the listed n they cannot, even if the centres are not required to form a lattice or to repeat periodically.

> **Status.** **Not peer reviewed. No Lean proof.** The proof is by hand (in the paper) and was confirmed by one independent re-derivation, with numerical controls; that re-derivation was also made by AI.
> *Overlap with known results.* If N is prime (n = 6, 12, 14, 15, 20, 21, 33, 38, 54, 57 above), the result follows from Theorem 19 of Horak–Kim ([arXiv:1603.00051](https://arxiv.org/abs/1603.00051)) together with Theorem 3.1 of Kovačević ([arXiv:1409.5276](https://arxiv.org/abs/1409.5276)) and known results on planar difference sets; nothing is claimed as new there. That a generating tile of prime size which tiles also has a lattice tiling is due to Szegedy (1998, Theorem 26; for the periods see his Theorem 15); Horak and Kim (Theorem 19) gave another proof. For A_n this reduction for all prime N, and the nonexistence for n = 6, are stated explicitly by Schubr ([doi:10.5281/zenodo.24575619](https://doi.org/10.5281/zenodo.24575619), 26 November 2026, Section 8.2 and Theorem 8.1), about a month before this repository. Schubr makes no statement for composite N. For *linear* codes the nonexistence was known for all the listed n (Kovačević; Gordon 1994): for abelian planar difference sets such exclusions are in Gordon (1994, Corollary 1).
> *Novelty.* For composite N (n = 10, 26, 34, 35, 39, 40, 42, 51) and nonlinear codes we did not find such a statement in the literature we searched (arXiv, Zenodo and the web). Not checked: MathSciNet, zbMATH and Google Scholar. Zhou ([arXiv:2509.23752](https://arxiv.org/abs/2509.23752), tiles of prime size are spectral) and Tan–Zhang ([arXiv:2609.26576](https://arxiv.org/abs/2609.26576), tiles of size 2q or 9 have a periodic tiling complement; read except for part of §5) do not treat A_n or a norm condition. The method of Tan–Zhang (dilation, spectral support on common zeros, vanishing sums for two primes, reduction mod q) is close to ours; the statements are disjoint, since n² + n + 1 is odd and never 9. Tan and Zhang also use spectral measures of invariant measures, as does Khetan ([arXiv:2109.14179](https://arxiv.org/abs/2109.14179)) for tiles of p² elements in **Z**³. That 1-perfect codes in A_n, linear or not, exist only if n is a prime power is a conjecture mentioned by Kovačević (2014 and 2022).
> Most derivations and programs were made by AI (Claude, Anthropic) under the author's direction.

## Terms

- **A_n** is the lattice of integer vectors with n + 1 coordinates and coordinate sum 0, with the metric d(x, y) = ½ Σ|x_i − y_i|.
- The **ball of radius 1** around 0 is Λ = {0} ∪ {e_k − e_l : k ≠ l}. It has N = n² + n + 1 elements.
- A **1-perfect code** is a set T such that every point of A_n is in exactly one ball of radius 1 with centre in T; equivalently, the translates of Λ by T tile A_n. It is **linear** if T is a subgroup.
- A **planar difference set** of order n is a set of n + 1 elements of a group of order N whose differences represent every non-zero element exactly once.
- The **order** of ℓ modulo p′ is the least j ≥ 1 with ℓʲ ≡ 1 (mod p′).

## Results

Numbers as in the paper ([`paper/main.pdf`](paper/main.pdf)).

- **Theorem 1.1 and Corollary 1.2** (above).
  *Proof idea:* For r coprime to N the dilated ball rΛ also tiles with T, but for a prime q | N the set qΛ does not (a count modulo q). A translation-invariant measure on the closure of the translates of T turns this into points ξ of the torus at which the Fourier sums of rΛ vanish for all r coprime to N, but not the one of qΛ. If N = pq, a theorem of Lam and Leung on vanishing sums of roots of unity shows that each such ξ is of one of two types, and the non-vanishing at q decides which. A ring homomorphism then gives α.
- **Section 4.** For n = 6 there is also a finite computer proof (the statement is known; see Schubr, Theorem 8.1): a local covering problem with 2,562 variables is unsatisfiable, with a DRAT proof verified by `drat-trim`.

| n, N composite | N | (p′, ℓ) | | n, N prime (known) | N | ℓ |
|---|---|---|---|---|---|---|
| 10 | 3·37 | (3, 2) | | 6 | 43 | 2 |
| 26 | 19·37 | (19, 2) | | 12 | 157 | 3 |
| 34 | 3·397 | (3, 2) | | 14 | 211 | 2 |
| 35 | 13·97 | (13, 5) | | 15 | 241 | 3 |
| 39 | 7·223 | (7, 3) | | 20 | 421 | 5 |
| 40 | 3·547 | (3, 2) | | 21 | 463 | 3 |
| 42 | 13·139 | (13, 2) | | 33 | 1123 | 3 |
| 51 | 7·379 | (7, 3) | | 38 | 1483 | 2 |
| | | | | 54 | 2971 | 2 |
| | | | | 57 | 3307 | 3 |

**What is not covered** (n ≤ 59, n not a prime power).

- n = 18, 24, 28, 36, 44, 45, 48, 50, 52, 56: N has the required form, but Corollary 1.2 does not apply. For n = 24 and 50, N is prime and nonexistence follows from the known results above. For the other eight we do not know whether a nonlinear code exists. For n = 18 (N = 7³) the equation α·ᾱ = 18 has a solution, so the theorem cannot exclude it.
- n = 22, 30, 46, 55, 58: N is neither a prime power nor a product of two different primes, and the theorem says nothing.

**Relation to projective planes.** By Kovačević's theorem, linear 1-perfect codes in A_n are equivalent to abelian planar difference sets of order n (cyclic ones if N is squarefree), which give projective planes of a special kind. The results here say nothing about the existence or nonexistence of projective planes of any order.

## Contents

- Paper: [`paper/main.pdf`](paper/main.pdf) (source `paper/main.tex`).
- Code: [`code/`](code/): the table (`mann-table.py`), numerical controls, and the generator of the satisfiability problem for n = 6 (`gen-cnf.py`); see [`code/README.md`](code/README.md). Expected outputs in `code/expected/`.

## Reproduction

```
cd code
bash run.sh        # writes out/*.out and compares them with expected/
```

Python 3 with numpy; about one minute. The satisfiability proof for n = 6 is separate (`run-sat.sh`, needs CaDiCaL and drat-trim, about two and a half minutes, 170 MB of disk space); the 161 MB proof file is not in the repository. Paper: `make -C paper` (latexmk).

## Related repositories

- [equiangular-tight-frames-projective-planes](https://github.com/yudaikobayashi/equiangular-tight-frames-projective-planes): equiangular tight frames and projective planes, the question from which this one arose.

## How to cite

```bibtex
@misc{Kobayashi2026perfectcodesan,
  author       = {Yudai Kobayashi},
  title        = {Nonexistence of 1-perfect codes in the root lattice {$A_n$} for some $n$},
  year         = {2026},
  howpublished = {\url{https://github.com/yudaikobayashi/perfect-codes-root-lattice-a-n}},
  note         = {Not peer reviewed}
}
```

Machine-readable: [`CITATION.cff`](CITATION.cff).

## Licence

Paper and text: CC BY 4.0 (attribution required). Code: MIT. See [`LICENSE`](LICENSE) and [`code/LICENSE`](code/LICENSE).

## References

- D. M. Gordon, The prime power conjecture is true for n < 2,000,000, *Electron. J. Combin.* 1 (1994), R6.
- P. Horak and D. Kim, Algebraic method in tilings, [arXiv:1603.00051](https://arxiv.org/abs/1603.00051).
- M. Kovačević, Sidon sets, difference sets, and codes in A_n lattices, [arXiv:1409.5276](https://arxiv.org/abs/1409.5276).
- M. Kovačević, Abelian difference sets as lattice coverings and lattice tilings, *Bull. Aust. Math. Soc.* 106 (2022), 177–184, [doi:10.1017/S0004972721001271](https://doi.org/10.1017/S0004972721001271).
- A. Khetan, A periodicity result for tilings of Z³ by clusters of prime-squared cardinality, [arXiv:2109.14179](https://arxiv.org/abs/2109.14179).
- T. Y. Lam and K. H. Leung, On vanishing sums for roots of unity, [arXiv:math/9511209](https://arxiv.org/abs/math/9511209).
- S. Schubr, Maximum anticodes and balanced-anticode tilings in the root lattices A_n, Zenodo, 26 November 2026, [doi:10.5281/zenodo.24575619](https://doi.org/10.5281/zenodo.24575619).
- M. Szegedy, Algorithms to tile the infinite grid with finite clusters, *Proc. 39th FOCS* (1998), 137–145 (read in the author's version).
- H. Tan and Y. Zhang, Periodic tilings of cardinality twice a prime or nine in arbitrary dimension, [arXiv:2609.26576](https://arxiv.org/abs/2609.26576) (read except for part of §5).
- W. Zhou, Spectrality of prime size tiles, [arXiv:2509.23752](https://arxiv.org/abs/2509.23752).
