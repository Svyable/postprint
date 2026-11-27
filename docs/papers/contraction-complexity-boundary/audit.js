"use strict";
function encode(n,clauses){
 if(!Number.isSafeInteger(n)||n<0||!Array.isArray(clauses)||!clauses.every(c=>Array.isArray(c)&&c.length<=3&&c.every(x=>Number.isSafeInteger(x)&&x!==0&&Math.abs(x)<=n)))throw Error("bad formula");
 const vertices=[],edges=[],occ=Array.from({length:n},()=>[]);
 function node(side,kind,signs=[]){const i=vertices.length;vertices.push({side,kind,signs,scope:[]});return i}
 function edge(a,b){const i=edges.length;edges.push([a,b]);vertices[a].scope.push(i);vertices[b].scope.push(i)}
 for(const c of clauses){
  const v=node(1,"clause",c.map(x=>x>0));
  for(const x of c){const u=node(0,"equal");edge(u,v);occ[Math.abs(x)-1].push(u)}
 }
 for(const list of occ)for(let i=1;i<list.length;i++){const v=node(1,"equal");edge(list[i-1],v);edge(list[i],v)}
 return {n,unused:occ.filter(x=>!x.length).length,vertices,edges};
}

function structural(net){
 const {vertices,edges}=net;
 for(let i=0;i<edges.length;i++){const [a,b]=edges[i];if(a===b||vertices[a].side===vertices[b].side||vertices[a].scope.filter(x=>x===i).length!==1||vertices[b].scope.filter(x=>x===i).length!==1)throw Error("edge structure")}
 for(let i=0;i<vertices.length;i++){const v=vertices[i];if(v.scope.length>3||v.scope.some(e=>!edges[e]?.includes(i)))throw Error("degree/scope")}
 return {vertices:vertices.length,edges:edges.length,maximum_degree:Math.max(0,...vertices.map(x=>x.scope.length)),bipartite:true};
}

function factors(net){
 return net.vertices.map(v=>{
  const d=v.scope.length,table=Array.from({length:2**d},(_,x)=>{
   if(v.kind==="equal")return x===0||x===2**d-1?1n:0n;
   if(v.kind==="clause")return v.signs.some((sign,i)=>Boolean((x>>i)&1)===sign)?1n:0n;
   throw Error("unknown vertex type")
  });
  return {scope:v.scope.slice(),table}
 });
}

function plan(net){
 structural(net);
 let scopes=net.vertices.map(v=>v.scope.slice()),remaining=new Set(net.edges.map((_,i)=>i)),order=[],width=0;
 while(remaining.size){
  let best=null,bestScope=[];
  for(const e of remaining){const u=[...new Set(scopes.filter(x=>x.includes(e)).flat())];if(best===null||u.length<bestScope.length){best=e;bestScope=u}}
  width=Math.max(width,bestScope.length);order.push(best);scopes=scopes.filter(x=>!x.includes(best));scopes.push(bestScope.filter(x=>x!==best));remaining.delete(best);
 }
 return {order,width};
}

function verifyPlan(net,c){
 try{structural(net);if(!Array.isArray(c.order)||c.order.length!==net.edges.length||new Set(c.order).size!==net.edges.length||!c.order.every(e=>Number.isInteger(e)&&e>=0&&e<net.edges.length))return false;
 let scopes=net.vertices.map(v=>v.scope.slice()),width=0;
 for(const e of c.order){const u=[...new Set(scopes.filter(x=>x.includes(e)).flat())];width=Math.max(width,u.length);scopes=scopes.filter(x=>!x.includes(e));scopes.push(u.filter(x=>x!==e))}
 return width===c.width;
 }catch{return false}
}

function contract(net,c,maxWidth=20){
 if(!verifyPlan(net,c))throw Error("invalid plan");
 if(c.width>maxWidth||maxWidth>24)throw Error("width exceeds laboratory cap");
 const modulus=1n<<BigInt(net.n+1);let fs=factors(net);
 for(const e of c.order){
  const active=fs.filter(f=>f.scope.includes(e));fs=fs.filter(f=>!f.scope.includes(e));
  const union=[...new Set(active.flatMap(f=>f.scope))].filter(x=>x!==e);
  const positions=new Map(union.map((x,i)=>[x,i]));
  const table=Array.from({length:2**union.length},(_,mask)=>{
   let sum=0n;
   for(let bit=0;bit<2;bit++){let product=1n;for(const f of active){let index=0;for(let i=0;i<f.scope.length;i++){const v=f.scope[i];index+=(v===e?bit:(mask>>positions.get(v))&1)*2**i}product=product*f.table[index]%modulus;if(product===0n)break}sum=(sum+product)%modulus}
   return sum
  });
  fs.push({scope:union,table})
 }
 let count=1n;for(const f of fs){if(f.scope.length)throw Error("uncontracted scope");count=count*f.table[0]%modulus}
 return count*(1n<<BigInt(net.unused))%modulus;
}

function direct(n,clauses){
 if(n>20)throw Error("direct oracle cap");let z=0n;
 for(let x=0;x<2**n;x++)if(clauses.every(c=>c.some(l=>Boolean((x>>(Math.abs(l)-1))&1)===(l>0))))z++;
 return z;
}

function audit(){
 let formulas=0,maxWidth=0,maxEdges=0,rejected=0,degree3=0;
 function check(n,c){const net=encode(n,c),s=structural(net),p=plan(net);if(s.edges>9*c.length||s.maximum_degree>3)throw Error("size");const z=contract(net,p),expect=direct(n,c);if(z!==expect)throw Error("oracle mismatch "+JSON.stringify({n,c}));
 if(verifyPlan(net,{...p,width:p.width+1}))throw Error("bad width accepted");rejected++;if(p.order.length){const order=p.order.slice();order[0]=-1;if(verifyPlan(net,{...p,order}))throw Error("bad order accepted");rejected++}
 formulas++;maxWidth=Math.max(maxWidth,p.width);maxEdges=Math.max(maxEdges,s.edges);if(s.maximum_degree===3)degree3++;
 }
 const clauses=[[]];for(let code=1;code<27;code++){let a=code,c=[];for(let i=1;i<=3;i++){const d=a%3;a=Math.floor(a/3);if(d)c.push(d===1?i:-i)}clauses.push(c)}
 check(3,[]);for(const c of clauses){check(3,[c]);for(const d of clauses)check(3,[c,d])}
 // All triples from a fixed family of 8 signed 3-literal clauses.
 const full=clauses.filter(c=>c.length===3);for(const a of full)for(const b of full)for(const c of full)check(3,[a,b,c]);
 let state=1729;function rnd(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
 for(let k=0;k<256;k++){const n=1+rnd(6),m=1+rnd(5),c=[];for(let j=0;j<m;j++){const a=[];for(let t=0;t<1+rnd(3);t++)a.push((rnd(2)?1:-1)*(1+rnd(n)));c.push(a)}check(n,c)}
 check(0,[]);check(0,[[]]);check(6,[[1],[1,-1,1]]);check(1,Array.from({length:64},(_,i)=>[i===63?-1:1]));
 return {formulas,independent_assignment_counts:formulas,invalid_plan_certificates_rejected:rejected,degree_three_instances:degree3,max_elimination_width:maxWidth,max_network_edges:maxEdges,mismatches:0,scope:"All ordered 0–2 clause formulas on three variables with clauses choosing at most one sign per variable (including empty clauses); all triples of full signed 3-literal clauses; 256 reproducibly generated small formulas; four special cases."};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
