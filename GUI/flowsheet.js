const $=i=>document.getElementById(i),NS="http://www.w3.org/2000/svg";let D=null;
const U={P1:["POND-1",130,100,"v"],P2:["POND-2",350,100,"v"],P3:["POND-3",570,100,"v"],SEP:["SEP-B",790,100,"v"],LIME:["CONV-R1",1010,100,"r"],
CS8:["CS-8",1010,280,"f"],SODA:["RCONV-3",790,280,"r"],CS9:["CS-9",570,280,"f"],R103:["R-103",350,280,"r"],CS10:["CS-10",130,280,"f"],
DRY:["CS-11",130,460,"d"],IN:["",20,100,"p"],OUT:["",400,460,"p"]};
const ST=[["IN","P1","S-01"],["P1","P2","S-02"],["P2","P3","S-03"],["P3","SEP","S-04"],["SEP","LIME","S-05"],["LIME","CS8",null,"S-06"],["CS8","SODA","S-07"],["SODA","CS9",null,"S-08"],
["CS9","R103","S-09"],["R103","CS10","S-11"],["CS10","DRY","WET-CAKE"],["DRY","OUT","Li2CO3-PROD"]];
// [unité, flux, côté u/d/l/r, i/o, décalage]
const SD=[["P1","V-01","u","o",0],["P1","SALT-1","d","o",0],["P2","V-02","u","o",0],["P2","SALT-2","d","o",0],["P3","V-03","u","o",0],["P3","SALT-3","d","o",0],["SEP","B-WASTE","d","o",0],
["LIME","S-LIME","u","i",0],["CS8","CAKE-1","d","o",0],["SODA","S-SODA-1","u","i",0],["CS9","CAKE-2","d","o",0],["R103","S-SODA-2","u","i",0],["CS10","ML-1","d","o",35],["CS10","WASH","l","i",0],["DRY","V-D101","d","o",0]];
// blocs de bilan : [nom, unités, entrées, sorties]
const BL=[["Bassin 1",["P1"],["S-01"],["S-02","V-01","SALT-1"]],["Bassin 2",["P2"],["S-02"],["S-03","V-02","SALT-2"]],["Bassin 3",["P3"],["S-03"],["S-04","V-03","SALT-3"]],
["SEP-B (bore)",["SEP"],["S-04"],["S-05","B-WASTE"]],["CONV-R1 + CS-8",["LIME","CS8"],["S-05","S-LIME"],["S-07","CAKE-1"]],["RCONV-3 + CS-9",["SODA","CS9"],["S-07","S-SODA-1"],["S-09","CAKE-2"]],
["R-103",["R103"],["S-09","S-SODA-2"],["S-11"]],["CS-10 (filtre + lavage)",["CS10"],["S-11","WASH"],["WET-CAKE","ML-1"]],["CS-11 (séchoir)",["DRY"],["WET-CAKE"],["Li2CO3-PROD","V-D101"]],
["GLOBAL",[],["S-01","S-LIME","S-SODA-1","S-SODA-2","WASH"],["V-01","V-02","V-03","SALT-1","SALT-2","SALT-3","B-WASTE","CAKE-1","CAKE-2","V-D101","Li2CO3-PROD","ML-1"]]];
const tot=n=>D&&D.flux[n]?Object.values(D.flux[n]).reduce((a,b)=>a+b,0):null,sm=a=>a.reduce((s,n)=>s+(tot(n)||0),0);
const e=(t,a,p)=>{const x=document.createElementNS(NS,t);for(const k in a)x.setAttribute(k,a[k]);(p||$("fs")).appendChild(x);return x};
function txt(x,y,s,anc,p,w){const t=e("text",{x,y,"text-anchor":anc||"middle"},p);if(w)t.style.fontWeight=700;t.textContent=s;return t}
function stream(x1,y1,x2,y2,flux,nom){const vert=x1==x2,g=e("g",{class:"s"});
 e("line",{x1,y1,x2,y2,stroke:"#2f8fe6","stroke-width":3,"marker-end":"url(#m)"},g);e("line",{x1,y1,x2,y2,stroke:"transparent","stroke-width":18},g);
 const mx=(x1+x2)/2,my=(y1+y2)/2,v=tot(flux),a=vert?"end":"middle",lx=vert?mx-9:mx,ly=vert?my-3:my-20;
 txt(lx,ly,nom||flux,a,g,1);if(v!=null)txt(lx,ly+14,v.toFixed(1)+" kg/h",a,g);g.onclick=()=>show(flux,nom)}
