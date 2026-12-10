# PP-0008 / Principia: adaptive request wallet and residual census

Date: 2026-12-10. Upstream pinned at 11eed2df36508618af4ec2a3df933af752e8d6d2, PR #8. This supplement is written mathematics and executed BigInt JavaScript replay of the upstream definitions, not a Lean build, independent review, or priority claim. No claim that the full residual is closed. Postprint release unchanged.

## 1. Replace the uniform price by exact request incidence

Use the upstream definitions in TriplingOneFamilySparseRequests.lean, TriplingMersenneSupport.lean, OneFamilyPaperSourceRule.lean, OneFamilyChainEndToEnd.lean and OneFamilyStepBridge.lean, at the pinned commit. In particular:
- R = paperRequests; K=196609.
- live sources x satisfy drops x (Nat.size x) x = false (inclusive last step).
- S is the set of profile parents requested by at least one live source.
- V(c)=c on S, 9*K*c outside S.
- Q(P,c) := P(c) iff P(9*c-1).

**Adaptive wallet lemma (prose).** Let P be shortcut invariant, B in S, and Below at B as in StepOn. For any natural W, suppose that for each 1<x<=W, if x is live, every request r in R with source(r,t)=x has parent(r,t)<B. Then for every 0<x<=W, P(x) iff P(1).

Proof: strong induction on x, with x=1 reflexive. If the ordinary prefix drops, drops_sound supplies a positive y<x with P(x) iff P(y). Otherwise for each request from x, sparse_of_request and paper_ray_bounds imply its parent c belongs to S and has positive profile. Thus V(c)=c<B=V(B), so Below supplies Q(P,c). The actual sourceRule_paperRequests now gives a positive y<x with P(x) iff P(y). Apply induction. This uses no uniform 196609 factor, no labels outside the proved interval, and no stronger induction hypothesis than upstream StepOn.

Define M(x) as the maximum parent requested at x when x is live, zero if x is pruned or requests none. The maximal wallet is W(B)=min{x>1:M(x)>=B}-1, if that set is nonempty. If no blocker is found through a finite cap H, H is a safe wallet, not a claim about the maximal one. Using RayBounds shows the uniform wallet floor(B/K) is always included, because parent<K*x<=B. This is a monotone rank-compatible refinement.

A finite exact certificate for W consists of the packed request table, a complete enumeration of all ray cofactors with 1<source<=W, pruning decisions and strict parent bounds. To close Q(P,B), give a legal forward or backward route from each endpoint to any positive label <=W. This is StepOn at B, not merely termination of a concrete trajectory. It also pays Q(P,c) when both endpoints of c have such routes, even if c is not sparse. Then the adjacent direct-meeting lemma of the previous note can be used without its extra c-in-S condition.

## 2. Actual sparse residual, not surrogate samples

Reimplemented the packed canonical Huffman decoder from upstream TriplingMersenneSupport.lean; 295 chunks, 18,822 physical rays. Reimplemented liveRay by solving each ray's arithmetic incidence and replaying the inclusive bit-length source pruning. For adjacent index j=0..65535, B=3178+4608*j, c=298+432*j:
- 1,179 B in S; 11,668 c in S; 221 pairs have both in S.
- All 1,179 B pass Residual11 in the exact finite reimplementation: test4 false and Class11 false. For fullPair and shortAncestor, enumerate all affordable starting values and their forward iterates through B.log2+1 (exactly equivalent to upstream search). In this range clock B equals B.log2+1. Enumerate the exact bank rectangle and check both forward arms. Class11 requires both actual sparse gate parents, tested directly.
- Adjacent exits: direct 173, PP factor-six 637, off-profile 369. Among 221 rank-paid c-in-S pairs, direct 32, PP 174, off-profile 15.
- Enumerating every request occurrence with source <=2,000,000 gives 55,449 occurrences, 34,509 distinct sources, 15,051 live requested sources, 188 strict running-max breakpoints. The adaptive wallet median ratio to floor(B/196609) is about 627.77 (minimum 324.42, maximum 21734; denominator max(1,floor(B/K))).
- With the same original inclusive binary horizon and adaptive wallet: 65 both-endpoint label certificates (all forward; inverse search adds no further both-arm successes), 836 additional parents with exactly one paid endpoint. 32 adjacent direct certificates with c in S; 31 adjacent direct certificates with c paid through the wallet. Exact union 116 parents, leaving 1063 in this particular bounded census. These are finite counts, not global progress, and the conditional source-rule theorem is still awaiting independent Lean audit.

