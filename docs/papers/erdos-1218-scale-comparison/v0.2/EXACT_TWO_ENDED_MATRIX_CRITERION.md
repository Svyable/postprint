# Exact matrix criterion for uniform two-ended lifts

2026-11-27. Written proof candidates, not independently reviewed or Lean-verified; no novelty claim. Corrected Erdős 1218 and its stronger ZFC version remain open. This note extends TWO_ENDED_ORDINAL_TRANSFER.md at f09ed9e. The ordinal transfer premise is NEGATIVE, t ↛ (alpha,(3)_omega)^2; the positive arrow in the opening display of the earlier chat was a typographical error. The committed source has the correct sign.

Let k be singular strong limit, t=cf(k), L=k⁺, and fix increasing infinite cardinals (k_i:i<t) cofinal in k, with k_0≥t and k_i>sup_{j<i}k_j for each nonzero i. These choices are possible by cf(k)=t. Write R_i=[sup_{j<i}k_j,k_i) for the rank shells (empty supremum 0), each of cardinality k_i. A labeling d:[L]^2→t is locally small if for every z<L and b<t, |{x<z:d(x,z)≤b}|≤k_b. In particular local injection ranks d(x,z)=min{i:e_z(x)<k_i} have this property.

Fix g:[t]^2→omega with no nonzero monochromatic triangle and no t-sized zero set; put g(a,a)=0. For x<y<z define C as in TWO_ENDED_ORDINAL_TRANSFER.md: first test g(d(x,y),d(x,z)), with tag L if positive; otherwise test g(d(x,z),d(y,z)), with tag R if positive; otherwise zero. The two tags give automatic nonzero-quadruple avoidance by looking at the three triples containing the minimum or maximum, respectively.

## Theorem 1 (exact uniform criterion)

The following are equivalent:
(A) For every locally small d, C has no k-sized zero homogeneous set.
(B) There is no sequence of nonempty, bounded, g-zero sets S_i⊆t (i<t) with sup S_i<min S_j for i<j such that for every beta<t there exists a zero transversal of the first beta domains, i.e. choices a_i∈S_i (i<beta) with g(a_i,a_j)=0 for i<j<beta.
(C) For every local-injection rank labeling, C has no k-sized zero set.

Proof of B⇒A. Suppose H of size k is C-zero. Apply the two-stage block canonization lemma of TWO_ENDED_ORDINAL_TRANSFER.md to d on H, with successive blocks B_i of sizes m_i increasing cofinally to k, constant internal label v_i and constant cross-label u_ij (i<j). Each row S'_i={v_i}∪{u_ij:i<j<t} and each column {v_j}∪{u_ij:i<j} is g-zero. Each row has size <t by the hypothesis on g, hence is bounded. Local smallness implies m_i≤k_(u_ij) by fixing any z in a later block B_j. Discard v_i and set S'_i={u_ij:j>i}. Then min S'_i eventually exceeds every fixed b<t. Recursively choose t rows i_xi in increasing order with their nonempty bounded domains strictly separated, possible by regularity of t and the eventual lower bound. A column j above all of the first beta selected row indices gives a g-zero transversal of their domains. This contradicts B. (No internal-label lower bound is needed.)
A⇒C is immediate.

Proof of C⇒B. Suppose the separated domains in the negation of B exist. For each j<t choose a g-zero transversal a_(i,j)∈S_i of the domains i≤j, using beta=j+1<t. Partition the ordinal k into successive blocks B_i of cardinality k_(min S_i), which are cofinal in k. On [k]^2 set the internal label v_i=a_(i,i) and the cross-label u_ij=a_(i,j). Every row is g-zero by inclusion in S_i; every column is g-zero by the transversal choice. Thus the lift vanishes on k. For each z∈B_j realize this rank labeling by an injection e_z:z→k: each earlier block i≤j contributes vertices to only one rank in S_i, at most k_(min S_i)≤k_(a_(i,j)) vertices, and different rows have disjoint rank shells. Inject the predecessors from that block into R_(a_(i,j)). For z≥k choose arbitrary injections. This produces a global local-injection labeling with a k-sized zero set, contradicting C. QED.

The equivalence precisely concerns the UNIFORM quantifier over all rank labelings, not existence of a specially selected labeling. It identifies an additional pair-coloring property beyond merely P(t). The ordinal premise of the earlier transfer implies B (a transversal for beta=alpha would contradict it). Also, if B fails, not only are all proper ordinal targets attained, but the witnesses can be chosen from fixed separated domains.

## Theorem 2 (hostile auxiliary witness)

Suppose t=nu⁺ for an infinite cardinal nu, and some h:[t]^2→omega witnesses P(t): no nonzero monochromatic triangle and no t-sized zero set. Then there exists another such witness g for which B fails. In particular P(t) alone does not justify a uniform two-ended lift over all local injections.

Identify t with successive rows S_i={nu*i+a:a<nu} for i<t (ordinal multiplication, nu*t=t). On distinct labels (i,a),(j,b) define g=0 if a≠b or i=j; otherwise g=h(i,j). Nonzero monochromatic triangles would have a common second coordinate, three distinct first coordinates, and form an h-triangle. If a g-zero set has size t, regularity of t and nu<t give t elements with a common second coordinate; their distinct first coordinates form an h-zero set of size t, contradiction. Thus g witnesses P(t).

Each row is g-zero and bounded, and the rows are strictly separated in the ordinal sense required in Theorem 1 (sup S_i=nu*(i+1) equals min S_(i+1), so use the subsequence of rows with indices 2*i, which leaves a full unused row between successive chosen rows; for limit i the normal ordinal map still separates every earlier chosen row). For every beta<t choose an injection beta→nu. Selecting the corresponding distinct second coordinates produces a g-zero transversal through the first beta selected rows. Thus B fails. Theorem 1 realizes an explicit bad local-injection rank labeling. No t-sized transversal exists since t>nu; this is exactly the failure of compactness.

At t=aleph_(omega+1), the classical local SCH hypothesis 2^aleph_omega=aleph_(omega+1) guarantees P(t) (Erdős–Hajnal–Rado, as restated in Garti–Hayut–Shelah Theorem 0.1). The counterexample therefore exists in the original GCH regime. It does NOT prove that every g witness is hostile, nor rule out selecting a favorable labeling for this hostile g.

## Next target

Construct a pair witness with property B, or exploit the special labeling d rather than demanding uniformity. B can be viewed as a tree of partial zero transversals of separated g-zero domains: it says that such a tree cannot have all levels below t nonempty. Ordinary compactness applies for finite domains, as proved previously. The hostile auxiliary witness demonstrates that replacing finite by arbitrary domains of size <t is false. We did not establish the existence of a witness with B, or the stronger ordinal negative premise for any alpha<t. Garti–Hayut–Shelah, https://arxiv.org/html/2502.16625v2, Theorem 0.1 and Question 0.2, still describe the cardinal problem as open in ZFC. Their result is not an ordinal negative theorem.

## Verification

Re-executed the two-ended finite regression using Python 3 in this turn: 18,225 quadruple assignments, 18,225 block matrices, 2,553 zero matrices, all exact criteria passed. The finite hostile auxiliary witness checker is a separate regression, not verification of infinite-cardinal statements. The full conjecture and independent review remain outstanding.
