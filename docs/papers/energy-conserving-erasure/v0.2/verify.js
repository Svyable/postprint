"use strict";
function verify(){
 const assert=(b,s)=>{if(!b)throw Error(s)};
 const C=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
 const pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
 function checkWeighted(n,t,lo,hi,D){
  // Each record is [BigInt bitmask, positive BigInt numerator]; common denominator D.
  assert(n%2===1&&t>=1&&t<n&&D>0n,"parameters");let k=(n-1)/2,words=[...lo,...hi],checks=0,distances=0;
  for(const [b,S] of [lo,hi].entries()){
   let sum=0n;for(const [x,w] of S){assert(x>=0n&&x<(1n<<BigInt(n))&&pop(x)===k+b&&w>0n,"support/weight");sum+=w}assert(sum===D,"normalization");
  }
  for(let i=0;i<words.length;i++)for(let j=0;j<i;j++){assert(pop(words[i][0]^words[j][0])>t,"distance");distances++}
  function visit(E,start){if(E.length!==t){for(let i=start;i<=n-t+E.length;i++)visit([...E,i],i+1);return}
   for(const [b,S] of [lo,hi].entries()){
    let cnt=Array(2**t).fill(0n);for(const [x,w] of S){let z=0;for(let i=0;i<t;i++)if(x&(1n<<BigInt(E[i])))z+=2**i;cnt[z]+=w}
    for(let z=0;z<cnt.length;z++){assert(cnt[z]*C(n,k+b)===D*C(n-t,k+b-pop(BigInt(z))),"marginal");checks++}
   }
  }
  visit([],0);return {checks,distances};
 }
 // Nonuniform exact rational check: average two distinct doubly transitive orbits, if union distance permits.
 // Instead use a uniform simplex code expressed with non-reduced rational weights, and reject corrupt inputs.
 const smallN=7,smallMask=127n;let hi=[];
 for(let a=1;a<=7;a++){let x=0n;for(let u=1;u<=7;u++)if(pop(BigInt(a&u))%2)x|=1n<<BigInt(u-1);hi.push([x,3n])}
 let lo=hi.map(([x,w])=>[x^smallMask,w]),weighted=checkWeighted(7,2,lo,hi,21n),rejections=0;
 for(const bad of [lo.map(([x,w],i)=>[x,i===0?w+1n:w]),lo.map(([x,w],i)=>[i===0?lo[1][0]:x,w]),lo.map(([x,w],i)=>[x,i===0?1n:i===1?5n:w])]){
  try{checkWeighted(7,2,bad,hi,21n)}catch(e){rejections++}
 }
 assert(rejections===3,"invalid certificate accepted");
 const q=32,n=33,k=16,t=3,full=(1n<<33n)-1n;
 const seed=[1,2,3,8,10,13,15,16,17,20,22,24,25,28,30,31].reduce((s,i)=>s|(1n<<BigInt(i)),0n);
 function mul(a,b){let z=0;while(b){if(b&1)z^=a;b>>=1;a<<=1;if(a&32)a^=37}return z}
 const power=new Set();let p=1;for(let j=0;j<31;j++){power.add(p);p=mul(p,2)}assert(power.size===31&&p===1,"primitive element");
 let inv=[q];for(let a=1;a<q;a++){let b=1;while(b<q&&mul(a,b)!==1)b++;assert(b<q,"inverse");inv.push(b)}inv.push(0);
 const perms=Array.from({length:5},(_,j)=>Array.from({length:n},(_,i)=>i===q?q:i^(1<<j)));
 perms.push(Array.from({length:n},(_,i)=>i===q?q:mul(2,i)),inv);
 for(const perm of perms)assert(new Set(perm).size===n&&perm.every(i=>i>=0&&i<n),"permutation");
 // Verify actual generated action is transitive on ordered triples, not merely assume the group name.
 const triple=(a,b,c)=>a*n*n+b*n+c, tripleOrbit=[triple(0,1,2)],ts=new Set(tripleOrbit);
 for(let i=0;i<tripleOrbit.length;i++){let z=tripleOrbit[i],a=Math.floor(z/(n*n)),b=Math.floor(z/n)%n,c=z%n;for(const p of perms){let v=triple(p[a],p[b],p[c]);if(!ts.has(v)){ts.add(v);tripleOrbit.push(v)}}}
 assert(ts.size===n*(n-1)*(n-2),"not 3-transitive");
 function act(x,p){let y=0n;for(let i=0;i<n;i++)if(x&(1n<<BigInt(i)))y|=1n<<BigInt(p[i]);return y}
 const orbit=[seed],seen=new Set(orbit);let minWithin=n,minCross=n,edges=0;
 for(let i=0;i<orbit.length;i++){let x=orbit[i];assert(pop(x)===k,"weight");for(const p of perms){let y=act(x,p);edges++;if(!seen.has(y)){seen.add(y);orbit.push(y)}}}
 for(const x of orbit){if(x!==seed)minWithin=Math.min(minWithin,pop(x^seed));minCross=Math.min(minCross,pop(x^seed^full))}
 assert(minWithin>t&&minCross>t,"distance");
 let counts=[Array(8).fill(0n),Array(8).fill(0n)];
 for(const x of orbit){counts[0][Number(x&7n)]++;counts[1][Number((x^full)&7n)]++}
 for(let b=0;b<2;b++)for(let z=0;z<8;z++)assert(counts[b][z]*C(n,k+b)===BigInt(orbit.length)*C(n-t,k+b-pop(BigInt(z))),"representative marginal");
 let B=0;for(let r=0;r<=t;r++){let a=C(k,r)*C(k+1,t-r),b=C(k+1,r)*C(k,t-r);B+=Math.sqrt(Number(a*b))/Number(C(n,t))}
 return {weighted_certificate:weighted,invalid_certificates_rejected:rejections,projective:{n,t,seed:seed.toString(),orbit_size:orbit.length,ordered_triples:ts.size,generator_edges:edges,min_within:minWithin,min_cross:minCross,representative_pattern_counts:counts.map(a=>a.map(String)),fidelity:(1+B)/2},mismatches:0};
}
console.log(JSON.stringify(verify(),null,2));
