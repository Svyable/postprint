# PP-0008: inverse rectangles and the exact low-valuation obstruction

Date: 2026-12-10 Chicago. Independent follow-up to PR #12 at c04c46a2455e625f61787450802f33aeef74dcbd, especially the 8/9 contraction at dd1521415a30a413c54040438d5f5f860507ac48. This is target #4 in the maintainer's ranked research queue. Written elementary proof and executed exact replay, not Lean-certified, independently reviewed, a priority claim, or a full Collatz proof. No release changes. The top three in-flight gates (Principia sparse membership transfer, Residual11 independent build/axiom audit, and remaining adjacent comparisons) are not touched.

## 1. Exact specification

Let T be the shortcut Collatz map on positive integers, and let p ~ q mean their forward iterates meet at possibly unequal times. Orbit meeting is an equivalence relation invariant under replacing either origin by any forward iterate. Define B(z): z ~ 6z+1 for positive z. The affine-bridge note in PR #12 gives the reduction: unrestricted Collatz iff B(z) holds for every positive z congruent to 2 modulo 3. A least failing *bridge parameter* in this progression is not necessarily a least nonterminating origin. We use only the former minimality.

Put x=z+1, P(x)=x-1, Q(x)=6x-5, and R(x): P(x) ~ Q(x) for integers x>=2. The target is R(x) for every positive multiple of 3. The prior 8/9 substitution contracts one bridge parameter but leaves a companion relation to prove; the new move is to combine two different contractions in a commuting rectangle.

## 2. Two primitive transport identities

