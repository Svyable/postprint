# PP-0008: certified affine bridge and residual81 reduction

2026-12-10. Base of this isolated branch: 24e466ef643b9020e026cd046c700efa1b3e0385 (PR #12). Implements the unit rectangle from PR #13, but independently formalizes the full bridge equivalence using the original PP0008Bridge definitions. No Principia profile or sparse membership assumption, no unrestricted Collatz proof or historical priority claim, no release changes.

## Exact kernel-checked statements

```lean
def Meeting (x y : Nat) : Prop := ∃ a b : Nat, run a x = run b y
def Bridge (z : Nat) : Prop := Meeting z (6*z+1)

theorem collatz_iff_all_bridges :
    (∀ n : Nat, 0<n → Term n) ↔ (∀ z : Nat, z%3=2 → Bridge z)

theorem rectangle_iff (k : Nat) (hk : 0<k)
    (ha : Bridge (18*k-1)) (hb : Bridge (24*k-1)) :
    Bridge (27*k-1) ↔ Bridge (16*k-1)

theorem collatz_iff_residual81 :
    (∀ n : Nat, 0<n → Term n) ↔
      (∀ z : Nat, z%3=2 → z%81≠80 → Bridge z)
```

The displayed signatures describe the checked declarations, not axioms. Source contains their proofs. The proof works over Nat with the original PP0008.T and PP0008.run. The left hand condition is exactly positive-start termination (run k n = 1 for some k). It preserves both cycle and escape obligations. No positivity guard is missing on the right: z % 3 = 2 implies z > 0. The unit rectangle at k=3t yields the three strictly smaller, progression-eligible parameters 54t-1, 72t-1, 48t-1. Strong induction proves the remaining domain equivalent to the full bridge domain. The remaining 26 of 27 residues mod 81 in the progression are not claimed solved. In particular at k not divisible by 3 the off-progression corner 16k-1 remains an open transport obligation; the rectangle theorem certifies the equivalence under the two side hypotheses only. The arbitrary-power family and formal lattice obstruction in the separate PR #13 prose note are not part of this kernel-certified port.

## Certification receipt

Exact committed source blobs were fetched back from GitHub at commit 72355f9b770eaac03ff40d4ebafa4538ccaa2bec and copied byte-for-byte into a fresh temporary directory on the connected Mac. git hash-object independently matched:

- PP0008Bridge.lean: ff289fa2edd70933d543af8061236d9c2da9b1d6
- PP0008Rectangle.lean: 74386a59b8b5f6cc91cccb8ea1e582a894af53a2
- check-residual81.sh: 06fde433b4d81a60b7cc228a12fc92ce7fdea741

Toolchain output: Lean (version 4.19.0, arm64-apple-darwin23.6.0, commit 6caaee842e94, Release). No Mathlib dependency. Both files set warningAsError true; the pinned compiler does not advertise a separate --wfail flag. Built from source to fresh oleans, then checked a separate Audit.lean spelling out both termination and orbit meeting predicates explicitly. The executed gate returned exit code 0 (5.99 s reported by remote process).

```
'PP0008.collatz_iff_all_bridges' depends on axioms: [propext, Classical.choice, Quot.sound]
'PP0008.rectangle_iff' depends on axioms: [propext, Quot.sound]
'PP0008.bridges_of_residual81' depends on axioms: [propext, Classical.choice, Quot.sound]
'PP0008.collatz_iff_residual81' depends on axioms: [propext, Classical.choice, Quot.sound]
PP0008.collatz_iff_residual81 : (∀ (n : Nat), 0 < n → Term n) ↔ ∀ (z : Nat), z % 3 = 2 → z % 81 ≠ 80 → Bridge z
PASS: 16 audited declarations in PP0008Bridge.lean
PASS: 18 audited declarations in PP0008Rectangle.lean
PASS: expanded termination/meeting specification typechecks
```

No sorry/admit/axiom declarations in the new source; no sorryAx or nonstandard axioms in audited closure. First draft failed elaboration (Nat multiplication normalization, conjunction grouping, and an unavailable tactic); repaired before committing and clean replayed the exact committed blobs. The CI workflow invokes the committed gate. Hosted CI and a separate independent reviewer replay are not yet established. This certifies the reduction, not its residual assumption or the separate Principia workstream. No other checkout was edited.

## Reproduce

From the repo root, with Lean 4.19.0 installed via elan:

```sh
bash research/lean/check-residual81.sh
```

Next leverage target: certify a transport of the off-progression corner to a strictly smaller bridge in the correct induction domain, or a new rectangular generator that avoids it. Preserve the exact residual81 theorem and use it as a regression gate. No further horizon enumeration is necessary for this result.
