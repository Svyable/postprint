# Full trichotomy obstruction and structural refinements

2026-11-27. Written proof candidates; not independently reviewed, Lean-verified, or established novel. Extends UNIVERSAL_GAMMA_THRESHOLD.md and GAMMA_FAILURE_SET_EXTENSION.md. Corrected 1218 remains open; upstream PR #8492 unchanged.

Let k be singular strong limit, t=cf(k), L=k⁺. Fix a product of strictly increasing regular k_i>t cofinal in k that admits a scale of length L under eventual strict domination. For x<y let S(x,y)(i) record the comparison of f_x(i) and f_y(i) as -1,0,1.

## Theorem 1: exact uniform full-trichotomy threshold

For infinite r<k, if t≤2^r, a single template on three pairwise S profiles works on every scale in the product. If t>2^r, a single scale defeats every such template with at most r colors on every ordinal tail. The hostile scale is independent of r.

Positive direction: recover the supremum of the weak-domination failure set from S and apply the positive Gamma-template theorem in UNIVERSAL_GAMMA_THRESHOLD.md.

Negative direction: define E_a(i)=0 for i≤a and -1 for i>a. For every triple of adjacent cutoffs r0,r1,r2<t prescribe four functions h_j(i)=|{l<j:r_l<i}|, j<4. For a<b<4, their pair profile is E_min{r_l:a≤l<b}. Each coordinate is nondecreasing in vertex order and the group is eventually strictly increasing. In particular increasing cutoffs give left projections, decreasing cutoffs right projections, and constant cutoffs constant pair labels. Within a group equality at a coordinate entails equality at all earlier coordinates.

For a putative full-profile template Psi define Phi(a,b,e)=Psi(E_a,E_b,E_e). If Psi forbids nonzero monochromatic quadruples on all projection groups, constant groups force Phi(a,a,a)=0. For a<b define q({a,b})=(Phi(a,b,a),Phi(b,a,a)), with zero vector distinguished. A q-monochromatic triangle a<b<c with a nonzero first component produces a forbidden quadruple on increasing cutoffs a,b,c. A nonzero second component does so on decreasing cutoffs c,b,a. Thus q has no nonzero monochromatic triangle. Only two components are needed, rather than the earlier four.

Since t>2^r, some s has t later q-zero neighbors: otherwise recursively choose t vertices avoiding the <t zero neighborhoods of all previous vertices and apply classical Erdős–Rado (2^r)⁺→(r⁺)^2_r. Enumerate a cofinal set J of those neighbors increasingly as r_j, j<t.

For every possible s,J prescribe a separated group with successive blocks B_j of size m_j=k_(r_j), internally E_(r_j), cross-block E_s. At i≤s all values are 0. For i>s set ell_(j,i)=m_j if i>r_j and 1 otherwise; b_(j,i)=ordinal sum_{l<j} ell_(l,i). Give member a<m_j value b_(j,i)+a if i>r_j, otherwise b_(j,i). Regularity and k_i>t bound the whole coordinate range below k_i. Across blocks values are strictly increasing above s, equal through s; within blocks strictly increasing above r_j, equal through r_j. Equality entails equality at earlier coordinates. The group has size k. Every triple tests Phi(r_j,r_j,r_j), Phi(s,s,s), Phi(s,r_j,s), or Phi(r_j,s,s), all zero for the selected J.

At most 2^t<k groups are required, with bounded ranges at each coordinate. Assemble the packet by translating groups into disjoint successive ordinal intervals at sufficiently large coordinates (where k_i exceeds the number of groups), leaving earlier coordinates unchanged. Translation preserves strict order and equality within groups. The packet is eventually strictly increasing and has cardinal k. Translate repeated packets by dominating anchors as in UNIVERSAL_GAMMA_THRESHOLD.md. Every tail contains a complete packet, which is independent of Psi and r. Any template either fails the quadruple gate or has a k-sized separated zero group. QED.

This also covers coordinatewise order-invariant templates depending on the weak order type of the three actual values at each coordinate, since that type is determined by the three profiles. It does not exclude actual-value-sensitive or index-dependent rules, special scales, or sparse subscales.

## Theorem 2: tree-like hostile scales

