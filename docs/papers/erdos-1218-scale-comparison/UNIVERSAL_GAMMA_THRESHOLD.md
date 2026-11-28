# Exact threshold for uniform three-Gamma triple templates

2026-11-27. Author-checked written proof candidate, finite local regression; not Lean-verified, independently reviewed, or established novel. No solution of corrected 1218. Extends PCF_EQUALITY_GATE.md; upstream PR #8492 unchanged.

Let k be singular strong limit, t=cf(k), L=k⁺. Fix a product of strictly increasing regular k_i>t (i<t), cofinal in k, that admits a scale of length L under eventual strict domination. For any such scale define Gamma(x,y)=sup{i<t:f_y(i)≤f_x(i)} for x<y<L (sup empty=0). A uniform comparison template is C(x,y,z)=Phi(Gamma(x,y),Gamma(y,z),Gamma(x,z)) for x<y<z, with a distinguished zero and at most r colors, r infinite.

**Theorem (ZFC).** If t≤2^r, a fixed template works on every scale in the product: no nonzero monochromatic quadruple and no zero homogeneous set of size k. If t>2^r, there is a single scale on which no such template works on any ordinal tail. The hostile scale can be chosen independently of r (simultaneously defeats all infinite r satisfying t>2^r). This is an exact threshold for existence of a template uniformly over scales, not a theorem about existence on a specially selected scale/subscale. The latter problem remains open in the hard regime.

## Positive direction

Use the equality gate of PCF_EQUALITY_GATE.md, allowing r colors instead of omega. Inject t into 2^r and color distinct pairs of labels by their first differing coordinate (reserve zero for equality). This g is nonzero on all distinct pairs and has no nonzero monochromatic triangle. The universal quadruple gate is unchanged; finitely many tags leave r colors.

Any k-sized zero set would contain an ordered block system with cofinally increasing sizes and internally constant Gamma v_i and cross-constant Gamma u_ij, by the block canonization in that note (the pair labels range in t<k). On triples using two blocks the zero condition requires g(v_i,u_ij)=g(v_j,u_ij)=0, so v_i=u_ij=v_j for all i<j. Yet |B_i|≤k_(v_i+1) by strict increase of the functions at coordinate v_i+1. Cofinal block sizes rule out one common v_i. Contradiction.

## Negative direction, part 1: finite projection tests force a pair constraint

For every ordered list of three labels (r0,r1,r2) in t, make two four-function groups:
L: Gamma(x_a,x_b)=r_a for 0≤a<b≤3;
R: Gamma(x_a,x_b)=r_(b-1) for 0≤a<b≤3.

At each coordinate i, the L group orders its four vertices by starting with vertex 3 and inserting a=2,1,0 at the end if i≤r_a and at the beginning otherwise. Give each vertex its rank 0..3 in that order. Thus for a<b, f_b(i)≤f_a(i) iff i≤r_a. For R start with vertex 0 and insert b=1,2,3 at the beginning if i≤r_(b-1), at the end otherwise. Again assign ranks. The functions in each group are eventually strictly increasing in vertex order, and have exactly the required Gamma values.

If a scale contains these projection groups, a template forbidding nonzero homogeneous quadruples must have Phi(a,a,a)=0 for all a (use constant-label group). For a<b define the vector pair coloring

q(a,b)=(Phi(a,b,a), Phi(b,a,b), Phi(a,b,b), Phi(b,a,a)).

It has at most r^4=r colors, with all-zero vector distinguished. If a<b<c form a q-monochromatic triangle with any nonzero component, the appropriate projection group (L or R, labels ascending or descending) makes all four triples have that component. This is a forbidden quadruple. Therefore q has no nonzero monochromatic triangle.

When t>2^r, some s has t later all-zero q-neighbors. Otherwise each vertex has fewer than t zero neighbors, and regularity permits recursively choosing t vertices avoiding every earlier zero neighborhood. By classical Erdős–Rado (2^r)⁺→(r⁺)^2_r, there would be a nonzero monochromatic triangle. Contradiction.

## Part 2: separated blocks for every zero star

For each s<t and J⊆(s,t) with |J|=t, enumerate J increasingly as r_j (j<t). Put m_j=k_(r_j). Construct an ordered group of functions h_(j,a) (j<t, a<m_j), with total order type k. For i≤s set all values to zero. For i>s define ell_(j,i)=m_j if i>r_j and 1 otherwise, b_(j,i)=ordinal sum_{l<j} ell_(l,i). Set h_(j,a)(i)=b_(j,i)+a for i>r_j, and b_(j,i) otherwise.

