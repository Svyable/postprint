# PCF equality-gated lifting: universal quadruple gate and exact block test

2026-11-27. Author-checked written proofs and finite regression only. No independent review, historical novelty claim, Lean verification, or resolution of corrected Erdős 1218, 1167, or 1168. This is an alternative to the prefix-tree graph approach, not an assertion that tree methods fail generally. Upstream PR #8492 is unchanged.

Let k be singular strong limit, t=cf(k), L=k⁺. Work with the ordinal order on L. Corrected 1218 asks under GCH for L ↛ (k,(4)_omega)^3 at k=aleph_(omega_(omega+1)); our stronger target drops GCH. In this note the underlying pair witness g on t is conditional when needed.

## 1. Local-label canonization (ZFC)

For any 1≤r<k and d:[L]^2→r, there are successively ordered blocks B_i (i<t), with |B_i|=m_i for increasing infinite cardinals m_i cofinal in k, and labels q_i<r, such that d(x,y)=q_i for x∈B_i,y∈B_j,x<y,i≤j. Thus H=union B_i has size k and each x∈B_i sees fewer than t distinct incident labels, all in {q_j:j≤i}.

Proof: the standard end-homogeneous extraction tree selects least representatives and splits remaining branches by the representative's pair color. Level a<k has at most r^|a|≤2^max(aleph_0,r,|a|)<k nodes. At most k representatives are selected below level k; a survivor yields an increasing sequence (a_b:b<k) with d(a_b,a_c)=p_b for b<c. For stage i choose m_i elements of the same p-label in a bounded part of the remaining index tail. The tail has size k and r<k, so some fiber has size >m_i (else r*m_i<k). Its first m_i elements are bounded by the next element. At every stage i<t the supremum of earlier bounds is <k. This proves the decomposition and the local degree bound.

Consequently for any PCF scale (f_x:x<L) in product_{i<t} k_i with k_i regular increasing cofinal in k, the comparison d(x,y)=Gamma(x,y)=sup{i<t:f_y(i)≤f_x(i)} (sup empty=0) admits H of size k on which each x has a uniform cutoff b_x<t for comparisons with all other members of H. The cutoffs may vary with x. No construction can rely on an unbounded star of Gamma labels in every k-sized H. The restriction r<k is essential: label pairs x<y by an injection of y into k evaluated at x; any H of size k has an element with ≥t predecessors, hence ≥t incident labels.

## 2. Universal equality gate

For arbitrary pair labels d:[L]^2→D and g:[D]^2→omega with no nonzero monochromatic triangle, extend g to the diagonal by zero. For x<y<z write a=d(x,y), b=d(y,z), e=d(x,z). Define C as follows (all nonzero tags disjoint and countably encodable):

- if a=e and g(a,b)>0: (L,g(a,b));
- if b=e and g(a,b)>0: (R,g(a,b));
- if a=b≠e: M;
- otherwise zero.

**Theorem (ZFC).** For arbitrary d, C has no nonzero monochromatic quadruple.

Proof: let w<x<y<z and p=d(w,x),q=d(x,y),r=d(y,z). If all four triples have the same L color, d(w,y)=p; the triples wxy,xyz,wyz give g(p,q)=g(q,r)=g(p,r)>0. For the same R color, d(x,z)=r; triples wxy,xyz,wxz give the same forbidden g-triangle. If all four have M, wxy and xyz force p=q=r and d(w,y)≠p, while wyz forces d(w,y)=r. Contradiction in each case. No scale or tree coherence is assumed.

## 3. Positive control for Gamma

Suppose g witnesses t ↛ (t,(3)_omega)^2, and set d=Gamma. The construction defeats every end-homogeneous block system from section 1, of size k. Its block labels q_i must form an unbounded set in t; otherwise for some b<t all pairwise Gamma values are ≤b, so evaluation at b+1 is strictly increasing on H, injecting k into k_(b+1)<k. Regularity of t gives t distinct labels, hence g(q_i,q_j)>0 for some i<j. One element x of B_i and two y<z of B_j give (a,b,e)=(q_i,q_j,q_i), a nonzero L color. This positive control is not a proof for arbitrary H of size k: extraction in section 1 starts with L vertices.

## 4. Exact canonized test on any H of size k

For arbitrary d:[L]^2→r, r<k, any H of size k contains successive blocks B_i, i<t, of cardinalities m_i increasing cofinally to k, with each block internally d-monochromatic with label v_i, and each cross-product B_i×B_j d-monochromatic with label u_ij. To prove this, restrict H to order type k and choose m_i≥max(t,r,sum_{j<i} L_j), L_i=(2^m_i)⁺<k, cofinal in k. Split into consecutive blocks of sizes L_i. Thin each block to L_i elements with constant type toward the union of all earlier original blocks (at most 2^m_i types). Next thin each to L_i elements with a constant profile of its colors to the already thinned later blocks (at most r^t≤2^m_i types). Cross-products are now constant. Classical Erdős–Rado, (2^m_i)⁺→(m_i⁺)^2_{m_i}, provides the internal d-monochromatic sets of size m_i. This works inside any H of size k, unlike section 1.

