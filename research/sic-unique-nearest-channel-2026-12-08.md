# PP-0011 follow-up: the unique nearest classical state and mixed-unitary channel

Date: 2026-12-08. AI-assisted author-side mathematical extension, not independent review, not Lean-certified, and not a claim of historical priority.

**Scope:** extend C04–C05 of [PP-0011 v0.1 at the frozen revision](https://github.com/Svyable/postprint/tree/94b89698c9300734621d3eaeadd8c25025875eb6/docs/papers/sic-phase-boundary), conditional on its C01–C03 results. Related review: [#7](https://github.com/Svyable/postprint/issues/7). This note does not modify the frozen paper, claim a solved research problem, or extend the clock interpretation.

## Statement

Let a SIC exist in dimension d >= 2, N = d², C its Gram matrix, P = C/d, s = sqrt(d+1), U = sC + (1-s)I, and v_* = 1-(s-1)²/N. Write C_v = vC + (1-v)I, rho_v = C_v/N, K = conv{zz*: |z_i|=1}, and S_A for the Schur multiplier by A.

For every v in [0,1]:

1. The unique trace-distance minimizer of rho_v over K/N is rho_min(v,v_*). The minimum half trace norm is max(0,v-v_*) (1-1/d).
2. The unique half diamond-distance minimizer of S_{C_v} over **all** mixed-unitary channels is S_{C_min(v,v_*)}. The minimum is the same scalar max(0,v-v_*) (1-1/d).
3. The face of K/N exposed by P is an (N-1)-simplex, with vertices u_j u_j*/N (u_j the j-th column of U). Within that face, its only point commuting with P is rho_{v_*}.

Here uniqueness means uniqueness of the density matrix or channel, not of an arbitrary ensemble decomposition of a point below the threshold.

## Inputs from PP-0011

Use C01–C03 of the frozen paper: P is an orthogonal rank-d projector, C²=dC, |C_ij|=1/s for i≠j; U is Hermitian and invertible, commutes with P, has unimodular entries, and UU*=NC_{v_*}. The maximum of Tr(P sigma) on K/N is b=v_*+(1-v_*)/d. Its maximizing phase projectors are exactly the columns of U, modulo global phase. The current note is conditional on those inputs, which have prose proofs but no independently certified Lean build.

## Lemma A: the exposed face and its central point

For any sigma in K/N with Tr(P sigma)=b, write sigma=U D U*/N, where D=diag(w_1,...,w_N), w_j>=0 and sum w_j=1. Indeed an average of values at most b equals b only if all positive-weight atoms saturate the witness. Conversely every such sigma saturates it. Since U is invertible, D -> U D U*/N is injective, so this face is a simplex and its weights are uniquely determined.

Because U commutes with P and is invertible, [P,sigma]=0 iff [P,D]=0. In coordinates [P,D]_ij=P_ij(w_j-w_i). Every off-diagonal P_ij is nonzero, hence all w_j coincide. Their sum is one, so D=I/N and sigma=UU*/N²=C_{v_*}/N.

Optional exact diagnostic: with ||.||_F the Frobenius norm, ||[P,D]||_F² = 2/(d+1) sum_j (w_j-1/N)². This follows by summing |P_ij|²(w_j-w_i)² using |P_ij|²=1/(d²(d+1)) for i≠j and sum_{ij}(w_j-w_i)²=2N sum_j(w_j-1/N)². If a=1+s(d-1), c=1-s, then U=aP+c(I-P); thus ||[P,sigma]||_F²=(ac/N)² ||[P,D]||_F². This is an exact equality within the exposed face, not a global robustness bound.

## Lemma B: equality in the trace-distance witness

For Hermitian trace-zero H, let H=H_+-H_- be its spectral positive/negative decomposition. For any orthogonal projection P,

    (1/2)||H||_1 - Tr(PH)
      = Tr((I-P) H_+) + Tr(P H_-) >= 0.

Equality forces both nonnegative traces to vanish. For positive semidefinite A and orthogonal projection Q, Tr(QA)=||Q A^(1/2)||_F²; zero implies QA=AQ=0. Thus H_+ is supported on ran P and H_- on ker P, and [P,H]=0. This implication remains valid in the presence of zero eigenvalues. No differentiability or strict convexity of the trace norm is assumed.

## State proof

If v<=v_*, rho_v is feasible by C03 and zero distance forces equality of matrices. For v>v_*, any sigma in K/N satisfies

    (1/2)||rho_v-sigma||_1
      >= Tr(P(rho_v-sigma))
      >= (v-v_*)(1-1/d).

The endpoint rho_{v_*} attains this lower bound: the difference is (v-v_*)(C-I)/N; C has eigenvalue d on a d-dimensional space and zero on its (N-d)-dimensional orthogonal complement. This yields the stated trace norm.

Any other minimizer would attain equality in both inequalities. The second gives membership in the exposed face of Lemma A; the first gives [P,rho_v-sigma]=0 by Lemma B. Since rho_v commutes with P, so does sigma. Lemma A therefore forces sigma=rho_{v_*}. This proves uniqueness for the whole ray.

## Lemma C: equality for arbitrary unitary Choi vectors

Let x=(V_11,...,V_NN) for a unitary V. The normalized Choi vector has projection onto span{|ii>} equal to Jx/sqrt(N), where J|i>=|ii>. The effect E=JPJ* has expectation q(x)=x*Px/N. The product of unit disks is the convex hull of its phase torus, and q is convex, so q(x)<=b whenever |x_i|<=1.

If q(x)=b then every |x_i|=1. Otherwise choose an index i with |x_i|<1 and a nonzero real epsilon small enough that x ± epsilon e_i remain in the disk product. Their mean q-value is q(x)+epsilon² P_ii/N>b, since P_ii=1/d>0, contradicting the bound. This argument does not require q to be globally strictly convex. For a unitary V, |V_ii|=1 for every i forces all off-diagonal entries to vanish by row normalization. Therefore a unitary saturating E is diagonal and its phase vector maximizes the original witness.

For any mixed-unitary channel attaining expectation b, every positive-weight unitary attains b by linearity. In finite dimensions a mixed-unitary channel belongs to the compact convex hull of unitary channels, so a finite representation suffices. Consequently the channel is a Schur multiplier S_A with A/N in the exposed face. The diagonal-unitary convention is V=diag(z), so A=zz*; there is no transpose ambiguity.

## Channel proof

Let omega be the normalized maximally entangled input, J as above, and E=JPJ*. The normalized Choi state of S_{C_v} is J rho_v J*. For any mixed-unitary channel Phi, its output on omega has E-expectation <=b. For v>v_* the operational test supplies

    (1/2)||S_{C_v}-Phi||_diamond
      >= (1/2)||J rho_v J* - (Phi ⊗ id)(omega)||_1
      >= Tr(E (J rho_v J* - (Phi ⊗ id)(omega)))
      >= (v-v_*)(1-1/d).

For the matching upper bound use B=(dI-C)/(d-1), which is positive semidefinite and unit diagonal. S_B is a channel and S_C-S_I=(1-1/d)(S_C-S_B). The diamond norm of each channel is one, so the candidate S_{C_{v_*}} has half diamond distance at most (v-v_*)(1-1/d). For v<=v_* the channel itself is mixed-unitary, so distance zero and uniqueness are immediate.

When v>v_*, any minimizer must saturate each lower inequality. In particular its E-expectation equals b; Lemma C makes it a Schur multiplier S_A with A/N in the exposed face. Since J is isometric, the Choi trace-distance equality reduces exactly to the state minimization above, forcing A=C_{v_*}. This proves uniqueness even among mixed-unitary channels that were not assumed population preserving.

## Adversarial checks and limitations

- For v=v_* the distance is zero, consistent with the explicit uniform phase ensemble. For v<v_* the channel itself is the unique nearest channel; no claim of ensemble uniqueness in the interior.
- d=1 is excluded: the inverse eigenvalue argument and B denominator would degenerate.
- Nonzero off-diagonal entries are essential to the commutator argument. For a general sparse Gram matrix it only forces weights constant on connected components of the support graph.
- The strict coordinate argument in Lemma C uses P_ii>0, not strict positivity of P as a matrix. P has a nontrivial kernel.
- The proof concerns trace distance to K/N and diamond distance to mixed-unitary channels, not arbitrary entanglement-breaking, classical stochastic, or gravitational models.
- No numerical optimization, Lean check, or independent review is claimed by this note. Prior art for these stronger uniqueness statements has not yet been searched; equivalence to existing results is possible. The manuscript's original proof and priority qualifications remain intact.

## Review / formalization target

First check Lemmas A–C independently, including the equality cases (not just the optimal values), then formalize them as reusable linear algebra results with precise complex matrix adjoints and normalized Choi conventions. A proof-assistant check of this extension must also discharge or explicitly import the exact C01–C03 hypotheses. Preserve the frozen paper and credit in #7; no change to publication or solved status follows from this author-side note.
