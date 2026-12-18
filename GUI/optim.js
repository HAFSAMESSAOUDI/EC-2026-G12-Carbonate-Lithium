const $=i=>document.getElementById(i),f=(v,n=2)=>typeof v=="number"?v.toFixed(n):v;
const LB={t_r103:"T R-103 (°C)",exces_chaux:"Excès Ca(OH)₂",exces_soude_purif:"Excès Na₂CO₃ purif.",exces_soude_carb:"Excès Na₂CO₃ carb.",recyclage:"Recyclage",evap1:"Évap. bassin 1",evap2:"Évap. bassin 2",evap3:"Évap. bassin 3"};
const KP={li2co3_kg_h:"Li₂CO₃ (kg/h)",rendement_li_pct:"Rendement Li (%)",purete_pct:"Pureté (%)",mg_li:"Mg/Li",na2co3_par_li2co3:"Na₂CO₃/Li₂CO₃",q_h101_kw:"Q H-101 (kW)"};
const lay=(t,x,y)=>({title:t,height:300,margin:{l:55,r:10,t:40,b:45},xaxis:{title:x},yaxis:{title:y},showlegend:false});
$("go").onclick=async()=>{$("st").textContent="Optimisation en cours…";$("go").disabled=true;
 try{const q=new URLSearchParams();document.querySelectorAll("input,select").forEach(e=>q.set(e.id,e.value));
  const d=await(await fetch("/api/optimize?"+q)).json();if(d.erreur)throw Error(d.erreur);
  const row=(L,a,b)=>`<table><tr><th></th><th>Avant</th><th>Optimisé</th></tr>${Object.entries(L).map(([k,t])=>`<tr><td>${t}</td><td>${f(a[k],3)}</td><td><b>${f(b[k],3)}</b></td></tr>`).join("")}</table>`;
  $("res").innerHTML=`<section><h2>Résultat</h2><p>Objectif : <b>${f(d.score_base)}</b> → <b>${f(d.score_opt)}</b> (${d.evaluations} simulations)</p><div class="two"><div><h3>Réglages</h3>${row(LB,d.base.params,d.opt.params)}</div><div><h3>Indicateurs</h3>${row(KP,d.base.kpi,d.opt.kpi)}</div></div></section>
  <section class="dl"><button id="bx">Télécharger Excel (.xlsx)</button><button id="bw">Télécharger Word (.docx)</button><button id="bp">Imprimer / PDF</button></section><section class="two"><div id="h"></div><div id="s1"></div><div id="s2"></div><div id="s3"></div></section>`;
  Plotly.newPlot("h",[{y:d.historique,mode:"lines",line:{color:"#1c9c93"}}],lay("Convergence","Simulation n°","Meilleur objectif"),{responsive:true,displayModeBar:false});
  const S=d.sensibilite;
  Plotly.newPlot("s1",[{x:S.t_r103.map(r=>r.t_r103),y:S.t_r103.map(r=>r.li2co3_kg_h),line:{color:"#0f3d4c"}}],lay("Production vs T R-103","T (°C)","kg/h"),{responsive:true,displayModeBar:false});
  Plotly.newPlot("s2",[{x:S.t_r103.map(r=>r.t_r103),y:S.t_r103.map(r=>r.purete_pct),line:{color:"#b3341b"}}],lay("Pureté vs T R-103","T (°C)","%"),{responsive:true,displayModeBar:false});
  Plotly.newPlot("s3",[{x:S.recyclage.map(r=>r.recyclage),y:S.recyclage.map(r=>r.li2co3_kg_h),line:{color:"#0f3d4c"}}],lay("Production vs recyclage","Taux de recyclage","kg/h"),{responsive:true,displayModeBar:false});
  const post=async(u,b,n)=>{$("st").textContent="Génération du rapport…";const r=await fetch(u,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(b)});if(!r.ok){$("st").textContent="Erreur de génération";return}
   const a=document.createElement("a");a.href=URL.createObjectURL(await r.blob());a.download=n;a.click();$("st").textContent=""};
  $("bx").onclick=()=>post("/api/report/xlsx",d,"rapport_optimisation.xlsx");
  $("bw").onclick=async()=>{const im={};for(const k of["h","s1","s2","s3"])im[k]=await Plotly.toImage(k,{format:"png",width:900,height:420});post("/api/report/docx",{data:d,images:im},"rapport_optimisation.docx")};
  $("bp").onclick=()=>print();
  $("st").textContent=""}catch(e){$("st").textContent="Erreur : "+e.message}$("go").disabled=false};
