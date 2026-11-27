"use strict";
function audit(){
  const mod=(a,p)=>((a%p)+p)%p;
  function pow(x,e,n){let z=1;for(let i=0;i<e;i++)z=z*x%n;return z;}
  let filter=0,quotient=0,spurious=0,valuation=0;
  for(let m=2;m<=16;m++)for(let w=1;w<=8;w++)for(let x=-w*(m-1);x<=2*w*(m-1);x++){
    let product=1n;for(let j=-w;j<=2*w;j++){const z=BigInt(x-j*m);product*=z*z;}
    if((product===0n)!==(x%m===0))throw Error("filter");filter++;
  }
  for(const p of [2,3,5,7])for(let f=0;f<p;f++)for(let a=0;a<p;a++)for(let b=0;b<p;b++){
    let bad=0,good=0;
    for(let q=0;q<p;q++)for(let r=0;r<p;r++){
      if(mod(a*b-q*f-r,p)===0){bad++;if(q===0)good++;}
    }
    if(good!==1||bad!==p)throw Error("quotient");quotient++;spurious+=bad-good;
  }
  for(const p of [2,3,5,7])for(let k=1;p**k<=128;k++)for(let e=1;e<=8;e++){
    const n=p**k, counts=Array(n).fill(0);for(let x=0;x<n;x++)counts[pow(x,e,n)]++;
    for(let c=0;c<n;c++){
      let expected=0;
      if(c===0)expected=p**(k-Math.ceil(k/e));
      else {
        let v=0,u=c;while(u%p===0){u/=p;v++;}
        if(v%e===0){const r=v/e,small=p**(k-v);let unit=0;for(let y=1;y<small;y++)if(y%p!==0&&pow(y,e,small)===u%small)unit++;
          expected=p**(v-r)*unit;}
      }
      if(expected!==counts[c])throw Error("valuation");valuation++;
    }
  }
  const rsa=[0,1,2,3].map(x=>pow(x,3,4));if(rsa.includes(2))throw Error("RSA counterexample");
  return {filter_cases:filter,quotient_instances:quotient,spurious_witnesses:spurious,valuation_cases:valuation,total_checks:filter+quotient+valuation+1,unexpected_mismatches:0,rsa_counterexample:{N:4,e:3,c:2,cubes:rsa},scope:"Synthetic tiny algebra only; no cryptographic-scale implementation or formal verification."};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
