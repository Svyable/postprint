"use strict";
function field(q){
 if(!Number.isSafeInteger(q)||q<2||q>1000003)throw Error("field size outside lab");
 const binary=q===4||q===8;
 if(!binary)for(let j=2;j*j<=q;j++)if(q%j===0)throw Error("prime or F4/F8 required");
 const mod=x=>(x%q+q)%q,sub=binary?(a,b)=>a^b:(a,b)=>mod(a-b);
 const mul=binary?(a,b)=>{let c=0;while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&q)a^=q===4?7:11}return c}:(a,b)=>a*b%q;
 function inv(x){if(!x)throw Error("zero inverse");let y=1,e=q-2;while(e){if(e%2)y=mul(y,x);x=mul(x,x);e=Math.floor(e/2)}return y}
 return {q,sub,mul,inv};
}

function addCount(M,k,v){M.set(k,(M.get(k)||0n)+v)}

function context(q,U,m){
 const K=field(q);if(!Array.isArray(U)||!U.length||U.length>q||new Set(U).size!==U.length||!U.every(x=>Number.isInteger(x)&&x>=0&&x<q)||!Number.isInteger(m)||m<1||m>32)throw Error("invalid input");
 const t=BigInt(U.length),Q=BigInt(q),g=Q-1n,A=t*(Q-t),B=t*(t-1n),L=A+g*B;
 const weights=Array.from({length:m+1},(_,i)=>{const a=A**BigInt(i);return [a,(L**BigInt(i)-a)/g]});
 const sum=P=>{let z=0n;for(const x of P.values())z+=x;return z};
 const potential=(P,left)=>{const [a,c]=weights[left];return a*(P.get(1)||0n)+c*sum(P)};
 const translate=b=>U.map(u=>K.sub(u,b)).filter(Boolean);
 function events(P,left){
  const E=new Map(U.map(b=>[b,0n])),members=new Set(U),[a,c]=weights[left],total=sum(P),diag=P.get(1)||0n;
  let equations=0;
  for(const [r,w] of P){if(r===1)continue;const inv=K.inv(K.sub(1,r));for(const u of U)for(const v of U)if(u!==v){const b=K.mul(K.sub(v,K.mul(r,u)),inv);addCount(E,b,w);equations++}}
  function score(b){const k=t-(members.has(b)?1n:0n);return a*(k*diag+(E.get(b)||0n))+c*total*k*k}
  let generic=null;if(E.size<q){let b=0;while(E.has(b))b++;generic=b}
  let beta=null,best=null;function consider(b){const z=score(b);if(best===null||z<best||(z===best&&b<beta)){beta=b;best=z}}
  for(const b of E.keys())consider(b);if(generic!==null)consider(generic);
  return {beta,best,score,exceptions:E.size,equations,candidates:E.size+Number(generic!==null),generic};
 }
 function update(P,b){
  const F=translate(b),H=new Map();for(const y of F){const yi=K.inv(y);for(const x of F)addCount(H,K.mul(x,yi),1n)}
  const next=new Map();for(const [r,w] of P)for(const [s,v] of H)addCount(next,K.mul(r,s),w*v);return next;
 }
 function directScore(P,b,left){const F=translate(b),[a,c]=weights[left];let z=0n;for(const x of F)for(const y of F)z+=P.get(K.mul(y,K.inv(x)))||0n;return a*z+c*sum(P)*BigInt(F.length)**2n}
 return {K,U,m,Q,potential,events,update,directScore,translate};
}

function construct(q,U,m){
 const c=context(q,U,m);let P=new Map([[1,1n]]),trace=[];
 for(let i=0;i<m;i++){const left=m-i-1,h=P.size,e=c.events(P,left),before=c.potential(P,left+1);if(e.best*c.Q>before)throw Error("expectation increased");P=c.update(P,e.beta);if(c.potential(P,left)!==e.best)throw Error("update mismatch");
 trace.push({beta:e.beta,support_before:h,support_after:P.size,exceptions:e.exceptions,candidates:e.candidates,equations:e.equations,scaled_before:before.toString(),scaled_after:e.best.toString(),remaining:left})}
 return {q,U,m,trace,collision_count:(P.get(1)||0n).toString()};
}

function oracle(q,U,betas){
 const K=field(q);let R=new Map([[1,1n]]);
 for(const b of betas){const next=new Map();for(const [x,w] of R)for(const u of U){const y=K.sub(u,b);if(y)addCount(next,K.mul(x,y),w)}R=next}
 let C=0n;for(const w of R.values())C+=w*w;return {collision:C,support:R.size};
}

function verify(cert){
 try{const actual=construct(cert.q,cert.U,cert.m);return actual.collision_count===cert.collision_count&&JSON.stringify(actual.trace)===JSON.stringify(cert.trace)&&oracle(cert.q,cert.U,cert.trace.map(x=>x.beta)).collision.toString()===cert.collision_count}catch{return false}
}

function audit(){
 let instances=0,steps=0,scoreChecks=0,certificates=0,tampered=0,denseChecks=0;
 for(const q of [2,3,4,5,7,8])for(let mask=1;mask<2**q;mask++){
 const U=Array.from({length:q},(_,i)=>i).filter(i=>mask&(1<<i));for(const m of [1,2,3]){
 const cert=construct(q,U,m),c=context(q,U,m);if(!verify(cert))throw Error("certificate");certificates++;
 if(verify({...cert,collision_count:(BigInt(cert.collision_count)+1n).toString()}))throw Error("tampered count");tampered++;
 const altered=cert.trace.map(x=>({...x}));altered[0].candidates++;if(verify({...cert,trace:altered}))throw Error("tampered trace");tampered++;
 let P=new Map([[1,1n]]),betas=[];for(let i=0;i<m;i++){const left=m-i-1,e=c.events(P,left);let best=null,beta=0;
 for(let b=0;b<q;b++){const s=c.directScore(P,b,left);if(s!==e.score(b))throw Error("score mismatch");if(best===null||s<best){best=s;beta=b}scoreChecks++}
 if(beta!==e.beta||best!==e.best)throw Error("argmin mismatch");P=c.update(P,beta);betas.push(beta);const o=oracle(q,U,betas);if(o.collision!==(P.get(1)||0n))throw Error("oracle");
 if(o.support>(q-1)/2){if(P.size!==q-1)throw Error("dense support lemma");denseChecks++}steps++}instances++;
 }}
 const large=construct(1000003,[0,1,2,4],4);if(!verify(large))throw Error("large certificate");const o=oracle(large.q,large.U,large.trace.map(x=>x.beta));if(o.collision.toString()!==large.collision_count)throw Error("large oracle");
 return {instances,steps,score_checks:scoreChecks,certificates,tampered_certificates_rejected:tampered,dense_support_checks:denseChecks,mismatches:0,large_sparse_example:{...large,product_support:o.support,total_candidates:large.trace.reduce((s,x)=>s+x.candidates,0),full_scan_candidates:large.q*large.m},scope:"All nonempty subsets of F2,F3,F4,F5,F7,F8 and m=1,2,3; each score compared with direct pair enumeration, each prefix collision with product histogram. One larger sparse example; not a dense construction at that field size."};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
