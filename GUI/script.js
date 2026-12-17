const $=i=>document.getElementById(i),hist=[];
// nom, libellé, min, max, pas, défaut
[["debit","Débit (kg/h)",5000,20000,500,10000],["li_pct","Li (% mass.)",.1,.25,.0001,.1528],["evap1","Évap. bassin 1",.2,.8,.01,.5],["evap2","Évap. bassin 2",.3,.85,.01,.7],["evap3","Évap. bassin 3",.3,.85,.01,.65],["rayonnement","Rayonnement (W/m²)",400,900,10,650],["t_amb","T ambiante (°C)",15,40,1,25],["exces_chaux","Excès Ca(OH)₂",-.1,.15,.01,.02],["exces_soude_purif","Excès Na₂CO₃ purif.",-.1,.15,.01,.05],["exces_soude_carb","Excès Na₂CO₃ carb.",-.1,.15,.01,.05],["t_r103","T R-103 (°C)",60,95,1,85],["recyclage","Recyclage",0,.95,.05,0]]
.forEach(([n,t,a,b,s,v])=>$("ctl").insertAdjacentHTML("beforeend",`<label>${t}<output id="o_${n}">${v}</output><input type="range" id="${n}" min="${a}" max="${b}" step="${s}" value="${v}"></label>`));
const tab=(h,L)=>"<tr>"+h.map(x=>`<th>${x}</th>`).join("")+"</tr>"+L.map(l=>"<tr>"+l.map(x=>`<td>${x}</td>`).join("")+"</tr>").join("");
const g=(id,titre,data,x,y)=>Plotly.react(id,data,{title:titre,height:300,margin:{l:55,r:10,t:40,b:45},xaxis:{title:x},yaxis:{title:y},showlegend:false},{responsive:true,displayModeBar:false});
let no=0;
async function run(){
 const q=new URLSearchParams(),id=++no;document.querySelectorAll("#ctl input,#ctl select").forEach(e=>{q.set(e.id,e.value);const o=$("o_"+e.id);if(o)o.value=e.value});
 let d;try{d=await(await fetch("/api/simulate?"+q)).json();if(d.erreur)throw Error(d.erreur)}catch(e){$("alertes").textContent="Simulation impossible : "+e.message;return}
 if(id!==no)return;const k=d.kpi;
 $("alertes").innerHTML=d.alertes.map(([n,m])=>`<div class="${n}">[${n}] ${m}</div>`).join("");
 $("kpi").innerHTML=[["Li₂CO₃ (kg/h)",k.li2co3_kg_h],["Rendement Li (%)",k.rendement_li_pct],["Pureté estimée (%)",k.purete_pct],["Mg/Li",k.mg_li],["Na₂CO₃/Li₂CO₃",k.na2co3_par_li2co3],["Q H-101 (kW)",k.q_h101_kw],["Conversion R-103 (%)",k.conversion_r103_pct],["L50 estimé (µm)",k.L50_um]].map(([t,v])=>`<div>${t}<b>${v.toFixed(2)}</b></div>`).join("");
 const P=Object.entries(d.profil),C=["#8fd3cd","#a9d9a6","#c6d873","#dfd05c","#f0c36a"];
 $("bassins").innerHTML=P.map(([n,v],i)=>`<div style="background:${C[i]}">${n}<br><b>${v.toFixed(3)} % Li</b></div>`).join("");
 g("g1","Concentration du Li par étape",[{type:"bar",x:P.map(a=>a[0]),y:P.map(a=>a[1]),marker:{color:"#1c9c93"}}],"","% Li");
 g("g2","Solubilité de Li₂CO₃",[{x:d.solubilite.map(a=>a[0]),y:d.solubilite.map(a=>a[1])},{x:[d.params.t_r103],y:[1.54-.0138*d.params.t_r103+.000055*d.params.t_r103**2],mode:"markers",marker:{size:12,color:"#b3341b"}}],"T (°C)","g/100 g");
 g("g3","Devenir du lithium (kg Li/h)",[{type:"bar",x:Object.keys(d.pertes),y:Object.values(d.pertes),marker:{color:"#0f3d4c"}}],"","kg/h");
 $("cmp").innerHTML=tab(["Flux","Composant","DWSIM","Python","Écart %"],d.comparaison.map(r=>[r.flux,r.composant,r.dwsim,r.python,r.valide?r.ecart_pct:`<span class="CRITICAL">${r.ecart_pct}</span>`]));
 hist.push({date:new Date().toISOString(),...d.params,...k,alertes:d.alertes.map(a=>a.join(": ")).join(" | ")});
 $("jr").innerHTML=hist.slice().reverse().map(h=>`<div>${h.date.slice(11,19)} : ${h.li2co3_kg_h.toFixed(2)} kg/h, ${h.alertes}</div>`).join("")}
function dl(n,t){const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([t]));a.download=n;a.click()}
$("csv").onclick=()=>hist.length&&dl("historique.csv",[Object.keys(hist[0]),...hist.map(Object.values)].map(l=>l.map(x=>`"${x}"`).join(",")).join("\n"));
$("log").onclick=()=>dl("simulation_control.log",hist.map(h=>`${h.date} ${h.alertes} Li2CO3=${h.li2co3_kg_h.toFixed(2)} kg/h`).join("\n"));
$("ctl").onchange=run;run();
