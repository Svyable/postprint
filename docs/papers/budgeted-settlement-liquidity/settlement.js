"use strict";
function solve(out, incoming, k) {
  let cumulative=0, reserve=0, peak=0, delayed=[];
  const deficits=[];
  for(let t=0;t<out.length;t++){
    cumulative+=out[t];
    let nominal=0;const active=[];
    incoming.forEach(([amount,early,late],i)=>{if(early<=t)nominal+=amount;if(early<=t&&t<late)active.push([amount,i]);});
    active.sort((a,b)=>b[0]-a[0]||a[1]-b[1]);
    const worst=active.slice(0,k);
    const d=cumulative-nominal+worst.reduce((s,a)=>s+a[0],0);
    deficits.push(d);
    if(d>reserve){reserve=d;peak=t;delayed=worst.map(a=>a[1]);}
  }
  const arrival=incoming.map((p,i)=>delayed.includes(i)?p[2]:p[1]);
  return {reserve,peak,arrival,deficits};
}

function required(out,incoming,arrival){
  let cash=0,need=0;
  for(let t=0;t<out.length;t++){for(let i=0;i<incoming.length;i++)if(arrival[i]===t)cash+=incoming[i][0];cash-=out[t];need=Math.max(need,-cash);}
  return need;
}

function brute(out,incoming,k){
  let best=0;const times=[];
  function visit(i,budget){if(i===incoming.length){best=Math.max(best,required(out,incoming,times));return;}
    const [,early,late]=incoming[i];
    for(let t=early;t<=late;t++){const cost=Number(t>early);if(cost<=budget){times[i]=t;visit(i+1,budget-cost);}}
  }visit(0,k);return best;
}

function run(){
  const opts=[];for(let a=1;a<=2;a++)for(let e=0;e<3;e++)for(let l=e;l<3;l++)opts.push([a,e,l]);
  let cases=0, models=0;
  function visit(arr,n){if(arr.length<n){for(const p of opts)visit([...arr,p],n);return;}
    for(let mask=0;mask<8;mask++){const out=[0,1,2].map(t=>2*((mask>>t)&1));models++;
      for(let k=0;k<=n;k++){const s=solve(out,arr,k);if(s.reserve!==brute(out,arr,k)||required(out,arr,s.arrival)!==s.reserve||s.arrival.filter((t,i)=>t>arr[i][1]).length>k||s.arrival.some((t,i)=>t<arr[i][1]||t>arr[i][2]))throw Error("Mismatch "+JSON.stringify({out,arr,k,s}));cases++;}
    }
  }for(let n=0;n<=3;n++)visit([],n);
  const example={out:[100,20,0],incoming:[[60,0,2],[40,0,2],[30,0,2]]};
  const reserves=[0,1,2,3].map(k=>solve(example.out,example.incoming,k).reserve);
  if(reserves.join(",")!=="0,50,90,120")throw Error("Example mismatch");
  return {models,cases,mismatches:0,example:{...example,reserves}};
}

if (typeof module !== "undefined" && typeof require !== "undefined" && require.main === module) console.log(JSON.stringify(run(),null,2));