Every coordinate value is below k_i: in the sums, each active m_j<k_i, there are t<k_i terms, and k_i is regular. The full range of each group at each coordinate is bounded below k_i (use the same sum over all j<t). Cross-block functions are strictly ordered at all coordinates i>s and equal below or at s; within block j, functions are equal through r_j and strictly ordered at i>r_j. Therefore Gamma is s across blocks and r_j internally. The group is eventually strictly increasing.

If J consists of all-zero q-neighbors of s, the entire group of k functions is C-zero. Within one block or across three blocks the triple has three equal labels. For two blocks, the triple labels are (r_j,s,s) or (s,r_j,s); both relevant components of q(s,r_j) vanish. This handles every possible Phi, not only the equality gate.

## Part 3: assemble a common packet

The set of all finite projection groups has cardinal at most t, and there are at most t*2^t=2^t separated groups. Thus the collection of all required groups has cardinal sigma≤2^t<k by strong limit. Enumerate the groups in some order of type sigma. Each has order type 4 or k, each coordinate range within a group is bounded below k_i, and each group is internally eventually increasing.

Choose i0<t with k_i>sigma for i≥i0. For each such coordinate, place the groups in successively disjoint ordinal intervals: for group nu choose a bound b_(nu,i)<k_i strictly above every local value, and translate its local values by the ordinal sum of all preceding bounds. Regularity k_i and sigma<k_i ensure each sum and every translated value remain below k_i. At i<i0 leave the values as they were. Translation by a fixed ordinal on the left is strictly increasing in the right operand; equality and order of values inside any group are preserved at every coordinate. Thus all prescribed Gamma values survive. Across groups strict order holds at every i≥i0, hence the resulting packet is eventually strictly increasing.

Its ordinal length delta has cardinal k, hence delta<L. This packet does not depend on Phi or r.

## Part 4: repeat packets cofinally to obtain the hostile scale

Let (f_x:x<L) be an existing cofinal scale on the product. Recursively at stage alpha<L choose an anchor f_(eta_alpha) eventually strictly dominating all functions from earlier packets and f_alpha. There are at most k previously chosen functions; cofinality of the original scale assigns a dominating index to each, and regularity of L=k⁺ bounds the sup of these indices. Choose eta_alpha strictly past them. If cofinality is formulated with nonstrict eventual domination, advancing one more scale index gives strict domination.

Translate the entire common packet by this anchor, coordinatewise: new value at i is f_(eta_alpha)(i)+local packet value. An ordinal sum of two ordinals below infinite initial ordinal k_i remains below k_i. The new packet dominates all previous packets eventually, is internally eventually increasing, and preserves its local Gamma values exactly by strict monotonicity of ordinal addition in the right operand. Every stage dominates f_alpha eventually, so the concatenation is cofinal. Its ordinal length is delta*L=L: for alpha<L each delta*alpha has cardinal ≤k and hence is <L, and the total is at least L.

Every tail of the resulting scale contains a complete packet. If a rule Phi avoids forbidden quadruples on that tail, its projection groups force q triangle-free away from zero, the zero-star lemma yields J, and the packet includes the corresponding separated group of k zero-homogeneous functions. Otherwise a forbidden quadruple already exists. This completes the proof of the negative direction.

## Scope and evidence

- This scale is hostile on every tail, not necessarily every sparse subscale of cardinal L. In particular the theorem does not prove that a specially chosen scale cannot work.
- In the hard regime of 1218, under GCH t=aleph_(omega+1)>2^aleph_0. Hence the axioms of a scale and three scalar Gamma-values alone do not guarantee that a countable template witnesses the target, even when chosen after seeing a scale.
- The positive direction gives the same cofinality threshold as DELTA_CLASSIFICATION.md, now for uniform three-Gamma rules on scales. It does not reduce the number of colors in the original hard case.
- Finite checker check_universal_gamma_packets.py executed locally: all 54 finite projection groups have exactly their prescribed Gamma patterns; exhaustive 32,768 binary template assignments on the 15 relevant triple patterns, 1,521 survive the projection quadruple gate, 16 satisfying the selected zero-star condition all yield a zero separated-block control. These are finite local checks, not infinite verification.
- Novelty of this exact threshold and packet construction not assessed. No proof of the full corrected conjecture, no independence claim, no Lean proof. Next test should address special scale selection or genuinely richer labels (e.g. witnesses to the oscillation rather than its supremum) with explicit exclusion of the bad-block matrix, while preserving the proved quadruple gate. The independent pair-coloring obstacle at t remains.
