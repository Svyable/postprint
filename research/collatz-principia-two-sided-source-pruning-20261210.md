# PP-0008 / Principia: two-sided source pruning excludes the entire explicit Mersenne family

2026-12-10. Upstream pin: PrincipiaMathOrg/collatz-low-clocks@11eed2df36508618af4ec2a3df933af752e8d6d2, PR #8. Builds on Postprint 90aab63a29d75a55a047a3e92973dbe1c77a3e07. Status: written proof, exact finite table audit and executed BigInt replay; upstream and new Lean theorems not independently compiled in this run. No historical novelty or Collatz solution claim. No change to published release or upstream repository.

## 1. Strengthen the source filter rather than buy the difficult gate

Let T be the shortcut Collatz map, and write x~y when a finite ordinary undirected T-edge path connects them (equivalently, the forward orbits meet). For any shortcut-invariant predicate P, such a path preserves P in both directions.

Use the pinned OneFamilyPaperSourceRule.sourceRule_paperRequests: for every invariant P and n>1, agreement Q(P,c):=P(c) iff P(9*c-1) at every parent requested by n implies existence of y with 0<y<n and P(n) iff P(y).

Let D(n) be any sound smaller-source predicate: D(n) implies there exists 0<y<n with n~y. Define S_D as the parents of sources NOT satisfying D. Then agreement at every c in S_D implies P(n) iff P(1) for all positive n. Proof by strong induction: if D(n), use its smaller witness; otherwise every request from n belongs to S_D and the original source rule produces a smaller equivalent label. The converse for P=ReachesOne is immediate if Collatz holds. This is a global reduction, not an unconditional proof of every removed gate under its old Below hypothesis.

One may use the original binary-length forward drop test OR n%729=433 as D. The new residue test has an explicit ordinary-edge proof below. This gives a revised sparse set S2 contained in the original S, with the same ray table and no new assumptions. An analogous rank theorem for S2 can be proved by replaying the original strong-induction interval/outside argument with this new source filter. Do not silently apply old StepOn/Residual11 theorems with the changed rank: old Below may pay removed gates that new Below does not. For now the certified logical direction intended is (all Q on S2) => Collatz, conditional on upstream source-rule certification.

## 2. A nine-edge inverse contraction

Write D for the reverse-even move x->2*x and I for the reverse-odd move x->(2*x-1)/3 when x%3=2. For every t>=0 the following entire path is legal, with each entry an affine function of t:

    433+729t
      D 866+1458t
      I 577+972t
      D 1154+1944t
      I 769+1296t
      D 1538+2592t
      I 1025+1728t
      I 683+1152t
      I 455+768t
      I 303+512t.

At each I edge the output is positive odd and its shortcut is exactly the preceding value; each D edge has shortcut back to the preceding value. Thus for n=433 mod729 the new smaller source is y=(512*n-809)/729, strictly smaller since y=303+512t<n=433+729t. All nine edges are backwards: T^9(y)=n. The source therefore need not drop on its own forward orbit to be removable. This is a universal arithmetic identity on the residue class, not a statistical finding.

## 3. Remove the entire named cofinal family from S2

Upstream TriplingMersenneClockCore.lean defines J=253+4374*j, parentIndex=(2^(J+1)-4)/27 and proves the actual sparse membership for the parent B=10+144*parentIndex. Rewriting gives B=(32*2^J-34)/3, with J odd. TriplingMersenneSupport.lean contains the complete packed request list.

Put M=2^45*3^7=76948221758275584. By Euler's theorem 2^4374=1 mod3^8, and 2^J=0 mod2^45. Hence B mod M is independent of j (division by 3 loses one ternary digit). Its value at j=0 is 74930984425182538.

For every request ray (sourceBase,sourceStride,parentBase,parentStride) that could request B, necessarily parentBase=B mod gcd(M,parentStride). Checking this necessary condition across all 18,822 decoded rays leaves exactly the two zero-based rows 0 and 1:

    0: (615,576,154,144)
    1: (12799,6912,136522,73728)

This is a finite coefficient check with a uniform modular proof for every j; no finite prefix of j is substituted for the infinite family. All parent strides are positive. The decoded canonical TSV digest equals the upstream published digest exactly: 43684ded9aca61364c806e8d2e063adb014675841b922bb61547d91ecd30a1e5. The table was independently decoded and hashed in this run. The modular check is sufficient to EXCLUDE all other rays; no assumption is made that every ray passing a necessary congruence necessarily requests each B.

If row 0 requests B, its source is x=4B-1, satisfying x=39 mod256 (B=10 mod64). For every x=39+256t, the legal shortcut word OOOHOOHH maps x to 38+243t<x: the base trace is 39,59,89,134,67,101,152,76,38, and the affine perturbation has a factor 2 at every step before division. On this Mersenne family x has bit length greater than eight, so the original inclusive binary-length pruning already removes row 0.