Example j=630: B=2906218, W=53358 versus uniform floor(B/K)=14. The blocker source is 53359 requesting parent 3035530 (zero-based request ray 58). B is sparse by ray 128 at cofactor 8, source 765423. The forward routes reach 51086 in 9 steps from B and 40915 in 22 steps from 9B-1. Both are affordable under the adaptive wallet. No appeal to eventual termination or to a larger clock is used.

Example j=2800: B=12905578 is sparse by ray 1724 (source 738075+497664*5=3226395, parent 2952298+1990656*5=B). c=1209898 is sparse by ray 0 (source 615+576*8401=4839591). The adjacent collapse has h=1, x=13781494 and one odd step in the factor-three exit, followed by direct meeting. This is a rank-paid adjacent certificate.

## 3. Reproduce the exact bounded audit

Save the following as audit.cjs and run Node.js with a local copy of the pinned upstream TriplingMersenneSupport.lean as argv[2]. The core algorithms were executed using BigInt against the retrieved source in this run; this consolidated listing is provided for replay and has not separately been run as a standalone file. It prints the decoded table SHA-256 for comparison against the upstream stated 43684ded9aca61364c806e8d2e063adb014675841b922bb61547d91ecd30a1e5. Digest verification was not available in the execution environment. All source and parent arithmetic uses BigInt.

