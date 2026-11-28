# Hereditary terminal-link density and a direct construction target

2026-11-27. Written author proof, not Lean-verified, independently reviewed, or established novel. Corrected Erdős 1218 remains open; no claim of resolving 1167 or 1168. This note concerns arbitrary colorings rather than a restricted scale template. Upstream PR #8492 unchanged.

Let k be singular strong limit, t=cf(k), L=k⁺. A witness c:[L]^3→omega has no k-sized zero homogeneous set and no nonzero monochromatic quadruple.

## Lemma 1: many end-homogeneous terminal links

For every Y⊆L of size L, all but at most k vertices z∈Y admit A_z⊆Y∩z, of order type k, such that c(x,y,w)=c(x,y,z) whenever x<y<w in A_z. Proof: the partition tree from NECESSARY_PAIR_RELATION.md selects at most k least representatives below depth k (each level has fewer than k possible finite/infinite color profiles by strong limit). Every unselected z determines such an increasing branch of length k, whose representatives precede z. Put f_z(x,y)=c(x,y,z). If c is a witness, f_z restricted to A_z has no nonzero monochromatic triangle (adjoin z using end-homogeneity), and no k-sized zero set (end-homogeneity makes it c-zero). Each k-sized subset of A_z inherits both restrictions.

## Lemma 2: sparse forward degree is impossible for the extracted pair witness

Let f:[k]^2→omega forbid nonzero monochromatic triangles. Suppose every x<k has fewer than k later nonzero neighbors. Then f has a k-sized zero homogeneous set.

Use the two-stage block canonization in NECESSARY_PAIR_RELATION.md: choose increasing infinite m_i≥max(t, sum_{j<i}(2^m_j)⁺), cofinal in k, and successive blocks of size (2^m_i)⁺<k. Thin to constant types toward all earlier original blocks, then constant profiles toward thinned later blocks, each with at most 2^m_i types. The cross-products become constant. Classical Erdős–Rado gives internal homogeneous B_i of size m_i, necessarily color zero. Let g(i,j) be the cross-color. For each i, the set of later j with g(i,j)>0 is bounded in t; otherwise any x∈B_i has at least sup m_j=k forward nonzero neighbors. Recursively choose t indices above the suprema of all previously selected indices' nonzero-neighbor bounds, using regularity of t. Their blocks form a k-sized zero set. QED.

The conclusion holds on any ordered set of order type k by transport. For a pair witness, the set of vertices with k later nonzero neighbors must itself have size k: otherwise remove that smaller set and apply the lemma, thinning to order type k if necessary.

## Theorem: hereditary density in infinitely many individual colors

Assume t>omega. For every Y⊆L of size L, all but at most k z∈Y have an A_z from Lemma 1 such that for every A⊆A_z of size k, infinitely many n>0 satisfy

|{x∈A : |{y∈A:x<y, c(x,y,z)=n}|=k}|=k.

Proof: on A write f=f_z restricted to A. For n>0 let W_n be the vertices with k forward neighbors of color n in A. If the set F={n>0:|W_n|=k} is finite, remove the union of W_n for n∉F, n>0. This removes fewer than k vertices since t>omega. For each remaining vertex the number of forward neighbors with colors outside F∪{0} is <k, again using t>omega. Recolor F as zero and apply Lemma 2: the modified pair coloring retains the nonzero triangle gate, so there is B of size k on which the original f takes only values in F∪{0}. Merge the finitely many nonzero colors, and apply the classical Erdős–Dushnik–Miller theorem k→(k,omega)^2. Its second alternative would give a nonzero monochromatic triangle by finite-color infinite Ramsey; its first gives a forbidden k-sized f-zero set. Contradiction. QED.

In particular any putative witness for which each outer pair (x,z) has fewer than k nonzero middle points fails, and so does any witness with only finitely many colors exhibiting the density in the theorem, on a k⁺-sized set of terminal vertices. The result does NOT assert that every link is triangle-free: only the extracted links on A_z have that property.

Finite nonzero colorings cannot witness at any singular strong limit (including cf k=omega): use Lemma 1 followed by Erdős–Dushnik–Miller and finite Ramsey. Combined with the earlier constructive threshold in DELTA_CLASSIFICATION.md, the minimum infinite-color relaxation is exactly countably many nonzero colors whenever cf k≤2^aleph_0. At the cofinality in 1218 under GCH this does not settle the countable-color case.

## A direct sufficient construction target

For each z<L, choose a pair coloring g_z:[z]^2→omega with no nonzero monochromatic triangle. Set c(x,y,z)=g_z(x,y) for x<y<z. Any nonzero homogeneous quadruple would induce a monochromatic triangle in the link of its largest vertex, so this lift has automatic quadruple exclusion. To finish it suffices to construct the family so that every H⊆L of size k has z∈H and x<y in H∩z with g_z(x,y)>0.

This is a genuine vertex-dependent target; it is not equivalent to unrestricted 1218, since arbitrary quad-safe triple colorings may have triangles in individual links. The density theorem supplies a necessary test for this sufficient subclass too. Local graphs independently chosen to be high chromatic do not automatically eliminate global coherent free sets. Avoid sparse set mappings on pairs and uniform small incoming-label ranges. Study coherent large-degree link graphs using actual prefix values or minimal walks, and explicitly test simultaneous zero avoidance on every k-sized H. No family with the required property has been constructed here.

Finite regression: check_link_lift.py enumerates all 59,049 ternary triple assignments on 5 vertices; 40,725 satisfy the largest-link triangle gate and all avoid nonzero quadruples. There are 11,522 quad-safe assignments outside this link-gate subclass. Also checks 729 pair assignments in an end-homogeneous lift. Executed locally; finite regression is not cardinal proof verification.

Context: https://www.erdosproblems.com/1218 ; https://www.erdosproblems.com/1167 ; https://www.erdosproblems.com/1168 ; https://arxiv.org/abs/2502.16625 ; set mapping background https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/set-mappings-defined-on-pairs/A1991B2B4FA0D6149E39A7750A252D9B . Historical novelty unassessed.