If x' is positive, divisible by 2, and x=(3/2)x', then

    T(P(x'))=P(x).

Indeed P(x') is odd, and the shortcut odd step maps x'-1 to 3x'/2-1. Iterating this with x' divisible by 2^i yields T^i(P(x'))=P((3/2)^i x').

If x' is positive and divisible by 8, and x=(9/8)x', then

    Q(x') = 6x'-5
        -> 9x'-7
        -> (27x'-20)/2
        -> (27x'-20)/4 = Q(x).

The legal word is OOE. All values are positive: x'>=8. Divisibility by 8 ensures the middle inputs have the required parity. Iterating with x' divisible by 8^j yields T^(3j)(Q(x'))=Q((9/8)^j x').

These paths depend on divisibility only, not on a bounded trajectory search.

## 3. General rectangular transport theorem

Take any positive integers i,j and x with 3^(i+2j) dividing x. Define the three corners

    a = (2/3)^i x,
    b = (8/9)^j x,
    c = (2/3)^i (8/9)^j x.

All are positive integers >=2 (indeed c>=2^i 8^j), and c<a<x, c<b<x. The division hypotheses for the primitive identities are met: a and c are divisible by 2^i; b and c are divisible by 8^j. Consequently

    T^i(P(a)) = P(x),           T^i(P(c)) = P(b),
    T^(3j)(Q(b)) = Q(x),        T^(3j)(Q(c)) = Q(a).         (1)

**Theorem.** R(a) and R(b) imply (R(x) iff R(c)).

Proof: under those two hypotheses, P(x) ~ P(a) ~ Q(a) ~ Q(c) and Q(x) ~ Q(b) ~ P(b) ~ P(c). Therefore P(x) ~ Q(x) iff Q(c) ~ P(c), by equivalence and symmetry of orbit meeting. In particular the three strictly smaller bridge assertions R(a), R(b), R(c) imply R(x).

No hypothesis on the parity of z or the initial odd-climb length is used. No claim of ordinary forward descent of z itself is needed.

## 4. Eliminate the entire high-ternary-valuation frontier

If x is divisible by 3^(i+2j+1), then a,b,c are all multiples of 3, so all three smaller bridge assertions fall in the EXACT induction progression. If x is the least failing parameter plus one, all three are true by minimality, contradicting R(x) failure.

The smallest rectangle is i=j=1. In terms of the original bridge parameter z=81k-1 with k>=1, the three smaller parameters are

    a-1 = 54k-1, b-1 = 72k-1, c-1 = 48k-1.

Their respective endpoint transports are

    T(54k-1)=81k-1,
    T(48k-1)=72k-1,
    T^3(432k-5)=486k-5,
    T^3(288k-5)=324k-5.

Each smaller parameter is positive, congruent to 2 modulo 3, and strictly less than z. Thus B(z) follows from those three smaller B assertions.

**Corollary.** A least failing bridge parameter must satisfy 1<=v3(z+1)<=3. Equivalently it suffices to prove B(z) for all positive z=2 mod 3 with 81 not dividing z+1; then unrestricted Collatz follows by well-ordering and the prior affine-bridge reduction.

This excludes an entire residue class z=80 mod 81 from least failure, regardless of binary behavior. Inside the old z=26 mod 27 residual it removes exactly one of the three ternary lifts, including the previously unresolved odd r>=4, g>=2 subfamily. CRT gives the same one-third fraction within any fixed binary cylinder before overlaps with other certificates. It is not a claim that one third of Collatz is solved or that B(z) was proved without the smaller-parameter hypothesis.

## 5. The boundary v3(z+1)=3 and exact limitation of this family

For x=27k with 3 not dividing k, the unit rectangle is still valid:

    a=18k, b=24k, c=16k.

Both side parameters a-1,b-1 lie in the target progression, whereas c-1 does NOT. At a least failing z, the theorem gives the precise remaining implication:

    B(27k-1) iff B(16k-1).

The right parameter is smaller numerically, but is outside the induction domain. This is an exact off-progression transport, NOT a closed least-failure case.

We can prove that no amount of repeating only the two primitive centered transports, with smaller bridge assertions confined to the target progression, overcomes this particular boundary.

Model the allowable algebraic lattice by x_(p,q)=x*(2/3)^p*(8/9)^q for integer p,q (negative powers allowed), retaining only positive integer coordinates >=2. Unique factorization of 2 and 3 makes (p,q) injective. The model has formal P-vertices and Q-vertices at each lattice coordinate. The primitive P transports connect vertices on lines of fixed q; primitive Q transports connect vertices on lines of fixed p. We may enlarge the model by allowing every within-line connection even if some intermediate orbit legality was not checked. This only adds possible paths. Crossings from P to Q at a coordinate use R(x_(p,q)); under least-failure induction the permitted crossing coordinates obey

    x_(p,q)<x,    v3(x_(p,q))=s-p-2q>=1,

where s=v3(x). We do not allow R(x) itself as a crossing, since that is the target.

If s<=2, the Q-line p=0 has no eligible smaller crossing: q<=0 gives x_(0,q)>=x, and q>=1 gives s-2q<=0. Thus Q(x) cannot leave that line through a known bridge.

If s=3, that line has exactly one eligible smaller crossing, (p,q)=(0,1), with x_(0,1)=8x/9. Its P-line q=1 has no other eligible smaller crossing: p>=1 gives s-p-2<=0, while p<=-1 gives x_(p,1)>= (3/2)(8/9)x=4x/3>x. Hence the component reached from Q(x) is confined to its Q-line and this P-line, and cannot reach P(x) on q=0. The conclusion holds even in the enlarged formal graph.

For s>=4 the unit rectangle provides a three-crossing path, so the threshold s>=4 is sharp for THIS two-generator formal transport model under progression-restricted least failure.

The obstruction does not assert that the actual Collatz orbit equivalence classes are disjoint. Other affine paths, equality of differently labeled vertices, off-progression bridge assertions, and alternative induction parameters could supply new edges. In particular proving B(16k-1) under the least-failure hypothesis, for 3 not dividing k, would close the entire s=3 class. No reason to run longer searches that only rediscover the same two-generator lattice paths.

## 6. Exact replay

Run python3 inverse-rectangle-replay.py (standard library). The executed output was:

    {'unit rectangle': 65536,
     'corner outside progression': 43691,
     'three eligible corners': 21845,
     'old residual': 2048,
     'old residual remaining': 1365,
     'old residual excluded by rectangle': 683,
     'general rectangle': 6144,
     'low valuation lattice': 4375}

The first loop replays every legal shortcut path in (1) for 65,536 consecutive x divisible by 27 and counts the old r>=4,g>=2 residual. The second loop tests arbitrary i,j up to 16 with various ternary valuations and large positive integers. The third uses exact Fraction arithmetic to check the two low-valuation boundary lines in a finite integer box; the full lattice obstruction is the preceding symbolic proof. Counts overlap, are not solution percentages, and do not certify the theorem by enumeration.

## 7. Certification and handoff

Local checks 'command -v lean' and 'command -v lake' returned no executable. No Lean build or axiom audit performed. This work is isolated from the running Residual11 certification, adjacent comparisons, and PP-0008 release. Do not claim equivalence to Principia's sparse set S or profile. The exact Lean dependency sequence is: orbit-meeting transitivity and invariance; one P and one Q step; powers of the two transports; the rectangular implication; least failing parameter and divisibility 81. The general i,j family is optional for the first certification; the unit rectangle uses only four one-/three-step identities.

Next target: attack the off-progression corner B(16k-1) at valuation three, and discover a genuinely new transport for valuations one and two. Do not extend the two-generator search: its exact least-failure boundary is now proved in the restricted model. Keep #1-#3 as priority gates for Principia; this result does not depend on them or close their obligations.
