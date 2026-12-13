# Signed-cycle holonomy: a constructive grammar for one-halving bridges

2026-12-10. PP-0008 research supplement at previous head 0e3cb9b2b9dc45b91bf4f08dbe87dbd707679e29. Written symbolic proof and locally executed exact arithmetic; no Lean certification of these new results, no historical priority or solution claim. This uses signed integer dynamics solely to generate legal positive-integer charts. It does not assume the signed conjecture or conflate PP-0008 with Principia's profile.

## Specification

Let T(x)=x/2 for even integers, (3x+1)/2 for odd integers, now temporarily on all integers. On positive integers write x~y for ordinary orbit meeting. Set B(z) := z~6z+1 for positive z=2 mod 3. The earlier one-halving affine reduction gives Collatz iff all B(z) hold (written proof; independent formal audit still required).

A **bridge morphism** consists of two finite legal ordinary undirected shortcut paths, from z and 6z+1 to w and 6w+1, possibly swapped, on an entire positive affine source ray. The morphism is contracting when 0<w<z on the ray, and admissible when z=w=2 mod 3. It proves B(z) iff B(w) by transitivity of orbit meeting. At a least failing B parameter, any admissible contracting morphism is impossible. Ordinary inverse moves D(x)=2x and I(x)=(2x-1)/3 (guard x=2 mod 3) preserve the same orbit equivalence as forward H/O. No gate edge is assumed.

## Signed-cycle synthesis theorem

The signed cycles -1 -> -1 and -5 -> -7 -> -10 -> -5 give germs
    O(-1+e) = -1+(3/2)e,
    OOH(-5+e) = -5+(9/8)e.
The inverse cycle words I and DII give inverse multipliers. A signed cycle winding is any integer number of forward or inverse repetitions, on a sufficiently divisible affine lift. These are ordinary signed legal moves at the center, and all lifted positive edges will be certified below.

Take a positive integer n=1 mod 3, and suppose explicit finite forward paths take -n and 1-6n to different anchors among -1 and -5. No hypothesis about other signed orbits is needed. Reorder the paths by destination: L to -1 has length a and p odd steps; R to -5 has length b and q odd steps. Let s=0 when the original lower arm goes to -1, and s=1 when the original lower arm goes to -5 (swapped).

The forward path multipliers are 3^p/2^a and 3^q/2^b. Append i signed windings of the -1 cycle and j signed windings of the -5 cycle. The resulting path multipliers with respect to their OWN input perturbations are
    f=3^(p+i)/2^(a+i),
    g=3^(q+2j)/2^(b+3j).
In the aligned case require g=f, so both perturbed outputs become w and 6w+1. In the swapped case the original high arm starts with six times the perturbation of the low arm, so require g=36f. Unique factorization gives a unique integer solution in both cases:
    j=q-p+a-b-4s,
    i=q-p+2j-2s.
The resulting bridge parameter is the affine map
    w=-1+rho*(z+n),    rho=6^s*f.
This is an exact symbolic synthesis of the paired paths from signed anchor data, not a search for coinciding positive trajectories. The two winding vectors in prime-exponent coordinates have determinant ±1, explaining the integral solution.

If 0<rho<1, there is a whole infinite positive progression on which this is an admissible contracting bridge morphism. Proof: along each finite signed path every state is an affine expression c+d*e, with signed integer c and positive rational d whose numerator and denominator have only prime factors 2,3 (possibly multiplied by the input factor 6). Choose an integer M divisible by all denominators needed to make each input perturbation d*M integral, even at H/O guards and divisible by 3 at I guards. Also choose 3|M and 3|rho*M. For e=M*t, every guard at the signed center remains valid on every lift; each output is the same affine expression by the exact step rule. Increase t0 so every intermediate value and both origins are positive and (1-rho)M*t0>n-1. Then for every k>=0:
    z=-n+M*(t0+k),
    w=-1+rho*M*(t0+k)
are positive, z=w=2 mod3, and w<z. The endpoint paths are equal to w and 6w+1 in the stated orientation. This proves the theorem. No signed orbit is interpreted as a positive orbit without the guard and positivity lift.

## Executed census and certificates