function show(f,n){if(!f||!D)return;const o=D.flux[f]||{},T=tot(f);$("pt").textContent="Flux "+(n||f);
 $("pc").innerHTML=`<table><tr><th>Espèce</th><th>kg/h</th><th>%</th></tr>${Object.entries(o).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`<tr><td>${k}</td><td>${v.toFixed(2)}</td><td>${(v/T*100).toFixed(1)}</td></tr>`).join("")}<tr><th>Total</th><th>${T.toFixed(2)}</th><th>100</th></tr></table>`}
function bloc(b){if(!D)return;const[n,,I,O]=b,li=a=>a.map(x=>`<tr><td>${x}</td><td>${(tot(x)||0).toFixed(2)}</td></tr>`).join("");
 $("pt").textContent="Bilan : "+n;$("pc").innerHTML=`<table><tr><th>Entrées</th><th>kg/h</th></tr>${li(I)}<tr><th>Sorties</th><th></th></tr>${li(O)}<tr><th>Écart</th><th>${(sm(I)-sm(O)).toFixed(2)}</th></tr></table>`}
function draw(){const s=$("fs");s.innerHTML=`<defs><marker id="m" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7z" fill="#2f8fe6"/></marker><linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#8b979b"/><stop offset=".45" stop-color="#f1f4f5"/><stop offset="1" stop-color="#7d8a8e"/></linearGradient></defs>`;
 for(const[a,b,f,n]of ST){const[,x1,y1]=U[a],[,x2,y2]=U[b],h=U[a][3]=="p"?0:45,k=U[b][3]=="p"?0:45,dx=Math.sign(x2-x1),dy=Math.sign(y2-y1);stream(x1+dx*h,y1+dy*h,x2-dx*k,y2-dy*k,f,n)}
 for(const[u,f,d,io,ox]of SD){const[,x,y]=U[u],h=d=="l"||d=="r",sg=d=="u"||d=="l"?-1:1,ex=h?x+sg*45:x+ox,ey=h?y:y+sg*45,fx=h?ex+sg*50:ex,fy=h?ey:ey+sg*50;
  io=="o"?stream(ex,ey,fx,fy,f):stream(fx,fy,ex,ey,f)}
 for(const k in U){const[n,x,y,t]=U[k];if(t=="p")continue;const g=e("g",{class:"u s"});
  if(t=="r")e("ellipse",{cx:x,cy:y,rx:42,ry:32,fill:"url(#gr)",stroke:"#555"},g);
  else if(t=="d")e("rect",{x:x-45,y:y-25,width:90,height:50,rx:25,fill:"url(#gr)",stroke:"#555"},g);
  else{e("rect",{x:x-30,y:y-40,width:60,height:80,rx:t=="v"?14:3,fill:"url(#gr)",stroke:"#555"},g);if(t=="f")e("line",{x1:x-30,y1:y-40,x2:x+30,y2:y+40,stroke:"#555"},g)}
  txt(x,y+4,n,"middle",g,1);g.onclick=()=>bloc(BL.find(b=>b[1].includes(k)))}
 if(D)$("bal").innerHTML=`<tr><th>Bloc</th><th>Entrées (kg/h)</th><th>Sorties (kg/h)</th><th>Écart (kg/h)</th><th>Écart (%)</th></tr>`+BL.map(b=>{const i=sm(b[2]),o=sm(b[3]),d=i-o,p=d/i*100;return`<tr><td>${b[0]}</td><td>${i.toFixed(2)}</td><td>${o.toFixed(2)}</td><td>${d.toFixed(2)}</td><td class="${Math.abs(p)<.05?"ok":"CRITICAL"}">${p.toFixed(3)} ${Math.abs(p)<.05?"✓":"✗"}</td></tr>`}).join("")}
let no=0;async function run(){const id=++no;$("od").value=$("debit").value;$("ot").value=$("t_r103").value;
 const d=await api(`debit=${$("debit").value}&t_r103=${$("t_r103").value}`);if(id!==no)return;D=d;draw()}
document.querySelectorAll("input").forEach(i=>i.onchange=run);draw();run();
