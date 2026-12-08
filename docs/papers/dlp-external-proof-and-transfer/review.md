# External source audit — 7 December 2026

Source: Diana Sulmone, Hexagon 2612.00587v1 (6 December 2026), https://hexagonmath.org/2612.00587v1.
Repository tag 4.0.0 resolves to ddee2fff965845315dd6806e56e3038344e7eaff, inspected via GitHub source reads.

## Directly inspected

- [FullPathB.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/FullPathB.lean): one existentially quantified fixed finite-alphabet TM2, positive real time constant and natural space constants, universally quantified over primes p, irreducible f over ZMod p, and a,h in AdjoinRoot f with a nonzero. Time inequality for b≥2; total stack bound FitsCells. The capstone invokes unconditional_theorem_1_1_time_space_of_halfPieces Space.polynomialHalfPieces.
- [UnconditionalMain.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/UnconditionalMain.lean): intermediate time-space theorem has a half-pieces parameter; the capstone supplies it.
- [MainStatement.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/MainStatement.lean): intermediate field-format and space-host assumptions.
- [Field.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/Field.lean): specification DLP.dlp returns none off the cyclic subgroup, otherwise the least natural exponent, with dlp_spec stating minimality and order bound.
- [Frontend/Binary.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/Frontend/Binary.lean): framed prime and fixed-width coordinate lists, parse_encode, encode_length.
- [Engine.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/Engine.lean): imports external counting and machine modules, including GivenStatement. The import itself neither proves nor disproves the result; the full dependency closure needs review.
- [Doubling.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/DLP/Doubling.lean): exact prefix count and first-doubling uniqueness inequality.
- [Check.lean](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/Check.lean) prints axioms for the actual capstone; [AXIOMS.log](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/AXIOMS.log) contains the reported three standard axioms.
- [lakefile.toml](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/lakefile.toml) pins Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 and anthropics/formal-math 6bb031d7ecd6f25331359cd20e5d4333f389da9b (eth subdirectory); README describes Lean 4.33.1 and clean-build procedure.
- [verify.sh](https://github.com/sulmone/ai-research/blob/ddee2fff965845315dd6806e56e3038344e7eaff/deterministic-discrete-log/code/lean-pathb/verify.sh): cold Path B build against prebuilt external dependencies as documented. A complete independent check should rebuild the external dependencies too.

## Verdict

The inspected final theorem statement matches the advertised uniform finite-field time-space claim at the source level; it does not contain an explicit contraction hypothesis. The recorded axiom log is author-provided, not a fresh kernel result. Lean, Lake and elan are absent from the current local environment; no independent build was executed. The transitive closure, machine semantics, space interpretation, binary input translation, counting theorem, and full mathematical correctness were not independently audited. No attribution of the theorem to Postprint, nor validation of general elliptic-curve DLP or concrete cryptographic impact.

Earlier PP-0006 gave an implication from H1 to subexponential sparse 3-SAT. That implication remains valid; the public October 2026 claimed ETH refutations make ETH a contested hypothesis rather than a reason to assume H1 false. See https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/eth . No independent adjudication of those claims here.

Original submitted manuscript SHA-256 e4aa6cb829caa875b966958a066039deea77e33d7ab9c59288974c97abedbdec. Its H1/H6 and general EC claims are not discharged merely by the separate finite-field result.

## Independent next gate

Rebuild the pinned closure in an isolated Lean environment; verify exact commits and hashes; check the actual capstone axiom report; review definitions of TM2OutputsInTime, FitsCells and input format, plus counting-engine time/space correspondence; compare theorem scope with the paper and original manuscript. Record separate statuses for source inspection, kernel verification, semantic review and priority. No Eponym attribution unless an original independently justified contribution merits it.