If row 1 requests B, its source n satisfies 3B=32n-2, hence n=2^J-1. Since J=253 mod4374 and 486 divides 4374, 2^J-1=433 mod729. The nine-edge inverse contraction in section 2 therefore removes row 1 for every j.

Consequently no request from a source surviving D can generate B for any j>=0. The entire explicit infinite family is absent from S2. This directly bypasses the bounded ordinary two-arm meeting obstruction by changing the source filter, not by contradicting that obstruction. It does NOT establish that these parents are all in the old Residual11, prove original StepOn at them, or solve the revised residual.

## 4. Exact replay and bounded cross-check

Run the decoder in collatz-principia-adaptive-wallet-20261210.md through construction of rays, using the pinned upstream TriplingMersenneSupport.lean as its argument. Replace the remaining census code with the following Node script. The decoding, digest, modulus screen, individual paths and census algorithms were executed in the current run (using BigInt and a SHA-256 implementation tested against the standard abc digest); the consolidated standalone Node listing has not been executed as a file.

```js
const assert=require('node:assert/strict'),crypto=require('node:crypto');
const gcd=(a,b)=>b?gcd(b,a%b):a;
const digest=crypto.createHash('sha256').update(
  rays.map(([n,s,p,d])=>[n,s,(p-10n)/144n,d/144n].join('\t')).join('\n')+'\n'
).digest('hex');
assert.equal(digest,'43684ded9aca61364c806e8d2e063adb014675841b922bb61547d91ecd30a1e5');
assert.equal(rays.length,18822);
const B0=(32n*2n**253n-34n)/3n, M=2n**45n*3n**7n;
assert.equal(B0%M,74930984425182538n);
assert.equal((2n**4374n)%3n**8n,1n);
assert.equal((2n**253n-1n)%729n,433n);
assert.deepEqual(rays.flatMap(([n,s,p,d],i)=>(B0-p)%gcd(M,d)===0n?[i]:[]),[0,1]);
assert.deepEqual(rays.slice(0,2),[[615n,576n,154n,144n],[12799n,6912n,136522n,73728n]]);
const T=x=>x&1n?(3n*x+1n)/2n:x/2n;
for(let t=0n;t<1024n;t++){
 let n=433n+729n*t,x=n;
 for(const l of 'DIDIDIIII'){if(l==='I')assert.equal(x%3n,2n);let z=l==='D'?2n*x:(2n*x-1n)/3n;assert.equal(T(z),x);x=z}
 assert.equal(x,303n+512n*t);assert(x<n);
 let y=39n+256n*t;for(let i=0;i<8;i++)y=T(y);
 assert.equal(y,38n+243n*t);
}
const size=x=>x.toString(2).length;
function survives(n){let x=n;for(let i=0;i<=size(n);i++){if(x>0n&&x<n)return false;x=T(x)}return true}
function census(b,m){const old=new Set(),next=new Set();let removedRequests=0,liveRequests=0;const N=65536n;
 for(const [n,s,p,d] of rays){if(p>b+m*(N-1n))continue;let period=m/gcd(m,d);
  for(let t=0n;t<period;t++){if((p+d*t-b)%m)continue;
   for(let u=t;;u+=period){let j=(p+d*u-b)/m;if(j>=N)break;if(j>=0n){let x=n+s*u;if(survives(x)){liveRequests++;old.add(Number(j));if(x%729n===433n)removedRequests++;else next.add(Number(j));}}}break}}
 return {old:old.size,next:next.size,removed:old.size-next.size,liveRequests,removedRequests}}
assert.deepEqual(census(3178n,4608n),{old:1179,next:1177,removed:2,liveRequests:1187,removedRequests:2});
assert.deepEqual(census(298n,432n),{old:11668,next:11643,removed:25,liveRequests:13719,removedRequests:30});
console.log('digest matched; all other Mersenne rays excluded; two-sided identities replayed');
```

The earlier adjacent-family census loses two parents under this source filter; the smaller-parent sample loses 25. These are reductions of the revised sparse set, not additive closures under the previous rank-connectivity census. No global coverage estimate.

## 5. Next gates

Formalize the generic source-filter theorem and the two affine identities in upstream Lean. Prove the finite packed-table modular exclusion using a kernel-audited boolean list check and recheck the entire transitive axiom closure. Then systematically generate inverse-only residue contractions: a legal inverse word with slope A/D<1 gives an arithmetic class on which a smaller source can be substituted before purchasing any gate. Classify the request-ray source residues that survive ALL such contractions, and rebuild the sparse rank and residual on the pruned set. Do not equate absence of a short inverse witness with an actual counterexample. Highest-value target is a uniform proof of smaller coalescence at every remaining request source, or a new rank-compatible comparison reduction for the revised set.

