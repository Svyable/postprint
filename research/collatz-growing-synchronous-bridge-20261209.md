# PP-0008: growing synchronous one-halving bridge with an exact valuation collapse

Independent research supplement to PR #12. Base inspected at dcc1aba62a18885275f57f58cf2c198903ff6ac8; initial coalescence at 6cce04ff8bd999360afb27b50fc9cbfa07400230. Canonical research standard read at AGENTS.md blob 6f3b9eab03dd442afa5014603b950a9f7841450e. This is written mathematics with an executed finite exact integer replay, not Lean-certified, a full Collatz proof, or a novelty claim. No release changes or Principia profile identification.

## 1. Spec, dependencies, and target

For positive integers T(n)=n/2 if even and (3n+1)/2 if odd. O and E denote legal odd and even steps. Term(n) means some nonnegative iterate equals 1. The exact original target is Term(n) for every positive n. A smaller positive origin m with a common forward iterate rules out n as the least nonterminating integer, whether a counterexample cycles or escapes. The previous arbitrary-climb lemma removes g>=2 at that origin; the residual one-halving bridge is z ~ 6z+1 for z positive, z=2 mod 3, where ~ means meeting at possibly unequal times. The adjacent recursive-transport and mixed-word notes already supply other reductions. The new target is a growing *pair* loop preserving the affine separation, with a coalescence exit after arbitrarily many repetitions. Dependencies: finite parity-cylinder identity; affine entrance, loop, exit; induction and least-counterexample logic. The remaining missing lemma is a universal bridge for the complement, not a fixed search horizon.

## 2. Entrance

Let r>=1, u positive odd, n=2^r*u-1, m=(n-1)/2, v=3^(r-1)*u. Assume v=29 mod 32. Then m>0 and m<n. The odd-run formula gives T^r(n)=3v-1 and T^(r-1)(m)=v-1. The first r and r-1 steps are legal odd steps. From 3v-1 take EOOEO; from v-1 take EEOOO. Their endpoints are

    x=(81v+19)/32, y=(27v+49)/32, x=3y-4.

The first g on n is exactly one, and its second climb is two odd steps followed by exactly one halving (the next O in EOOEO).

For rigor, any two integer inputs congruent modulo 2^d have the same first d parities: inductively after j steps their difference is 3^a times the original difference divided by 2^j, where a is the shared count of odd steps. For v=29 the two input traces are
    86,43,65,98,49,74
    28,14,7,11,17,26.
Thus the words are valid on the entire residue class, and elementary affine composition proves the formulas. All positive inputs stay positive.

Equivalently on the adjacent note's exact bridge B(z), z=(v-1)/4, the condition is z=7 mod 8. Starting at 6z+1 take OOEO; from z take OOO, reaching x=(81z+25)/8 and y=(27z+19)/8. If z=2 mod 3 this is a subfamily of the precise remaining bridge, not a new weaker conjecture.

## 3. Growing synchronization loop and exit

Suppose x=3y-4 with y>=2. On y=191 mod 2048 use these words, both of length eleven:

    X = OEOOEOEOEOO
    Y = OOOOOOEOEEE

At y=191, the traces from x=569 and y=191 are respectively
    569,854,427,641,962,481,722,361,542,271,407,611
    191,287,431,647,971,1457,2186,1093,1640,820,410,205.
The parity-cylinder lemma makes them valid on every such y. Their exact affine maps are

    x'=(2187x+6925)/2048
    y'=(2187y+2123)/2048
    x'=3y'-4.

The last identity follows since 6925-3*2123=4*(2187-2048). Both maps grow strictly for positive inputs. X starts and ends with O, has seven O and four E, and no EE; concatenating repetitions preserves that property. This is a repeatable growing companion loop, not a bounded enumeration of starting residues.

Exit: if y=12 mod 64, x=3y-4=32 mod 64, use EEEEEO on x and EEOOEE on y. The traces at representatives 32,12 are
    32,16,8,4,2,1,2
    12,6,3,5,8,4,2.
Thus the words are legal, and the affine expressions agree:

    T^6(x)=T^6(y)=(9y+20)/64.

The exit has five consecutive pure halvings on x followed by an odd step. There is no need to require the exit x itself to be below the starting n or its low orbit envelope.

## 4. Collapse the entire repetition count in one valuation

