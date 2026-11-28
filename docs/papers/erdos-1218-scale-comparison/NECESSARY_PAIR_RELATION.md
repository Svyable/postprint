# Necessary pair relation for corrected Erdős 1218

2026-11-27. Research-only written proofs; not kernel-checked or independently reviewed. No novelty claim and no solved status. This note extends README.md; it does not change the upstream PR #8492.

Let k be a singular strong-limit cardinal, t=cf(k), and L=k⁺. For a resource s let P(s) abbreviate s ↛ (s,(3)_omega)^2, and let T(k) abbreviate k⁺ ↛ (k,(4)_omega)^3.

## Theorem A (ZFC)

T(k) implies P(k), and P(k) is equivalent to P(t).

### End-homogeneous extraction

For any c:[L]^3→r where 1≤r<k, construct a partition tree of subsets of L. At each node at depth a select its least element x_a, remove it, and partition the remaining elements according to the vector (c({x_b,x_a,y}):b<a) over the previously selected branch representatives. At limit depths take nonempty intersections along paths. For any a<k the possible path codes number at most 2^max(aleph_0,|r|,|a|)<k (all vector coordinates together have cardinal at most max(aleph_0,|a|)). There are at most k representatives selected below level k. Choose x_k outside these representatives and follow its branch. Then for i<j<l<k, c({x_i,x_j,x_l})=c({x_i,x_j,x_k}).

Given a witness c for T(k), put f({i,j})=c({x_i,x_j,x_k}). A nonzero monochromatic f-triangle, together with x_k, gives a monochromatic c-quadruple by end-homogeneity. A k-sized f-zero set yields a k-sized c-zero set. Hence P(k).

### Cofinality transfer, forward

Given f:[k]^2→omega witnessing P(k), recursively select a strictly increasing cofinal sequence of infinite cardinals (m_i:i<t), with m_i≥t and m_i≥sum_{j<i} L_j where L_i=(2^m_i)⁺. Strong limit and cofinality ensure all these choices and L_i<k. Partition k into A_i of size L_i. Set E_i=union_{j<i} A_j.

For each i independently choose A_i'⊆A_i of size L_i on which the type y↦(f({y,x}):x∈E_i) is constant. There are at most 2^m_i types and L_i is regular. Thus for i<j and x∈A_i', the function r_j(x)=f({x,y}) for y∈A_j' is well-defined. For each i choose A_i''⊆A_i' of size L_i on which x↦(r_j(x):i<j<t) is constant; there are at most omega^t≤2^m_i profiles. Cross colors on A_i''×A_j'' are now constant.

By classical Erdős–Rado, (2^m_i)⁺→(m_i⁺)^2_{m_i}. Choose B_i⊆A_i'' of size m_i homogeneous in color zero (all nonzero monochromatic triangles are forbidden). Define g({i,j}) as the cross color on B_i×B_j. Any nonzero g-triangle gives a forbidden f-triangle by choosing one element per block. A t-sized g-zero set I is unbounded in t, so union_{i∈I} B_i is f-zero and has size k. Contradiction. Hence g witnesses P(t).

### Cofinality transfer, reverse

Partition k into t blocks each of size <k. Given a witness g for P(t), color within blocks zero and across distinct blocks by g. A nonzero triangle projects to three blocks; a zero set meets fewer than t blocks, hence has size <k. This proves P(k).

## Consequence for the exact problem

For k=aleph_{omega_{omega+1}}, t=aleph_{omega+1}. Conditional on k being strong limit, a ZFC proof of corrected 1218 therefore implies the negative pair relation in Erdős 1168, not merely a solution to the difficult stepping-up case of 1167. Under GCH the pair premise holds classically, but outside GCH the pair problem is open in general. Do not claim that an unconditional proof of 1218 alone implies unrestricted 1168 without removing the strong-limit hypothesis. Conversely P(t) plus the relevant negative stepping-up implication gives T(k), since k⁺≤2^k.

## Theorem B (small pair-label obstruction)

Suppose k is singular strong limit, t=cf(k), 1≤r<t, d:[k⁺]^2→r, and c({a,b,z})=Phi(d({a,b}),d({a,z}),d({b,z})) for a<b<z, where Phi:r^3→omega. Then c cannot witness T(k).

To see this, apply the analogous partition tree to d: at depth a remove the least representative x_a and split by d({x_a,y}); level a has at most r^|a|≤2^max(aleph_0,|r|,|a|)<k nodes. An element survives all levels below k, so obtain an increasing branch of length k+1 with d({x_i,x_j}) depending only on i for i<j. As r<t, one label occurs on k branch representatives. All pairs in that set have that label. All triples have color Phi(v,v,v), and if c forbids nonzero monochromatic quadruples this color must be zero.

In particular, finitely or countably many pair labels whose combined range has cardinal <t cannot suffice. The bound is on the combined range, not the number of labels alone. Under GCH countably many binary labels are covered because 2^aleph_0<t. This does not exclude general PCF-based constructions using at least t labels, nor arbitrary triple colorings.

## Sources and limitations

- Corrected statement and historical note: https://erdosproblems.ai/wiki/problems/set_theory/E1218 (accessed 2026-11-27).
- Negative stepping-up problem: https://www.erdosproblems.com/1167.
- Pair problem: https://www.erdosproblems.com/1168.
- Related recent paper: https://arxiv.org/abs/2502.16625 (consistency results, not a ZFC proof).
- Related block canonization for two colors and another target: https://erdosproblems.ai/wiki/research/erdos_1219/connections. The simultaneous type/profile proof above is written explicitly for countably many colors and triangle targets.
- Classical pair Erdős–Rado theorem and end-homogeneous tree method are standard; historical novelty of the specialization not assessed.
- Theorem A supplies a necessary condition, not a full proof of 1218. No Lean verification, no independence result, no upstream changes.
