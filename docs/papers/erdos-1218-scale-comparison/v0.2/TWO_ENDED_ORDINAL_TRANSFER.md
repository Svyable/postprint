# Two-ended lifting and an ordinal stepping-up criterion

2026-11-27. Written author proof candidates, not independently reviewed, Lean-verified, or established novel. This note records a sufficient implication, not a solution of corrected Erdős 1218 or 1168. Upstream PR #8492 and Postprint v0.1 are unchanged.

Let k be a singular strong-limit cardinal, t=cf(k), and L=k⁺. Let (k_i:i<t) be strictly increasing infinite cardinals cofinal in k. The corrected 1218 target under GCH is L ↛ (k,(4)_omega)^3 at k=aleph_(omega_(omega+1)), with t=aleph_(omega+1). We seek the stronger ZFC relation.

## 1. Local boundedness of arbitrary k-valued labels

**Theorem A.** For every d:[L]^2→k there is H⊆L of size k such that for each x∈H, the set {d({x,y}):y∈H−{x}} is bounded in k. The same holds simultaneously for any family of fewer than t such labelings.

Proof: compress labels by r(x,y)=min{i<t:d(x,y)<k_i}. The range of r is t<k. Apply the local-label canonization lemma of PCF_EQUALITY_GATE.md to obtain H of size k on which each vertex sees fewer than t distinct r-labels. For completeness, end-homogeneous extraction yields an increasing sequence (a_b:b<k) with r(a_b,a_c)=p_b for b<c. The partition tree has at most 2^max(aleph_0,t,|b|)<k nodes per level b<k, so only k representatives are selected; a surviving vertex supplies such a branch. Recursively choose successive bounded index blocks of sizes m_i cofinal in k, each with constant p-label. At each stage a remaining index tail has size k and t<k classes; some class has size >m_i (else the tail has size ≤t*m_i<k). Its first m_i elements form a bounded set, and recursion of length t is legitimate. In the union of these blocks, a vertex in block i sees only labels from blocks j≤i, fewer than t. Regularity of t bounds these ranks by b_x<t; hence d(x,y)<k_(b_x)<k for all y in H other than x. For a family of <t labelings, first take the pointwise supremum of their ordinal values, which remains <k.

**Theorem B.** For any d:[L]^3→k there is H of size k such that for every pair x,y in H the set of d-values on triples containing x,y and contained in H is bounded in k. Again the result holds simultaneously for fewer than t labelings.

Compress d to r:[L]^3→t as above. Triple end-homogeneous extraction (NECESSARY_PAIR_RELATION.md) gives increasing (a_b:b≤k) such that r(a_b,a_c,a_e)=r(a_b,a_c,a_k) for b<c<e<k. Define f(b,c)=r(a_b,a_c,a_k) on [k]^2. Apply the block canonization in section 3 below to f (no triangle gate required). Obtain successive blocks B_i of sizes increasing cofinally to k with constant pair labels within each block and on each cross-product. Put H={a_b:b in the union of B_i}. For a fixed pair a_b<a_c in H, with b in block i, c in block j, the rank of a triple containing this pair equals f(b,c) when the third index is after c, f(b,e) if the third index e lies between b and c, and f(e,b) if e<b. By block canonization all those possibilities depend on at most j+1 block indices and a finite case distinction, giving <t labels. Regularity bounds them in t and thus the original labels in k. Pointwise supremum handles <t labelings.

These are no-go results for proofs demanding k distinct labels at a vertex (pairs) or at a fixed pair (triples) inside every k-set. They are not general positive partition relations for countably colored triples and do not rule out label-sensitive tests on bounded sets. No generalization to arbitrary finite arity is asserted here.

## 2. Universal two-ended lift

Let d:[L]^2→D be any pair labeling; D need not be ordered. Let g:[D]^2→omega have no nonzero monochromatic triangle, extended symmetrically by g(a,a)=0. For x<y<z write a=d(x,y), b=d(y,z), e=d(x,z). Define C(x,y,z) by

