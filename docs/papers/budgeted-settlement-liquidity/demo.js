"use strict";
const control=document.getElementById("budget"),output=document.getElementById("demo-result"),witness=document.getElementById("demo-witness"),curve=document.getElementById("demo-curve");
function update(){
 const k=Number(control.value),o=[100,20,0],p=[[60,0,2],[40,0,2],[30,0,2]],s=solve(o,p,k);
 output.textContent="Minimum opening reserve: "+s.reserve+" units";
 witness.textContent="Worst-case arrival slots: "+s.arrival.join(", ")+". Peak deficit slot: "+s.peak+". Worst deficits by slot: "+s.deficits.join(", ")+".";
 curve.querySelectorAll("[data-k]").forEach(el=>{el.style.opacity=Number(el.dataset.k)===k?"1":".35";});
}
control.addEventListener("input",update);update();