Define D(y)=139y+2123, positive for y>0. Because 139 is odd and 139*191+2123=14*2048, the loop is legal exactly when 2048 divides D(y). The forward implication follows by arithmetic; for the reverse direction for the prescribed words, the unique length-eleven parity residue for Y is 191 (uniqueness follows by the usual two-lift induction). At each legal loop D(y')=2187*D(y)/2048. Consequently the maximum number of consecutive repetitions of this exact pair loop is

    L=floor(v2(D(y))/11),
    D_L=2187^L * D(y)/2048^L,
    y_L=(D_L-2123)/139.

The endpoint relation still holds. The exact sufficient exit condition is D_L=15 mod 64, since 139*12+2123=15 mod 64 and 139 is odd. If it holds, the full meeting is

    T^(r+11+11L)(n)=T^(r+10+11L)(m)=(9y_L+20)/64.

A direct certificate can compute L and D_L, test the congruence, and verify the endpoint without enumerating repetitions. A different terminal residue is not declared a failure of Collatz; it only means this particular exit has not closed it. Because the original x path has no consecutive E before the exit and begins EOOEO after the initial r odd steps, there are exactly 2+4L completed one-halving blocks preceding the final five-halving block.

## 5. Infinitely many origins for every r and L, even with no forward descent

For arbitrary prescribed r>=1 and L>=0 construct the loop/exit residue recursively. Start b=12,M=64. Repeat L times

    b <- 191 + 2048*((b-205)*inverse(2187,M) mod M)
    M <- 2048*M.

Indeed y=191+2048t maps to 205+2187t, so this is an exact backwards preimage of the exit cylinder through the growing loop. All moduli are powers of two, and inverses exist. Select positive arbitrarily large y=b mod M also satisfying

    32y=49 mod 3^(r+2).

The CRT gives infinitely many such y. Set v=(32y-49)/27, u=v/3^(r-1), n=2^r*u-1. For large y all quantities are positive, v is odd and v=29 mod 32; u is positive odd. If desired impose 3 not dividing u: changing y by M*3^(r+2) changes u by 32M, a unit mod 3, so two of every three lifts are admissible. This preserves the least-counterexample initial modular condition n!=2 mod 3. The exact prescribed L is maximal because the terminal exit residue is even and D_L is odd. Thus for each initial climb r and arbitrarily many growing repetitions there is a genuine infinite congruence family with a smaller companion origin.

Moreover for any fixed r>=20 the entire displayed original path through the meeting is above n after time zero, for every L and all these lifts. Proof: the r initial odd steps increase strictly. Put A=3^r*u. The five entrance steps from A-1 stay >=(A-1)/32>n, since (3/2)^r>32. At the entrance x_0=(27A+19)/32. Loop endpoints increase because 2187/2048>1 and the affine intercept is positive. Every step of T is >= half its input, so every point in each eleven-step loop is >=x_0/2048>n, by 27*3^20>65536*2^20 and monotonicity of (3/2)^r. The six exit steps stay >=x_0/64>n. Hence this bridge works even in families with arbitrarily long expanding one-halving sequences and no ordinary forward descent through the entire certified meeting. This is a finite-prefix assertion, not a claim of divergent or nonterminating trajectories.

## 6. Logical scope, verification, and residual gap

By the smaller-origin implication, every origin satisfying the entrance and loop-exit condition is excluded from least nontermination. In bridge notation the proof establishes B(z) on the corresponding z=7 mod 8 subfamily, regardless of whether z itself terminates. The exact residual target is B(z) for positive z=2 mod 3 on the complement of the previously closed families and these new certificates; that target implies unrestricted Collatz by the adjacent bridge bijection and least-failure reduction. No universal ranking or covering of the complement is proved. In particular the growing loop alone cannot be asserted to eventually yield the specified exit; its maximal count is finite but the other exits are genuinely left open. A next high-leverage task is to find a transport or coalescence certificate for the non-exit residues of the collapsed affine pair, preserving the exact smaller origin or a decreasing bridge parameter.

Executed companion Python replay: 3264 bridge cases (r=1..64, L=0..16, three positive CRT lifts), 2295 no-forward-descent cases (r>=20), and exact residue/affine checks passed. The written proof, not enumeration, covers all r,L. Lean/lake not present in local execution environment. No kernel build, independent replay, or transitive axiom audit is claimed. Historical novelty and external profile mapping unverified. No internet research. Retain the original published release unchanged.
