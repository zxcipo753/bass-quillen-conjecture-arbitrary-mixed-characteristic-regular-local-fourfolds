# Bass–Quillen through dimension four in mixed characteristic (0, p) for p ≥ 5

Qian Peng and Peiwei Wu · December 29, 2026

[Read the preprint](main.pdf) · [LaTeX source](main.tex) · [Verification program](verify.py)

Correspondence may be addressed to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au).

## Result

Theorem 1.1 proves freeness of every finitely generated projective module over $R[T_1,\ldots,T_n]$ for all $n\ge 1$ when $R$ is regular local of mixed characteristic $(0,p)$, $\dim R\le 4$, and $p\ge 5$. There are no further conditions on ramification, the residue field, excellence or Henselianity. In particular, the divisor of $p$ need not have split normal crossings.

Theorem 1.2 gives a symplectic completion for every unimodular four-entry row over $R[T]$. This step allows cancellation of the last plane in rank two.

## Reading guide

| Part | Main argument |
| --- | --- |
| Sections 2–3 | Relative lifting over a fiber product and the conductor cut at $Y=1/T$. Example 3.1 explains the need for a separate incidence at infinity. |
| Sections 4–5 | Alternating symbols, integral addition and powers, and extraction of roots of nilpotent pencils. |
| Section 6 | Five-entry completion over a possibly singular double. Theorem 6.3 compares triples after appending a constant. |
| Sections 7–8 | A universal symplectic frame with prescribed stabilization. The prime-field calculation and a rational frame at finite precision give Theorem 1.2. |
| Section 9 | Cancellation and induction on the number of variables. |
| Sections 10–11 | A determinant criterion in any dimension, a construction for square cyclic quotients, and necessary and sufficient tests for all ranks in dimension four with one variable. |

At residue primes 3 and 2 the exact images on symbols are respectively $3W$ and $4HF(W)$, where $W=W_E(S[T])$ for a local ring $S$ of dimension at most three. Here $F$ takes the matrix class and $H$ takes the congruence class of the standard form. Failure of membership alone does not imply nonfreeness. The general cases in dimension four at 2 and 3, and in higher dimensions with unrestricted ramification, remain open.

The [four-dimensional parameter preprint](https://arxiv.org/abs/2610.13469v1) and the [split normal crossings preprint](https://doi.org/10.5281/zenodo.25725845) are cited for comparison. Neither is used as a premise.

## Reproduction

Run both commands in this directory. Tectonic builds the manuscript with its embedded bibliography. The verification program requires Python 3.8 or later and uses only the standard library.

```sh
tectonic main.tex
OMP_NUM_THREADS=1 python3 -I -B verify.py
```

The eight groups of exact checks cover the following calculations.

| Check | Scope |
| --- | --- |
| Plane operations | Symbolic isometries in six coordinates, determinant and endpoints of the pointed path |
| Alternating matrices | Triple Pfaffian, transfer signs, lift changes and Schur complements in degrees 2, 3 and 7 |
| Powers | Five rational root series through degree 12, denominator primes, powered duals and integer degree factors |
| Companion matrices and paired additions | Six symbolic companion eliminations and all 98 ordered additions in sizes 4, 6 and 8 |
| Projection examples | 2,261 invertible quadratic multipliers, double roots, boundary interpolation and sample conductor identities |
| Lattices | Relative correction, symbolic square-step identities, determinant of a product, and all 684 unimodular pairs modulo $p^2$ for $p=2,3,5$ |
| Integral symbols | Symplectic pair operations, the alternating transfer congruence and the square pivot |
| Boundary cases | Twelve geometric remainders, an elementary pencil, a nonprojective first layer and a boundary collision |

The program checks specified identities and finite examples. It does not construct the universal field frames, prove the geometric dimension bounds or verify the homotopy and cancellation arguments. No proof assistant is required.

## Citation

Use the article entry in [CITATION.cff](CITATION.cff) to cite the preprint. The software entry identifies the verification program.

[Project repository](https://github.com/zxcipo753/bass-quillen-conjecture-arbitrary-mixed-characteristic-regular-local-fourfolds)
