"use strict";
function mod(a,m){return (a%m+m)%m}

function gcd(a,b){while(b)[a,b]=[b,a%b];return a}

function lcm(a,b){return a/gcd(a,b)*b}

function inv(a,m){if(m===1)return 0;let u=1,v=0,x=mod(a,m),y=m;while(y){const q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1)throw Error("not invertible");return mod(u,m)}

function merge(r,L,s,d){const g=gcd(L,d);if((s-r)%g)return null;const D=d/g;const t=mod((s-r)/g*inv(L/g,D),D);return [r+L*t,L*D]}

function enumerate(ns){let z=[[]];for(const n of ns)z=z.flatMap(x=>Array.from({length:n},(_,j)=>[...x,j]));return z}

function scalar(P,k,ns){return P.map((x,i)=>mod(k*x,ns[i]))}

function equal(P,Q){return P.every((x,i)=>x===Q[i])}

function localLog(a,h,n){for(let i=0;i<n;i++)if(mod(a*i,n)===h)return i;return null}

function transfer(ns,P,Q,projections){
 let r=0,L=1;const rows=[];
 for(const i of projections){const n=ns[i],a=P[i],h=Q[i],d=localLog(a,mod(-a,n),n)+1,s=localLog(a,h,n);rows.push({i,d,s});if(s===null)return {status:"absent",reason:"image",rows};const next=merge(r,L,s,d);if(!next)return {status:"absent",reason:"incompatible",rows};[r,L]=next}
 const complete=scalar(P,L,ns).every(x=>x===0);
 const hit=equal(scalar(P,r,ns),Q);
 return {status:hit?"found":complete?"absent":"residual",r,L,complete,rows}
}

function audit(){
 let cases=0,found=0,absent=0,residual=0,complete=0,partial=0,congruences=0,localReject=0,crtReject=0;
 for(const ns of [[2,3],[4,6],[4,4],[2,3,4],[3,5,7],[2,2,2]]){const pts=enumerate(ns),M=ns.reduce(lcm,1);for(const P of pts)for(const Q of pts){
  let truth=null;for(let i=0;i<M;i++)if(equal(scalar(P,i,ns),Q)){truth=i;break}
  let D=1;while(!scalar(P,D,ns).every(x=>x===0))D++;
  for(let mask=0;mask<2**ns.length;mask++){const pr=ns.map((_,i)=>i).filter(i=>mask&(1<<i)),v=transfer(ns,P,Q,pr);cases++;
   if(v.status==="found"){if(v.r!==truth)throw Error("wrong least exponent");found++}
   if(v.status==="absent"){if(truth!==null)throw Error("false rejection");absent++;if(v.reason==="image")localReject++;if(v.reason==="incompatible")crtReject++}
   if(v.status==="residual"){if(v.complete||v.r>=v.L)throw Error("bad residual");residual++}
   if(v.L!==undefined){if(D%v.L||v.complete!==(D===v.L))throw Error("order certificate");if(v.complete)complete++;else partial++;
    for(let k=0;k<M;k++){const local=pr.every(i=>mod(P[i]*k,ns[i])===Q[i]);if(local!==(mod(k-v.r,v.L)===0))throw Error("coset mismatch");congruences++}
    const R=Q.map((x,i)=>mod(x-v.r*P[i],ns[i]));let z=null;for(let j=0;j<D/v.L;j++)if(equal(scalar(P,v.L*j,ns),R)){z=j;break}if((z===null?null:v.r+v.L*z)!==truth)throw Error("residual equivalence");
   }
  }
 }}
 return {cases,found,absent,residual,complete_order_certificates:complete,partial_order_certificates:partial,local_rejections:localReject,crt_rejections:crtReject,exponent_congruence_checks:congruences,mismatches:0,scope:"Every ordered P,Q and projection subset in Z/2×Z/3, Z/4×Z/6, Z/4×Z/4, Z/2×Z/3×Z/4, Z/3×Z/5×Z/7, Z/2×Z/2×Z/2; direct enumeration of all ambient exponent periods. Toy additive cyclic factors, not finite-field solver execution."}
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
