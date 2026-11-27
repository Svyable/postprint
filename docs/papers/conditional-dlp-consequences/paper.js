"use strict";
const run=document.getElementById("run-audit"),out=document.getElementById("audit-output");
run.addEventListener("click",()=>{try{out.textContent=JSON.stringify(audit(),null,2)}catch(e){out.textContent="Audit failed: "+e.message}});
const copy=document.getElementById("copy-code");
copy.addEventListener("click",async()=>{try{await navigator.clipboard.writeText(document.getElementById("code-sample").textContent);copy.textContent="Copied"}catch(e){copy.textContent="Select code to copy"}});
