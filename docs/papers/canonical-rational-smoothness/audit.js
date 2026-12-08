"use strict";
function mod(a,p){return (a%p+p)%p}

function trim(a){while(a.length&&a[a.length-1]===0)a.pop();return a}

function digits(n,p,d){const a=[];for(let i=0;i<d;i++){a.push(n%p);n=Math.floor(n/p)}return trim(a)}

function inv(a,p){for(let b=1;b<p;b++)if(a*b%p===1)return b;throw Error("nonunit")}

function scale(a,b,p){return trim(a.map(x=>mod(x*b,p)))}

function mul(a,b,p){if(!a.length||!b.length)return [];const c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j],p);return trim(c)}

function divrem(a,b,p){if(!b.length)throw Error("division by zero");const r=a.slice(),q=Array(Math.max(0,a.length-b.length+1)).fill(0),s=inv(b.at(-1),p);while(r.length>=b.length){const k=r.length-b.length,c=mod(r.at(-1)*s,p);q[k]=c;for(let i=0;i<b.length;i++)r[k+i]=mod(r[k+i]-c*b[i],p);trim(r)}return [trim(q),r]}

function gcd(a,b,p){while(b.length){[a,b]=[b,divrem(a,b,p)[1]]}return a.length?scale(a,inv(a.at(-1),p),p):[]}

function monics(p,d){return Array.from({length:p**d},(_,i)=>{const a=digits(i,p,d);while(a.length<d)a.push(0);return [...a,1]})}

function irreducible(f,p){const d=f.length-1;for(let j=1;j<=Math.floor(d/2);j++)for(const h of monics(p,j))if(!divrem(f,h,p)[1].length)return false;return d>=1}

function maxFactor(a,p){let r=a.slice(),k=0;for(let j=1;j<r.length;j++)for(const f of monics(p,j))if(irreducible(f,p)){while(r.length>=f.length){const [q,s]=divrem(r,f,p);if(s.length)break;r=q;k=j}}return Math.max(k,r.length-1)}

function reconstruct(p,f,x,a,b){const d=f.length-1,n=a+b+2,cols=[];
 for(let j=0;j<=a;j++){const v=Array(d).fill(0);v[j]=1;cols.push(v)}
 for(let j=0;j<=b;j++){const r=divrem(mul(x,[...Array(j).fill(0),1],p),f,p)[1];cols.push(Array.from({length:d},(_,i)=>mod(-(r[i]||0),p)))}
 const M=Array.from({length:d},(_,i)=>cols.map(c=>c[i]));let rank=0,piv=[];
 for(let j=0;j<n&&rank<d;j++){let k=rank;while(k<d&&!M[k][j])k++;if(k===d)continue;[M[k],M[rank]]=[M[rank],M[k]];const v=inv(M[rank][j],p);M[rank]=M[rank].map(x=>mod(x*v,p));for(let i=0;i<d;i++)if(i!==rank&&M[i][j]){const t=M[i][j];M[i]=M[i].map((x,h)=>mod(x-t*M[rank][h],p))}piv.push(j);rank++}
 const free=Array.from({length:n},(_,i)=>i).find(i=>!piv.includes(i));if(free===undefined)throw Error("no kernel");const v=Array(n).fill(0);v[free]=1;for(let i=0;i<rank;i++)v[piv[i]]=mod(-M[i][free],p);
 let A=trim(v.slice(0,a+1)),B=trim(v.slice(a+1));if(!A.length||!B.length)throw Error("zero pair");const g=gcd(A,B,p);A=divrem(A,g,p)[0];B=divrem(B,g,p)[0];const t=inv(B.at(-1),p);A=scale(A,t,p);B=scale(B,t,p);
 return {A,B,nullity:n-rank};
}