```javascript
const fs=require('node:fs'), crypto=require('node:crypto'), assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8');
const books=["sourceDeltas","sourceStrides","parentResiduals","indexStrides"].map(n=>[...src.split("def "+n+" :")[1].split("\ndef ")[0].matchAll(/#\[([^\]]*)\]/g)].map(m=>m[1].trim()?m[1].split(",").map(s=>BigInt(s.trim())):[]));
const abc="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_", rays=[[615n,576n,154n,144n],[12799n,6912n,136522n,73728n]];
for(const [,count,prev,str] of src.split("def chunks :")[1].split("\nprivate def")[0].matchAll(/\((\d+),\s*(\d+),\s*"([A-Za-z0-9_-]+)"\)/g)){
 let n=BigInt(prev),bits=0n;
 for(let i=str.length-1;i>=0;i--)bits=bits*64n+BigInt(abc.indexOf(str[i]));
 const read=book=>{let p=0;for(const row of book){p=2*p+Number(bits&1n);bits>>=1n;if(p<row.length)return row[p];p-=row.length}throw Error("bad code")};
 for(let i=0;i<Number(count);i++){n+=read(books[0]);let s=read(books[1]),off=read(books[2]),d=read(books[3]),k=d*n/s+off;assert(n>=0n&&s>0n&&k>=0n&&d>0n);rays.push([n,s,10n+144n*k,144n*d]);}
}
assert.equal(rays.length,18822);
console.log('decoded digest',crypto.createHash('sha256').update(rays.map(([n,s,p,d])=>[n,s,(p-10n)/144n,d/144n].join('\t')).join('\n')+'\n').digest('hex'));
const N=65536,limit=2000000,K=196609n,T=x=>x&1n?(3n*x+1n)/2n:x/2n,size=x=>x.toString(2).length;
function survives(n){let x=n;for(let i=0;i<=size(n);i++){if(x>0n&&x<n)return false;x=T(x)}return true}
function gcd(a,b){return b?gcd(b,a%b):a}
function live(c){for(const [n,s,p,d] of rays){if(c>=p&&(c-p)%d===0n&&survives(n+s*((c-p)/d)))return true}return false}
function membership(b,m){const S=new Set();for(const [n,s,p,d] of rays){if(p>b+m*BigInt(N-1))continue;let period=m/gcd(m,d);for(let t=0n;t<period;t++){if((p+d*t-b)%m)continue;for(let u=t;;u+=period){let j=(p+d*u-b)/m;if(j>=BigInt(N))break;if(j>=0n&&!S.has(Number(j))&&survives(n+s*u))S.add(Number(j))}break}}return S}
const SB=membership(3178n,4608n),SC=membership(298n,432n);
assert.equal(SB.size,1179);assert.equal(SC.size,11668);
const maxB=3178n+4608n*BigInt(N-1),maxDepth=size(maxB),index=new Map();
for(let y=1n;y<=maxB/K;y++){let x=y;for(let d=0;d<=maxDepth;d++){if(!index.has(x))index.set(x,[]);const rows=index.get(x);if(!rows.some(([yy,dd])=>yy<=y&&dd<=d))rows.push([y,d]);x=T(x)}}
function ancestor(B,x,d){return (index.get(x)||[]).some(([y,j])=>y*K<=B&&j<=d)}
function fwd(x,w,d){for(let j=0;j<=d;j++){if(x>0n&&x<=w)return true;x=T(x)}return false}
function bank(B,Z){for(let d=0;d<size(B+1n);d++){let u=(Z<<BigInt(d))+1n;for(let h=0;h<size(B+1n);h++){const y=(u<<BigInt(h))-1n;if(y>0n&&y*K<=B)return true;if(u%3n)break;u/=3n;}}return false}
function residual(B){let hi=9n*B-1n,d=size(B),lo=fwd(B,B/K,d),up=fwd(hi,B/K,d),al=ancestor(B,B,d),ah=ancestor(B,hi,d);assert(d<=64*(size(BigInt(d-1))-1+8));
 if(((lo||bank(B,B))&&(up||bank(B,6n*B-1n)))||(lo&&ah)||(al&&ah))return false;
 let k=(B-10n)/144n;if(k>=12374n&&(k-12374n)%19683n===0n){let t=(k-12374n)/19683n;if(live(10n+144n*(10300n+16384n*t))&&live(10n+144n*(7725n+12288n*t)))return false}return true}
const req=new Map();let occurrences=0;for(const [n,s,p,d] of rays){for(let x=n,y=p;x<=BigInt(limit);x+=s,y+=d){let v=Number(x);if(!req.has(v)||y>req.get(v))req.set(v,y);occurrences++}}
let peak=0n,breaks=[],liveCount=0;for(const [x,p] of [...req].sort((a,b)=>a[0]-b[0])){if(x<=1||!survives(BigInt(x)))continue;liveCount++;if(p>peak){peak=p;breaks.push([x,p])}}
assert.deepEqual([occurrences,req.size,liveCount,breaks.length],[55449,34509,15051,188]);
function wallet(B){for(const [x,p] of breaks)if(p>=B)return BigInt(x-1);return BigInt(limit)}
function back(x,w,d){if(x>0n&&x<=w)return true;if(!d||2n**BigInt(d)*(x+1n)>3n**BigInt(d)*(w+1n))return false;return (x%3n===2n&&back((2n*x-1n)/3n,w,d-1))||back(2n*x,w,d-1)}
function label(x,w,d){return fwd(x,w,d)||back(x,w,d)}
function adj(j){let x=4525n+6561n*BigInt(j);while(x%4n===1n)x=1n+3n*(x-1n)/4n;if(x%8n===4n)return 'direct';if(x%8n===0n)return 'pp';if(x%4n===2n){let z=(3n*x+2n)/4n;while(z&1n)z=T(z);return z%4n===2n?'direct':'pp'}return 'off'}
let counts={res:0,paid:0,direct:0,pp:0,off:0,paidDirect:0,paidPP:0,paidOff:0,bothForward:0,bothAny:0,oneAny:0,adjWalletDirect:0,union:0};
for(const j of SB){let B=3178n+4608n*BigInt(j),c=298n+432n*BigInt(j),W=wallet(B),d=size(B);
 assert(residual(B));counts.res++;let kind=adj(j);counts[kind]++;let sparse=SC.has(j);
 if(sparse){counts.paid++;counts[{direct:'paidDirect',pp:'paidPP',off:'paidOff'}[kind]]++}
 let l=label(B,W,d),r=label(9n*B-1n,W,d);if(l&&r){counts.bothAny++;if(fwd(B,W,d)&&fwd(9n*B-1n,W,d))counts.bothForward++}else if(l||r)counts.oneAny++;
 let aw=kind==='direct'&&label(c,W,d)&&label(9n*c-1n,W,d);if(aw)counts.adjWalletDirect++;
 if(l&&r||kind==='direct'&&sparse||aw)counts.union++;
}
assert.deepEqual(counts,{res:1179,paid:221,direct:173,pp:637,off:369,paidDirect:32,paidPP:174,paidOff:15,bothForward:65,bothAny:65,oneAny:836,adjWalletDirect:31,union:116});
console.log(counts);
```

Inverse pruning is sound: at each reverse step x+1 decreases by at most factor 2/3, so if 2^d*(x+1)>3^d*(W+1), no inverse endpoint within d steps can be paid.

## 4. Highest-priority next steps

Formalize adaptive interval using upstream sourceRule, sparse_of_request, drops_sound and rank_at_sparse; then certify a finite maximal-request checker that avoids scanning arbitrary x by traversing only actual ray occurrences. Apply it to each actual residual wallet, including the explicit cofinal Mersenne family (which is not in the adjacent k=22 mod32 subfamily: its k=20 mod32). There are 836 one-arm successes with the new wallet in the finite adjacent census; prioritize paying the other arm via symbolic orbit/bridge transport. Establish a uniform adaptive budget bound or symbolic rank-preserving route on the remaining cofinal families. Independent Lean compilation and transitive axiom outputs for the pinned upstream and this lemma remain outstanding; local lean/lake absent, git DNS unavailable. Do not describe the census as a universal proof or the old fixed-wallet residual as fully closed.