Assume each B_i has at least three elements. The union of a canonical block system is C-zero iff both of these exact matrix conditions hold:

(A) for every i<j, g(v_i,u_ij)=g(v_j,u_ij)=0 (diagonal convention);
(B) for every i<j<l, the triple of labels (u_ij,u_jl,u_il) yields zero under the equality-gate rule in section 2.

Indeed triples in one block have all labels equal. Triples using two blocks have labels (v_i,u_ij,u_ij) or (u_ij,v_j,u_ij), so condition A is necessary and sufficient. Triples from three blocks are exactly condition B. Therefore the full zero-avoidance problem for this gate is equivalent to excluding these bad matrices on cofinally large ordered blocks.

For d=Gamma, evaluation at v_i+1 shows |B_i|≤k_(v_i+1), hence the internal labels v_i eventually exceed every fixed bound in t. A sufficient bridge property for d is: every canonical block system of this size has a set J⊆t of size t on which u_ij belongs to {v_i,v_j} for every i<j in J. Under P(t) this forces a g-positive pair of internal labels among J and violates A. The bridge property is NOT established, and is stronger than needed. The exact target is exclusion of bad matrices satisfying A and B.

## 5. Scale-level counterexample to the general equality-gate claim

Assume t>2^aleph_0 and let g:[t]^2→omega have no nonzero monochromatic triangle. A zero-star center r*<t with t later zero neighbors exists: otherwise regularity permits recursively choosing t vertices avoiding the <t zero neighbors of every preceding vertex, contradicting classical Erdős–Rado at (2^aleph_0)⁺. Choose an increasing cofinal sequence (r_j:j<t) of such later neighbors, so g(r*,r_j)=0.

Take a standard scale product of strictly increasing regular k_i>t cofinal in k (discard a bounded initial segment if necessary and reindex; assume the product admits a scale of length L). Choose m_j=k_(r_j). Construct an increasing modulo bounded sequence (h_(j,a):j<t,a<m_j), lex ordered by (j,a), of order type k. At coordinate i≤r*, give every function value 0. At i>r*, let ell_(j,i)=m_j if i>r_j, otherwise 1. Set b_(j,i)=ordinal sum_{l<j} ell_(l,i), and set

h_(j,a)(i)=b_(j,i)+a if i>r_j, and b_(j,i) otherwise.

All values lie below k_i: each active m_j<k_i, and regularity k_i>t bounds the ordinal sums of t many summands of size <k_i. For j<l, every h_(j,a) is pointwise strictly below h_(l,b) at i>r*, and equal at i≤r*. For a<b in the same block j, their values are equal at i≤r_j and strictly ordered at i>r_j. Thus their Gamma values are exactly

- r_j for pairs in block j;
- r* for pairs from distinct blocks.

The initial sequence is strictly increasing modulo bounded. Append a tail of any existing cofinal scale in this product: each h is eventually strictly dominated by a scale function, and the sup of the k witnessing indices is below regular L. Starting strictly past that sup makes the concatenated sequence a scale of length L, since k+L=L as ordinals. The initial segment H of k functions consists of the desired blocks.

This H is C-zero: for one block, labels are all equal; for two blocks, the only different labels are r* and r_j with g(r*,r_j)=0; for three blocks, all labels equal r*. The exact bad-matrix conditions hold. This disproves the claim that scale axioms alone guarantee the equality gate's zero avoidance, even when g witnesses P(t). It does NOT refute a carefully selected scale, subscale, stronger labels, or another triple construction. In particular the bad initial segment can be discarded in this example.

## 6. Evidence and next increment

The companion finite checker was executed in Python: all 18,225 admissible g/d assignments (25 triangle-gate colorings of a three-element label set × 729 labelings of four vertices) satisfy the universal quadruple gate. A raw adjacent-label orientation lift without the equality condition fails on 24 assignments. A finite separated scale-block model has 9 vertices, all 84 triples zero, and passes an independent positive control for the end-homogeneous block pattern. These tests establish no infinite claim.

Next attack: use a carefully selected scale or additional comparison labels that rule out exact bad matrices A/B on k-sized sets, rather than treating unbounded local Gamma oscillation or bare eventual domination as sufficient. Investigate scale goodness, coherence of covering matrices, and minimal-walk transformations in this precise setting. Check that any new construction addresses k-sized sets, not merely L-sized sets. The pair witness P(t) itself remains an unconditional obstacle at t=aleph_(omega+1).

Sources: corrected problem https://erdosproblems.ai/wiki/problems/set_theory/E1218 ; stepping-up https://www.erdosproblems.com/1167 ; pair problem https://www.erdosproblems.com/1168 ; Garti–Hayut–Shelah https://arxiv.org/abs/2502.16625 ; Eisworth https://arxiv.org/abs/1001.0194 ; scale comparison https://www.impan.pl/shop/en/publication/transaction/download/product/89088 ; strong-coloring context https://doi.org/10.1017/bsl.2020.26 (also https://www.cambridge.org/core/journals/bulletin-of-symbolic-logic/article/strong-colorings-over-partitions/B263075E070C1ADB33C37AD2F609C54C). None is cited as already proving the exact new statements. Historical novelty not established.