function count(p,a,b,k){if(!Number.isInteger(p)||p<2||p>1000003||!Number.isInteger(a)||!Number.isInteger(b)||a<0||b<0||a+b>128||!Number.isInteger(k)||k<0)throw Error("count lab limits");for(let i=2;i*i<=p;i++)if(p%i===0)throw Error("prime required");
 const P=BigInt(p),limit=Math.min(k,Math.max(a,b)),I=Array(limit+1).fill(0n);for(let j=1;j<=limit;j++){let v=P**BigInt(j);for(let i=1;i<j;i++)if(j%i===0)v-=BigInt(i)*I[i];I[j]=v/BigInt(j)}
 const zero=()=>Array.from({length:a+1},()=>Array(b+1).fill(0n));const one=()=>{const z=zero();z[0][0]=1n;return z};
 function times(A,B){const C=zero();for(let i=0;i<=a;i++)for(let j=0;j<=b;j++)if(A[i][j])for(let u=0;u+i<=a;u++)for(let v=0;v+j<=b;v++)if(B[u][v])C[i+u][j+v]+=A[i][j]*B[u][v];return C}
 let G=one();for(let j=1;j<=limit;j++){let H=one();for(let x=j;x<=a;x+=j)H[x][0]=1n;for(let y=j;y<=b;y+=j)H[0][y]=1n;let e=I[j];while(e){if(e&1n)G=times(G,H);e>>=1n;if(e)H=times(H,H)}}
 let total=0n;for(const row of G)for(const x of row)total+=x;return (P-1n)*total;
}

function audit(){
 let fields=0,elements=0,representations=0,smoothCounts=0,fibers=0,degreeBounds=0;
 for(const [p,dmax] of [[2,6],[3,4],[5,3]])for(let d=1;d<=dmax;d++)for(const f of monics(p,d))if(irreducible(f,p)){
  fields++;const q=p**d;for(let a=0;a<d;a++){const b=d-1-a;degreeBounds++;const bins=Array(Math.max(a,b)+1).fill(0n);
   const pairs=new Map();for(let i=1;i<p**(a+1);i++){const A=digits(i,p,a+1);for(let j=1;j<p**(b+1);j++){const B=digits(j,p,b+1);for(let x=1;x<q;x++){const X=digits(x,p,d);if(JSON.stringify(divrem(mul(X,B,p),f,p)[1])===JSON.stringify(A)){if(!pairs.has(x))pairs.set(x,[]);pairs.get(x).push([A,B]);break}}}}
   for(let x=1;x<q;x++){const X=digits(x,p,d),c=reconstruct(p,f,X,a,b),{A,B}=c,expected=p**(1+Math.min(a-A.length+1,b-B.length+1))-1;const list=pairs.get(x)||[];
    if(list.length!==expected||c.nullity!==1+Math.min(a-A.length+1,b-B.length+1)||JSON.stringify(divrem(mul(X,B,p),f,p)[1])!==JSON.stringify(A)||gcd(A,B,p).length!==1||B.at(-1)!==1)throw Error("reconstruction or fiber");
    const canonical=list.filter(([u,v])=>v.at(-1)===1&&gcd(u,v,p).length===1);if(canonical.length!==1||JSON.stringify(canonical[0])!==JSON.stringify([A,B]))throw Error("uniqueness");representations+=list.length;fibers++;elements++;
    const k=Math.max(maxFactor(A,p),maxFactor(B,p));for(let j=k;j<bins.length;j++)bins[j]++;
   }
   for(let k=0;k<bins.length;k++){if(count(p,a,b,k)!==bins[k])throw Error("smooth count");smoothCounts++}
  }
 }
 return {fields,degree_splits:degreeBounds,target_reconstructions:elements,explicit_pair_witnesses:representations,fiber_checks:fibers,smooth_count_checks:smoothCounts,mismatches:0,scope:"All monic irreducible moduli over F2 (degree <=6), F3 (<=4), F5 (<=3); every split a+b=d-1, every nonzero residue; direct pair enumeration, canonical uniqueness, nullity and exact smooth counts."};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify({audit:audit(),examples:[2,4,8,16,32].map(k=>({k,count:count(2,31,32,k).toString()}))},null,2));