- (L,g(a,e)) if g(a,e)>0;
- (R,g(e,b)) otherwise if g(e,b)>0;
- zero otherwise.

Tags L and R have disjoint ranges, so this is a countable coloring. If four vertices form a nonzero monochromatic L-quadruple, the three triples containing its minimum yield a monochromatic triangle among the three outgoing d-labels. For an R-quadruple the three triples containing its maximum yield such a triangle among the three incoming labels. A repeated label cannot have a positive g-edge. Thus no nonzero monochromatic quadruple is possible.

C-zero on a set is equivalent to every vertex's outgoing label set and every vertex's incoming label set being g-zero; the outgoing and incoming sets are treated separately. In contrast to the equality gate, this tests endpoint comparisons even when all three labels differ. For example a pair of different labels at the minimum or maximum can trigger the rule without an equality condition.

## 3. Canonization lemma for any k-sized set

Given d:[H]^2→r with |H|=k and 1≤r<k, thin H to order type k. Choose infinite m_i≥max(t,r,sum_{j<i}(2^m_j)⁺) increasing cofinally in k and let L_i=(2^m_i)⁺<k. Successively partition into original blocks of size L_i. Thin each original block to a set of size L_i having constant type to all earlier original blocks; there are ≤r^m_i≤2^m_i types. On every earlier vertex x, the color to the thinned block j is now constant. Thin each block again to a size L_i set of vertices with constant profiles of these colors toward all later thinned blocks; there are ≤r^t≤2^m_i profiles. All cross-products are constant. By classical Erdős–Rado (2^m_i)⁺→(m_i⁺)^2_{m_i}, take B_i of size m_i internally homogeneous. Denote internal labels by v_i and cross-labels for i<j by u_ij. No hypothesis about triangle avoidance is needed.

For a two-ended lift, the union of such a block system (with at least three vertices per block) is C-zero if and only if both of these sets of labels are g-zero for every i:

R_i={v_i}∪{u_ij:j>i}, and
C_i={v_i}∪{u_ji:j<i}.

Proof: for fixed row i, take the minimum vertex from B_i and other vertices from later blocks or one additional vertex from B_i; these triples test every pair of distinct row labels. Analogously for each column using a maximal vertex in B_i. Conversely each endpoint test in any triple uses two labels from the corresponding row or column. Triples in a single block have equal labels and receive zero. This is an exact matrix characterization.

## 4. Constructive ordinal transfer theorem

**Theorem C (ZFC implication).** If there exists an ordinal alpha<t with t ↛ (alpha,(3)_omega)^2 in the ordinal sense (no zero homogeneous subset of order type alpha, no nonzero monochromatic triangle), then L ↛ (k,(4)_omega)^3. Here the source and the desired conclusion have cardinal targets, while alpha specifies order type. No scale, square, GCH, or other additional assumption is used in the implication.

For each z<L choose an injection e_z:z→k, possible since |z|≤k. Set d(x,z)=min{i<t:e_z(x)<k_i}. This gives uniform local smallness: |{x<z:d(x,z)≤i}|≤k_i for every z and i. Use the pair witness g on t in the two-ended lift of section 2. Quadruple exclusion is automatic.

Suppose there is a C-zero H of size k. Canonize d on H as in section 3. For every i<j and a fixed z∈B_j, every x∈B_i has d(x,z)=u_ij, so m_i=|B_i|≤k_(u_ij). Consequently for each b<t, eventually in i all u_ij for j>i exceed b. Let S_i={u_ij:j>i}. These nonempty row sets are g-zero by the lift, so each has size <t and is bounded in t (a t-sized set would contain order type alpha). Their minima tend cofinally to t by the preceding uniform bound.

