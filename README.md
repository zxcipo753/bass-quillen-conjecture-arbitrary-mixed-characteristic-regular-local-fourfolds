# Bass–Quillen through dimension four in mixed characteristic (0, p) for p ≥ 5

Qian Peng and Peiwei Wu · December 28, 2026  
Correspondence to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au)

[Manuscript source](main.tex) · [Exact checks](verify.py) · [Archived article](https://doi.org/10.5281/zenodo.25741032)

This source revision adds an extension theorem for stably free modules over singular bases, proves that 12 is the optimal universal symplectic exponent, and reduces a sufficient test at 2 and 3 to one alignment. The DOI and the preferred article entry in [CITATION.cff](CITATION.cff) refer to the preceding public text. Its PDF and Lean companion cover that text only. This distribution contains the revised source without a compiled PDF.

## Results

**Theorem 1.1.** Let $R$ be regular local of mixed characteristic $(0,p)$, with $\dim R\le 4$ and $p\ge 5$. For every $n\ge 1$ all finitely generated projective $R[T_1,\ldots,T_n]$-modules are free. Ramification and the residue field are unrestricted. No excellence or Henselian hypothesis is required.

**Theorems 1.2 and 9.1.** If $D$ is any Noetherian ring of dimension at most four with $6$ invertible, every finite stably free module over $D[T_1,\ldots,T_n]$ is extended from its evaluation at zero. For local $D$ these modules are free. Unimodular rows then admit linear completions in all lengths at least two and symplectic completions in all even lengths. A row congruent to the first basis vector modulo an ideal extended from $D$ admits a completion congruent to the identity modulo that ideal. Corollary 9.2 gives the corresponding transport to the constant row without locality.

The singular-base assertion concerns stably free modules. The introduction gives an example of a projective line outside its scope and explains the characteristic-two obstruction to an unrestricted Hermite statement. A [subsequent paper](https://github.com/zxcipo753/bass-quillen-conjecture-dim5-mixed-characteristic-p-ge-5) treats regular local rings through dimension five for $p\ge5$. Its results are not used here.

## Proof

| Sections | Mathematical role |
| --- | --- |
| 2–3 | Relative lifting over a double. The cut separates double points and collisions at infinity before the conductor produces a constant entry. |
| 4–6 | A simultaneous addition and inverse formula relates alternating symbols to elementary orbits after appending a constant. A lift in size five makes this relation single-valued when 6 is invertible. |
| 7–8 | A coordinate rescaling determines the quadratic degree of a symplectic frame. On the universal quadric over any field of characteristic different from two the positive exponents that work are precisely the multiples of 12. A common integral stable representative gives alignment at the residue prime. Separating prime-power torsion permits a second lift at fixed precision. |
| 9 | A square root of an alternating pencil gives a stable isometry in rank two. Cancellation, monic inversion and patching give the extension result. Regular homotopy invariance of $K_0$ then yields Theorem 1.1. |
| 10–11 | The determinant test works in all dimensions. In dimension four the one-variable freeness tests distinguish rank two, length five and the additional condition on pencils at 2. |

The [parameter theorem](https://arxiv.org/abs/2610.13469), [split normal crossings case](https://doi.org/10.5281/zenodo.25725845) and [calculation of the symplectic boundary](https://arxiv.org/abs/2612.28733) provide comparisons only.

### The two small primes

For a local ring $S$ of dimension at most three let $W=W_E(S[T])$. Write $F$ for the stable matrix class and $H$ for the class of the transformed standard form.

| Power on the first entry of a triple | Image for $6$ invertible | Residue prime 3 | Residue prime 2 |
| --- | --- | --- | --- |
| 12 | $W$ | $3W$ | $2HF(W)$ |
| 24 | $W$ | $3W$ | $4HF(W)$ |

On the three-dimensional divisor in Section 11 the kernel $K$ of reduction on $W$ modulo $p^N$ is independent of $N\ge1$. Proposition 11.2 uses a root in $K$ and one alignment for a difference with zero symbol. Its image condition is membership in $3K$ at 3 or $2HF(K)$ at 2. Membership in the absolute image alone does not supply such a root. Failure of this sufficient test does not show nonfreeness. Corollary 11.3 gives symplectic completion of the twelfth power for a row elementary modulo the regular residue prime. If some first-coordinate $p$-power is elementary over the original polynomial ring, the fourth power suffices at 2 and the third at 3. The general four-dimensional cases at 2 and 3 are not settled by the paper.

## Verification

The article gives mathematical proofs independent of the program. The program uses the Python 3.8 or later standard library. To check the distributed sources and run the exact tests, use

```sh
shasum -a 256 -c SHA256SUMS.txt
python3 -I -B verify.py
```

The [manifest](SHA256SUMS.txt) covers the manuscript source, the verification program, this guide and both metadata files. The bibliography is embedded in the manuscript.

| Check | Scope |
| --- | --- |
| Plane operations | Symbolic shears and endpoints of the pointed path |
| Alternating matrices | Pfaffian, transfer signs, lift changes and three Schur identities |
| Powers | Six rational root series through degree 12, denominators, powered duals, linear obstructions and a square-root isometry on a pencil of nilpotence index three |
| Companion matrices | Six eliminations and all 98 ordered paired additions in sizes 4, 6 and 8 |
| Projection | 2,261 quadratic multipliers, double roots, interpolation at infinity and conductor examples |
| Relative completion and lattices | First row, reduction and alignment for $H^{-1}G$, failure of the reversed order, square steps and 684 finite cyclic kernels |
| Integral symbols | Addition, alternating transfer, square pivot, opposite triple and the two block shears |
| Boundary examples | Finite inverse remainders, nilpotent primes, a standard pencil, a nonprojective first layer and a boundary collision |

These tests do not construct universal frames or verify the dimension bounds, homotopy arguments, cancellation or patching.

### Formalization

The [archived Lean 4 companion](https://zenodo.org/records/25741032) is partial. It proves the earlier Lemmas 2.1, 2.2 and 6.2 and Propositions 2.3 and 10.2 in their stated scope. Its linear lifting result assumes five-entry completion. Its four-entry reduction assumes powered representatives and two universal frame inputs at exponent 24. Its cancellation results start from supplied stabilizations or isometries. Theorems 1.1, 1.2, 7.1 and 9.1 and Corollaries 9.2 and 11.3 are not proved by that archive. In particular it supplies no verification of the new torsion argument or the optimal exponent.

[Project repository](https://github.com/zxcipo753/bass-quillen-conjecture-arbitrary-mixed-characteristic-regular-local-fourfolds)

## Author contributions and use of AI

Qian Peng and Peiwei Wu conceived the research program, shaped the mathematical framework and proof strategy, reviewed and revised the manuscript and the Lean 4 formalization scope, and take responsibility for the content of the paper. AI assistants (Antigravity and Codex) contributed to proof exploration, Lean 4 formalization, verification scripting, and manuscript drafting.