Pass to a sufficiently fast-growing cofinal subsequence of the original product so |prod_{j<i} k_j|<k_i for all i<t. This is possible recursively: at each i<t all earlier chosen cardinals are bounded in k, and strong limit bounds their product below k. Choose a later coordinate exceeding that product. Restriction of a scale to cofinal coordinates preserves eventual strict increase and cofinality (extend a function on the subsequence by zero elsewhere).

Build the hostile scale on this product. Choose nonzero tau_i<k_i and injective e_i:prod_{j<i} k_j→tau_i. Replace f_x(i) by h_x(i)=tau_i*f_x(i)+e_i(f_x restricted to i), using ordinal operations. Values remain below the infinite initial ordinal k_i. Strict comparisons at any coordinate are preserved, since codes are <tau_i. Also h_x(i)≥f_x(i), so cofinality and eventual increase survive. Equality of h_x(i),h_y(i) forces equal original values and prefix codes, hence equal original prefixes and equal recoded prefixes. Thus the scale is tree-like.

On every prescribed group original equality at i entails equal prefixes, so recoding preserves equality there. It preserves strict comparisons everywhere. Hence all complete prescribed S profiles survive and the packet proof still works. This establishes existence on a suitable scale product, not hostility of every tree-like scale.

## Theorem 3: conditional preservation of goodness on a club

Use definitions in which a limit b of cofinality >t is good if a cofinal A⊆b and common cutoff i0<t make the functions indexed by A pointwise strictly increasing for i≥i0. Very good means A can be club. A scale is (very) good if this holds at all points of cofinality >t in some club of L. We do not assert the existence of such scales in ZFC.

If the input scale is (very) good, choose anchor indices eta_alpha strictly increasing and continuous at nonzero limit stages. At successor alpha+1 choose eta_(alpha+1) large enough to eventually strictly dominate every function inserted in the preceding packet, and at least alpha+1. At limit alpha take eta_alpha=sup_{b<alpha}eta_b<L. This anchor dominates each earlier packet by its immediate successor anchor. Prepend the actual original anchor f_(eta_alpha) to the packet; translate local values by f_(eta_alpha)(i)+(1+p(i)), so packet members strictly exceed the anchor everywhere and prescribed profiles survive. With d<L the common extended packet length (cardinality k), the output scale has length d*L=L, and the anchors are at indices d*alpha. Both alpha↦eta_alpha and alpha↦d*alpha are continuous strictly increasing cofinal maps.

At a limit alpha with cf(alpha)>t and eta_alpha in the original good club, choose an original good cofinal subset A of eta_alpha. Interleave cf(alpha) many anchor indices eta_(b_j) with a_j<a'_j from A such that a_j<eta_(b_j)<a'_j<a_(j+1), cofinally. Eventual increase gives individual cutoffs for f_(a_j)<f_(eta_(b_j))<f_(a'_j). Regularity of cf(alpha)>t yields a cofinal subsequence with one common cutoff; together with the good point's cutoff this witnesses pointwise strict increase among the chosen anchors. Their new indices d*b_j are cofinal in d*alpha, making d*alpha good. If A is club, intersect A with the club of anchor indices below eta_alpha, and transfer via the two normal maps; the original common cutoff works directly and the transferred set is club. Thus d*alpha is very good in that case.

The preimage of the original good club under eta is club, and its image under alpha↦d*alpha is club in L. Corresponding nonzero limit indices have equal cofinalities. Thus the output scale is (very) good on a club. Optional tree-like recoding preserves all strict coordinatewise comparisons and hence goodness. This does not prove that any good scale exists, nor exclude specially selected good scales.

## Verification and provenance

The companion check_trichotomy_packets.py was executed locally: 27 projection groups, all 19,683 three-color assignments to nine triple patterns, 185 surviving quadruple gates, seven zero-star controls. Finite prefix recoding tested on 22 functions with 133 split old equalities, preserving projection-group profiles. Finite checks are not infinite proof verification.

Sources for terminology: https://doi.org/10.1016/j.apal.2015.05.004 ; https://home.mathematik.uni-freiburg.de/maxwell/goodscalesandnoncompactness-revised1.pdf ; https://home.mathematik.uni-freiburg.de/maxwell/paper38.pdf . Corrected target: https://erdosproblems.ai/wiki/problems/set_theory/E1218 . Historical novelty of exact statements unassessed.