Recursively select i_xi for xi<t in strictly increasing order so that min S_(i_xi) exceeds the supremum of all S_(i_eta), eta<xi. Regularity of t and the eventual lower bound on row minima permit every stage. Thus these chosen row sets lie in successive disjoint ordered ranges. For any beta<t, choose j above all i_xi with xi<beta, possible by regularity. The column labels {u_(i_xi,j):xi<beta} form a strictly increasing set of order type beta. They are g-zero by the column gate, since choosing x and y in distinct earlier blocks and z in B_j tests their two incoming labels. Taking beta=alpha contradicts the hypothesis. QED.

The proof more generally gives: if g witnesses merely t ↛ (t,(3)_omega)^2 and the two-ended lift with the locally small d above fails zero avoidance, then g has zero homogeneous sets of EVERY ordinal order type beta<t. This is a concrete stronger structural condition on bad auxiliary pair witnesses, not a proof that all pair witnesses are bad. We do not know here whether the strengthened ordinal premise holds at t=aleph_(omega+1), even under GCH. Since the ordinal premise implies the cardinal negative pair relation in 1168, a general ZFC proof of it would be stronger than that already open question.

## 5. Boundary checks and compactness criterion

The obvious smaller-cardinal antecedent does not work in the intended GCH regime. Indeed if mu is infinite strong limit and r<mu, end-homogeneous extraction for g:[mu⁺]^2→r gives (a_i:i≤mu) with g(a_i,a_j)=p_i for i<j≤mu. If there are no nonzero monochromatic triangles then a fixed nonzero p-label can occur at most once before the terminal vertex, since two occurrences together with the terminal vertex would make a forbidden triangle. Delete at most r representatives. The remaining initial representatives have order type mu, and the terminal vertex extends this zero set to order type mu+1. Thus mu⁺→(mu+1,(3)_r)^2, in the ordinal-target sense, for such r. In particular under GCH with mu=aleph_omega, any usable alpha must exceed aleph_omega+1 as an ordinal, not merely have cardinality aleph_omega. This note does not determine the status for alpha=mu+2 or larger ordinals.

Another sufficient test concerns finite row variation. If g witnesses t ↛ (t,(3)_omega)^2, a bad canonical matrix cannot have t many finite outgoing row sets S_i. Otherwise choose t of these with successive disjoint ordered ranges as above. For every finite set of rows a sufficiently late column gives a zero-compatible selection from the finite row domains. The product of these nonempty finite discrete sets is compact in ZFC; the closed constraints requiring g=0 for every pair of selected values have the finite intersection property. Their joint intersection yields a g-zero transversal of cardinal t, contradiction. In fact the same argument works if t many row domains can be made compact with the zero constraints closed. This is a conditional construction objective: force t finite (or suitably compact) row domains in every hypothetical bad matrix. It does not show that locally smallness alone forces finite row domains. The row selections can require genuine unbounded combinatorial complexity.

## 6. Verification

Local execution of check_two_ended.py with Python 3: 18,225 exhaustive four-vertex (g,d) assignments satisfy the universal quadruple gate; 18,225 three-block matrix assignments checked against actual triples, of which 2,553 are zero and all match the exact row/column criterion. Finite sanity checks only. The cardinal arguments have not been independently reviewed or checked in Lean.

Literature context: Erdős 1218 https://erdosproblems.ai/wiki/problems/set_theory/E1218 ; 1168 https://www.erdosproblems.com/1168 ; Garti–Hayut–Shelah, arXiv:2502.16625v2, June 25 2026, https://arxiv.org/html/2502.16625v2, especially introduction and Theorem 0.1 (the cardinal same-target relation and consistency results, not the stronger ordinal premise here). Locally small colorings occur in Lambie-Hanson and Rinot, Knaster and friends III: Subadditive colorings, https://arxiv.org/abs/2106.10730 ; the rank map in this note uses only arbitrary local injections, not subadditivity or a square principle. No assertion that these papers contain the exact transfer theorem or that its historical novelty is established.

Next attack: determine the ordinal pair-relation boundary between mu+1 and mu⁺ for mu=aleph_omega (first verify known theorems), or construct a locally small label system with a provable bounded-row compactness property. Focus on explicit zero-matrix exclusion, not more untested scale templates.
