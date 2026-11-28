# Formalization map — PP-0010 v0.1

**Status:** Lean source provided, not build-verified. Lean and Lake were not available in the execution environment; no Lean or Mathlib version is claimed as tested. The executable JavaScript audit was actually run, but is not a theorem prover. All mathematical statements below are conditional on a SIC in dimension d, not a proof of SIC existence.

## Run the artifacts

```sh
node audit.js
# In an existing Lean 4 + Mathlib project, after copying SICPhase.lean:
lake env lean SICPhase.lean
```

Record the exact Lean toolchain, Mathlib commit and output before changing the proof status. No placeholder axioms, sorry, admit or native_decide are needed for the scalar scripts. Matrix-level propositions are explicit definitions and not declared theorems. They must be proved, not assumed, to reach kernel verification.

## Dependency graph

| Obligation | Formal statement or target | Method / dependencies | Current status |
|---|---|---|---|
| F0 | hermite_factor, hermite_majorant_numerator, primal_coefficient, dual_coefficient | ring normalization and ordered real multiplication | Lean scripts unbuilt; polynomial identities independently checked by exact coefficient arithmetic |
| F1 | sicGram implies positive semidefinite rank-d Gram factorization and the SIC moments | spectral theorem; projector Hilbert–Schmidt basis; reconstruction identity | prose proof in §§1–2 |
| F2 | supportStatement | F1; compact unit sphere; Cauchy–Schwarz/duality; phase alignment; sum F0 with fixed moments; classify equality | prose proof in §§3–4 |
| F3 | certificateStatement | modulus of each column entry; Hermitian C; C²=dC; F0 coefficient identity | prose proof in §4; exact d=2,3 checks |
| F4 | radialStatement | F2 plus real convex-hull induction; F3 uniform finite combination; identity is a phase mixture; convexity | prose proof in §§3–4 |
| F5 | weightsStatement and uniqueness of all boundary decompositions | F2 equality, full support of weights, invertibility of phaseColumns C on range/kernel | prose proof in §4 |
| F6 | trace distance and half diamond distance formulas | F2–F4; variational trace norm; Choi isometry and polydisk convexity; completely positive maps | prose proof in §5 |
| F7 | pulse model | Pauli rotations, Bloch dot products, reverse-order spectral representation | prose proof in §6; exact angular congruence checks |

## Explicit assumptions and acceptance gates

* Work over complex matrices with the real convex hull of phase atoms. No assumption about a particular SIC covariance group.
* In F1, do not assume the SIC moments as an axiom: derive them from the Gram constraints. A factorization of the Hermitian matrix with spectrum 0,d exists; trace N fixes rank d.
* In F2 prove phase alignment rather than replacing the maximum with a numerical optimization. Equality of every nonnegative interpolation remainder is essential for F5.
* In F3 express the finite convex mixture as a sum of column outer products; show weights sum to 1.
* In F4 handle the full interval 0 ≤ v ≤ 1, and prove 0 < vcrit < 1 to justify division.
* In F6 explicitly use normalized Choi vectors and the half-norm convention. Prove lower bound for arbitrary mixed unitaries, not only diagonal ones.
* In F7 separate algebraic pulse realization from experimental or gravitational claims.
* Compile with a pinned toolchain; inspect axioms of exported theorems; use deliberate counterexamples to reject weakened Gram assumptions. A green finite replay is not a proof of F1–F7.

The exact JS audit uses BigInt in Z[sqrt(3),i], checks concrete scaled matrices and the primal/dual polynomial identities, and rejects corrupted Gram and boundary matrices. The pulse checks certify congruences and Bloch dot-product numerators, not a simulated laboratory device.

See [claims.json](claims.json), [results.json](results.json), and the [paper](index.html). Project 100: [issue 435](https://github.com/Svyable/100/issues/435).
