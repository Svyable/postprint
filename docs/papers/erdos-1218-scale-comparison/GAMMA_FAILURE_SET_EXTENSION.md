# Full weak-domination failure-set extension

2026-11-27. Immediate written corollary of UNIVERSAL_GAMMA_THRESHOLD.md; no independent or Lean verification, historical novelty claim, or resolution of 1218.

Let D(x,y)={i<t:f_y(i)≤f_x(i)} for x<y. Unlike Gamma(x,y)=sup D(x,y), this records the full bounded failure set of strict domination.

In every prescribed finite projection group and every separated group used in the hostile-scale packet construction, D(x,y) is exactly the initial interval [0,r] where r is the prescribed Gamma label. All coordinatewise translations in the packet assembly preserve equality and order at each coordinate, hence preserve D exactly.

For any template Psi on three such failure sets with at most r colors, define Phi(a,b,e)=Psi([0,a],[0,b],[0,e]). On each prescribed group the two triple colorings agree. The finite projection groups thus force Phi's diagonal zero and the same auxiliary vector triangle constraint if Psi forbids nonzero monochromatic quadruples. When t>2^r, the zero-star argument then selects a separated group of k elements on which Psi is zero. Every tail contains a complete packet.

Consequently the same single hostile scale defeats all templates on three full weak-domination failure sets, not just their suprema, for every infinite r with t>2^r. In the positive regime t≤2^r, taking suprema and applying the earlier positive template works on every scale. This does not prohibit carefully selected scales/subscales.

Important boundary: the weak-domination failure set merges equality with strict reverse inequality. The finite projection groups use strict reverse inequalities at failure coordinates; separated groups use equality there. Therefore this proof does NOT establish a barrier for templates that retain the full three-way coordinate comparison (<, =, >), actual scale values, minimal-walk data, or other information. A concrete next construction target is a trichotomy-sensitive quadruple gate that detects separated blocks using equality information while surviving the finite projection tests. The existence of such a gate with full zero avoidance is unproved.
