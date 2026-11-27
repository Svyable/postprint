# Editorial referee report — PP-0003

Decision: major revision. This revised research note is suitable for inclusion as a conditional analysis, not as a verified proof of a new DLP algorithm. AI-assisted editorial assessment; not independent peer review.

## Blocking issues

1. Title and abstract: “unconditional” conflicts with the standing hypothesis H_LZR and its underlying Cauchy–Hermite contraction construction. The LZR preprint is indexed as Cryptology ePrint 2026/3020; the abstract explicitly conditions its result. We have not verified the upstream full proof or the separate OpenAI manuscript. Do not assert the underlying result is established.
2. Lemma kronecker, steps 1.3–1.5: the quotient is permitted degree d−1, but only coefficients 0 through 2d−2 are constrained. For d=1, p=3, f=x+1, A=B=1, Q=1, R=0, the checked constant coefficient is valid while the omitted x coefficient is nonzero. The fix is degree(Q)≤d−2 (Q=0 for d=1), or enforce the missing top coefficient. Re-establish unique canonical witnesses; explicitly account for canonical ranges, arithmetic intermediate wires and local evaluation cost. The arithmetic relation is repaired; the network complexity remains contingent on H2.
3. Theorem crypto(i): arbitrary N and arbitrary c is false even when gcd(e,phi(N))=1: N=4,e=3,c=2. No cube is 2 modulo 4. Restrict to units or square-free N; general nonunits require existence testing.
4. Arbitrary e must include bit length in time and input cost. The revised result is polynomial in log(e+1) in addition to conditional group-oracle cost. Avoid claiming enumeration of all roots in subexponential time when the output is exponentially large; count and one witness are different tasks.
5. EC retraction: handle n1=1 without a modulus-1 call to a lemma requiring modulus≥2. Clarify overloaded N (group size versus label count), explicitly bound representation and lookup dimensions, and show the oracle applies to the expanded three-tuple network. The soundness lemma alone does not establish the promised runtime.
6. Extension field: handle T=p^d separately (threshold not representable as d base-p digits). Upper-bound lookup widths with O(B/m); pad to a chosen fixed width if needed. Re-derive the conditional-expectation counts, resource bounds, and terminal-preserving contraction for extension gadgets, rather than treating “holds verbatim” as a proof.
7. Complexity comparisons: do not conflate asymptotic 2^o(b) with polynomial time, practical cryptanalysis, concrete key-size costs, or an unconditional failure of public-key infrastructure. No runtime benchmark for the proposed contraction exists here. Existing randomized algorithms and group-specific baselines require a separate sourced review.

## Sound components retained

- Maximal-order direct summand in rank-two primary abelian groups (with coordinate swap when equal exponents).
- Three-tuple homomorphism soundness and bounded divisibility filter.
- Nonunit prime-power valuation reduction and root counting; CRT combines local counts.
- Conditional algebraic reductions in groups with available coordinates and proven algorithms. No assertion of security for unrelated primitives.

## Publication gate

The rewritten note intentionally narrows the original four principal theorem claims. The full upstream contraction and factor-base arguments remain review targets. No independent referee, Lean build, or production cryptanalysis is claimed. Tiny finite tests are corroboration, not proof of asymptotic complexity.
