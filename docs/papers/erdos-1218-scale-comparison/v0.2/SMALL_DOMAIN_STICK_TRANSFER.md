# Small-domain row-transversal elimination from local SCH

2026-11-27. Written proof candidate extending the published stick construction of Garti–Hayut–Shelah (arXiv:2502.16625v2, Lemma 3.2 and Theorem 3.3). The strengthened result below is conditional on local cardinal arithmetic; it is not a resolution of corrected Erdős 1218 or 1168. Independent review, novelty assessment and Lean verification pending.

Let mu be a singular cardinal of countable cofinality, t=mu⁺, and assume 2^mu=t. Choose increasing infinite cardinals mu_n (n<omega) cofinal in mu with mu_n^{++}<mu. Here mu_n^{++} means two cardinal successors, not an exponent. We use the following published free transversal lemma, as stated by Garti–Hayut–Shelah, Lemma 3.2: for regular kappa, E=union_{a<kappa} E_a with |E_a|>kappa, and a set mapping F on E satisfying |F(x)∩E_a|<kappa for each x,a, there is an F-free set meeting every E_a. A free set contains no distinct x,y with x∈F(y). We use it with kappa=mu_n⁺ and disjoint families of candidate domains. It is an external mathematical dependency, not a newly proved lemma here.

## Theorem (local SCH)

There exists g:[t]^2→omega with no nonzero monochromatic triangle and the following strengthened property:

For every family D of mu pairwise disjoint nonempty g-zero sets of size uniformly bounded by some nu<mu, there is b_D<t such that every z≥b_D has a domain A∈D with g(x,z)>0 for every x∈A (and A⊆z).

In particular g has no t-sized zero set (apply the property to mu singleton domains drawn from a hypothetical t-sized zero set). The theorem strengthens the cardinal negative pair relation in a direction tailored to the two-ended matrix criterion.

## Proof

1. Enumerate all families D of mu pairwise disjoint nonempty subsets of t with sizes uniformly bounded below mu. Each family has total underlying union of size mu and is encoded by a sequence of length mu of subsets of size ≤mu, or equivalently by a subset of mu×t of size ≤mu. There are at most t^mu=(2^mu)^mu=t possible families. Use a list (D_eta:eta<t) covering all of them, permitting repeats.

2. Recursively on z<t construct f_n(z)⊆z for n<omega, with |f_n(z)|≤mu_n, and ensure f_n(z) is free for the previously constructed f_n (no distinct x,y in it with x∈f_n(y)). Define g(x,z) for x<z as the least n+1 with x∈f_n(z), or zero if there is none. Thus g-zero on a set means that set is free simultaneously for every f_n.

3. At stage z, eligible demands are those D_eta with eta<z, union D_eta⊆z, and every A∈D_eta internally g-zero under the already defined coloring. There are at most mu such demands. Enumerate them by indices xi<mu; place each demand in the first class n such that xi<mu_n and the common cardinal upper bound on its domain sizes is ≤mu_n. Each class has at most mu_n demands.

4. Fix a nonempty class n and write K=mu_n⁺. For each demand in the class select K⁺=mu_n^{++} of its candidate domains so that all selected domains, including those from different demands, are pairwise disjoint. Do this by recursion of length K⁺: the total number of requested selections is at most mu_n*K⁺=K⁺. At any stage fewer than K⁺ domains have been chosen, each of size ≤mu_n. Their union has size ≤K<mu. Since a demand consists of mu pairwise disjoint sets, fewer than mu of its candidates meet that union, leaving an available one. The selected families E_D are disjoint, of size K⁺.

5. Let E be the set of all selected candidate domains. Define a set mapping on E by
   F(A)={B∈E\{A}: B∩union_{x∈A} f_n(x)≠∅}.
Because |A|≤mu_n and every |f_n(x)|≤mu_n, the union has size ≤mu_n; pairwise disjointness of candidate domains gives |F(A)|≤mu_n<K. Apply the free transversal lemma to the families E_D. There are ≤mu_n<K of these; if exactly K indexed families are required, partition each E_D into K disjoint subfamilies of cardinality K⁺ (possible by infinite cardinal multiplication), so the total number of families is K. Each subfamily satisfies the lemma's hypotheses. Choose an F-free set meeting all E_D and retain one domain A_D per demand.

6. Put f_n(z)=union_D A_D. This has size ≤mu_n. It is f_n-free internally because each A_D is g-zero, and between distinct domains because they lie in an F-free family. For empty classes use the empty set. This completes the recursion. If x<y<z formed a nonzero monochromatic triangle of color n+1, x and y would both belong to f_n(z), while x∈f_n(y), contradicting freeness.

7. Finally, for any D in the theorem choose its enumeration index eta. Since |union D|=mu<t and t is regular, choose b_D>eta,sup(union D) below t. At every z≥b_D, D is eligible, because its internal colors are final. At its allocated class n, one domain A_D was entirely placed into f_n(z). All x∈A_D therefore have g(x,z)>0, irrespective of minimum-color overlaps. QED.

## Application to corrected 1218

Let k be singular strong limit with cf(k)=t=aleph_(omega+1), mu=aleph_omega, and assume only 2^mu=mu⁺ for the auxiliary pair construction. Choose g above and an arbitrary locally small rank labeling d on k⁺, and use the universal two-ended lift.

If a k-sized C-zero set exists, block canonization and row separation (EXACT_TWO_ENDED_MATRIX_CRITERION.md) give t bounded separated nonempty g-zero row domains S_i, with a zero transversal of every proper initial segment. Suppose t of the S_i have size <mu. Since cf(t)=t>omega, some nu<mu bounds the sizes of t such domains. Select mu of those rows; their domains form a family D eligible for the theorem. Choose a later row S_j whose entire domain lies above b_D and beyond the selected row indices. This is possible because the rows are separated, t is regular, and we selected only mu<t rows. For any putative zero transversal through row j, its choice z∈S_j has positive edges to every member of at least one earlier selected row. Contradiction.

Consequently any bad separated row system for this particular g must have fewer than t rows of size <mu; since t is regular, all sufficiently late rows must have size exactly mu. (The sizes cannot exceed mu because g has no t-sized zero set.) This excludes small-row compactness failures, not all matrices.

The conclusion also holds for every locally small labeling, not only specially chosen local injections. We do not have a way to exclude the residual mu-sized rows. At the original GCH target local SCH is automatic, but without it the underlying pair relation is itself still open. This result must not be described as an unconditional solution.

## Next construction problem

Extend the demand lemma from uniformly small domains to mu-sized domains. The present proof uses an incoming degree budget mu_n at each color and selects an entire domain into that one color neighborhood. A mu-sized domain cannot fit this budget; splitting it across colors would require coordinated selection of one whole row that remains free in all the relevant color classes. No such simultaneous selection lemma has been established. The gap is explicit and may be attacked by singular free-set theory, rather than further uniform scale templates.

References: Garti, Hayut and Shelah, On a problem of Erdős and Hajnal, arXiv:2502.16625v2 (25 June 2026), https://arxiv.org/html/2502.16625v2, Lemma 3.2, Theorem 3.3, and Question 0.2. The free transversal lemma is imported; the domain-level adaptation and its application to the matrix criterion are written here and require independent review. Corrected problem: https://erdosproblems.ai/wiki/problems/set_theory/E1218. No novelty claim.