Run the committed checker research/collatz-signed-bridge-atlas-check.py, Python 3 standard library only. It searches n=1 mod3 with 1<=n<20000, traces signed orbits for at most 1000 steps, and uses only anchors whose two signed paths demonstrably reach different target cycles. Observed:
- 6667 signed anchors examined; 5444 unclassified or same cycle under this test.
- 1223 distinct-cycle eligible anchors; exactly 1 noncontracting synthesized map (n=1, identity).
- 1222 contracting charts generated: 564 aligned, 658 swapped; 651 forward-only and 571 mixed forward/inverse.
- Each chart verifies all affine edge identities, positivity and parity/ternary guards, and replays t=0,1,19,2^80 (4888 concrete chart lifts). Counts are generated charts, not disjoint domains, not proof of a universal inequality rho<1, and not incremental coverage relative to every earlier certificate.

Examples (z0,dz,w0,dw; path from z, path from 6z+1):
- n=10, swapped, rho=27/256: (758,768,80,81), HOOHOOH / OHHHOHHHH. Recovers previous 758 cylinder and explains its origin.
- n=13, swapped, rho=81/1024: (3059,3072,242,243), OOHHOHOOH / OOHHOHHHHHH.
- n=79, aligned, rho=9/1024: (98225,98304,863,864), OHOHHHOHHHHI / OOOHOOHHHHHHHHOHDIIDII.
- n=64, aligned, rho=1/144: (56623040,56623104,393215,393216), HHHHHHII / OHOHOHOOOOOHHHHHHOHHOHDIIDIIDIIDIIDIIDII.
- n=190, aligned, rho=729/131072: (393026,393216,2186,2187), HOHOHOOHOHHHOHHHH / OHHOHHHHHHHOOHOOH.
- n=7552, aligned, rho=3/32768: (3138176,3145728,287,288), HHHHHHHOHHHOHHHHI / OHOHOHOHHHHHHHHHHHHOHDIIDII.
The checker prints these exact paths and parameters; their arithmetic edge checks prove the identities for arbitrary lifts, not merely the four regression values.

## Two hard obstructions to finite covering

1. Direct two-arm meetings. For any H, choose positive z=2 mod3 and z=-1 mod2^H. Every first H forward parities of z and 6z+1 agree with those at signed centers -1 and -5, respectively. This follows by the standard parity-lift induction: after k<=H steps each difference is divisible by 2^(H-k). If a fixed pair of forward words of lengths a,b<=H gives a universal affine meeting on a cylinder containing this residue, their affine values at z=-1 must also coincide. But T^a(-1)=-1 and T^b(-5) belongs to {-5,-7,-10}, a contradiction. More formally, if a finite collection of direct affine meeting charts covered all positive z=2 mod3, take a sufficiently divisible arithmetic progression z=-1+M*t with M a multiple of every chart modulus and 2^H and 3. For all sufficiently large t at least one chart must cover this progression, its parity words agree with those at the signed centers, and the affine equality on infinitely many lifts implies equality at -1. Impossible. This excludes finite direct affine atlas coverage of this bridge family, NOT pointwise meetings at arbitrarily large clocks or Collatz itself.

2. Fixed forward bridge transports. Choose arbitrarily deep dyadic-zero cylinders z=0 mod2^(H+1), z=2 mod3. At signed/nonnegative dyadic center z=0 the lower orbit stays 0, and upper orbit alternates 1,2. A fixed forward swapped affine bridge would evaluate at 0 to 0=6*w(0)+1 with w(0)=1 or 2, impossible. For an aligned bridge, w(0)=0 and the upper endpoint must be 1; slope matching forces equal forward clock lengths a=b and equal odd counts p=q by unique factorization. At center 0, p=0; on the alternating cycle q is positive for every b>=1. Thus both words empty, giving only the identity, not contraction. This applies to fixed affine word pairs of bounded length on sufficiently deep cylinders, not to arbitrary input-dependent clocks or mixed inverse morphisms. Therefore a finite universal grammar of forward-only fixed affine bridge transports cannot cover the domain. The modular argument is valid even when the source condition z=2 mod3 excludes actual z=0: only the dyadic parity words and their affine extensions are evaluated there.

These obstructions motivate using both signed-cycle winding synthesis and genuinely recursive chart domains rather than trying to increase a fixed forward depth. Neither obstruction establishes a persistent counterexample.

## Next exact target

Prove a structural inequality for the synthesized rho, or classify the obstruction to admissible contraction when a signed pair does not reach these two anchors. In particular n=1 itself produces the identity; its profinite germ remains a real test of whether additional cycles or variable-length transports supply leverage. Construct a finite verifier for signed winding and affine lift, then a formal general bridge-morphism theorem and individual examples. Existing earlier CI success does not certify this supplement. Rebuild any Principia rank translation separately; no claim made here.
