# Bass–Quillen through dimension four in mixed characteristic (0, p) for p ≥ 5

Qian Peng and Peiwei Wu · December 29, 2026

[Read the preprint](main.pdf) · [LaTeX source](main.tex) · [Verification program](verify.py)

The [original public preprint](https://doi.org/10.5281/zenodo.25729277) is archived on Zenodo. The [preceding revision](https://doi.org/10.5281/zenodo.25730606) corrected the order of the factors in §2.2 to $H^{-1}G$. This revision records the scope of the formalization. Both main theorems are unchanged.

Correspondence may be addressed to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au).

## Result

Theorem 1.1 proves freeness of every finitely generated projective module over $R[T_1,\ldots,T_n]$ for all $n\ge 1$ when $R$ is regular local of mixed characteristic $(0,p)$, $\dim R\le 4$, and $p\ge 5$. There are no further conditions on ramification, the residue field, excellence or Henselianity. In particular, the divisor of $p$ need not have split normal crossings.

Theorem 1.2 gives a symplectic completion for every unimodular four-entry row over $R[T]$. This step allows cancellation of the last plane in rank two.

## Reading guide

| Part | Main argument |
| --- | --- |
| Sections 2–3 | Relative lifting over a fiber product and the conductor cut at $Y=1/T$. Example 3.1 explains the need for a separate incidence at infinity. |
| Sections 4–5 | Alternating symbols, integral addition and powers, and extraction of roots of nilpotent pencils. |
| Section 6 | A two-cut proof of Rao's five-entry completion theorem for the doubles used here. Theorem 6.3 compares triples after appending a constant. |
| Sections 7–8 | A universal symplectic frame with prescribed stabilization. The prime-field calculation and a rational frame at finite precision give Theorem 1.2. |
| Section 9 | Cancellation and induction on the number of variables. |
| Sections 10–11 | A determinant criterion in any dimension, a construction for square cyclic quotients, and necessary and sufficient tests for all ranks in dimension four with one variable. |

At residue primes 3 and 2 the absolute images of the twenty-fourth power on symbols are respectively $3W$ and $4HF(W)$, where $W=W_E(S[T])$ for a local ring $S$ of dimension at most three. Here $F$ takes the matrix class and $H$ takes the congruence class of the standard form.

For a three-dimensional divisor, let $K_N$ be the kernel of reduction modulo $p^N$ on $W$. Functoriality gives $12HF(K_N)\subseteq 12HF(W)\cap K_N$. The example in §11 shows why equality needs an argument in general abelian groups. It leaves strictness for these Witt groups undecided. Proposition 11.2 requires a root in $K_N$ and two successful alignments. Failure of this sufficient test alone does not imply nonfreeness. The tests leave the general cases in dimension four at 2 and 3 open. A [subsequent preprint](https://github.com/zxcipo753/bass-quillen-conjecture-dim5-mixed-characteristic-p-ge-5) treats dimension five for $p\ge5$ independently.

The [four-dimensional parameter preprint](https://arxiv.org/abs/2610.13469), the [split normal crossings preprint](https://doi.org/10.5281/zenodo.25725845) and [Du's calculation of the symplectic boundary](https://arxiv.org/abs/2612.28733) are cited for comparison only.

## Formalization

The Stage-1 Lean 4 companion is partial. Theorems 1.1 and 1.2 remain unproved in Lean. The checked results include Lemmas 2.1, 2.2 and 6.2 and Propositions 2.3 and 10.2. The linear lift in Proposition 2.3 retains the five-entry hypothesis. The four-entry completion argument assumes both universal frame inputs and powered-row extraction. The cancellation arguments require a supplied stabilization or isometry.

## Reproduction

Run the following commands in this directory. [SHA256SUMS.txt](SHA256SUMS.txt) covers `CITATION.cff`, `README.md`, `main.pdf`, `main.tex` and `verify.py`. Check the distributed files before rebuilding the PDF. Tectonic builds the manuscript with its embedded bibliography. The verification program requires Python 3.8 or later and uses only the standard library.

```sh
shasum -a 256 -c SHA256SUMS.txt
tectonic main.tex
python3 -I -B verify.py
```

The eight groups of exact checks cover the following calculations.

| Check | Scope |
| --- | --- |
| Plane operations | Symbolic isometries in six coordinates, determinant and endpoints of the pointed path |
| Alternating matrices | Triple Pfaffian, transfer signs, lift changes and Schur complements in degrees 2, 3 and 7 |
| Powers | Five rational root series through degree 12, denominator primes, powered duals and integer degree factors |
| Companion matrices and paired additions | Six symbolic companion eliminations and all 98 ordered additions in sizes 4, 6 and 8 |
| Projection examples | 2,261 invertible quadratic multipliers, double roots, boundary interpolation and sample conductor identities |
| Relative completion and lattices | Prescribed first row, reduction and alignment for $H^{-1}G$, rejection of $GH^{-1}$ on the same symbolic pair, square-step identities, determinant of a product, and all 684 unimodular pairs modulo $p^2$ for $p=2,3,5$ |
| Integral symbols | Symplectic pair operations, the alternating transfer congruence and the square pivot |
| Boundary cases | Twelve geometric remainders, an elementary pencil, a nonprojective first layer and a boundary collision |

The program checks specified identities and finite examples. It does not construct the universal field frames, prove the geometric dimension bounds or verify the homotopy and cancellation arguments. No proof assistant is required.

## Citation

The preferred article entry in [CITATION.cff](CITATION.cff) cites the original public preprint. The top-level software entry describes the verification software distributed with the manuscript.

[Project repository](https://github.com/zxcipo753/bass-quillen-conjecture-arbitrary-mixed-characteristic-regular-local-fourfolds)

## Author contributions and use of AI

Qian Peng and Peiwei Wu conceived the research program, shaped the mathematical framework and proof strategy, reviewed and revised the manuscript and the Lean 4 formalization scope, and take responsibility for the content of the paper. AI assistants (Antigravity and Codex) contributed to proof exploration, Lean 4 formalization, verification scripting, and manuscript drafting.
