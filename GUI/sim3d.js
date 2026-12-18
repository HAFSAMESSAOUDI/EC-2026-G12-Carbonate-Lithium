const $=i=>document.getElementById(i),V=$("v"),T=THREE;
const S=new T.Scene(),cam=new T.PerspectiveCamera(45,1,.1,200),R=new T.WebGLRenderer({antialias:true,alpha:true});V.appendChild(R.domElement);
S.add(new T.HemisphereLight(0xffffff,0x778899,.9));const dl=new T.DirectionalLight(0xffffff,.8);dl.position.set(8,15,10);S.add(dl);
const mat=(c,o)=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:.6},o));
const add=(g,c,x,y,z,o)=>{const m=new T.Mesh(g,mat(c,o));m.position.set(x,y,z);S.add(m);return m};
const bx=(w,h,d)=>new T.BoxGeometry(w,h,d),cy=(r,h)=>new T.CylinderGeometry(r,r,h,32);
add(bx(32,.2,24),0xd9cfb4,-2.5,-.1,3);
// titre, code, x, z, type, explication
const N=[["Bassin solaire 1","POND-1",-13,-4,"p","Première évaporation solaire : l’eau s’évapore, la saumure se concentre et NaCl précipite (sel blanc au fond)."],
["Bassin solaire 2","POND-2",-6,-4,"p","Deuxième évaporation : NaCl et KCl précipitent, la saumure s’enrichit en Li, Mg et B."],
["Bassin solaire 3","POND-3",1,-4,"p","Dernière évaporation : MgCl₂ et MgSO₄ précipitent aussi. Le lithium est très concentré."],
["Abattement du bore","SEP-B",8,-4,"t","Élimine ~98 % du bore (H₃BO₃) vers le rejet B-WASTE ; ~5 % du Li est perdu avec lui."],
["Réacteur à chaux","CONV-R1",8,4,"t","Ca(OH)₂ précipite le magnésium et les sulfates : Mg(OH)₂ + CaSO₄."],
["Filtre CS-8","CS-8",3.8,4,"f","Sépare le gâteau Mg(OH)₂ / CaSO₄ (CAKE-1) de la saumure purifiée."],
["Réacteur à soude (purification)","RCONV-3",-.4,4,"t","Na₂CO₃ précipite le calcium restant sous forme de CaCO₃."],
["Filtre CS-9","CS-9",-4.6,4,"f","Retire le CaCO₃ (CAKE-2). La saumure propre sort en S-09."],
["Réacteur de carbonatation","R-103",-8.8,4,"r","2 LiCl + Na₂CO₃ → Li₂CO₃ + 2 NaCl. Li₂CO₃ est moins soluble à chaud : il cristallise."],
["Filtre CS-10 + lavage","CS-10",-13,4,"f","Filtre et lave les cristaux de Li₂CO₃ ; les eaux-mères (ML-1) sont purgées."],
["Séchoir","CS-11",-13,10,"d","Évapore l’eau du gâteau humide pour obtenir le produit sec."],
["Produit Li₂CO₃","PROD",-6.5,10,"s","Carbonate de lithium final (pureté visée ≥ 99,5 %). Le tas grossit avec la production."]];
const pond=[],L=[],ITEMS={};
N.forEach(([n,code,x,z,t,ex],i)=>{let h=2;
 if(t=="p"){add(bx(6,.6,5),0x8a7a5a,x,.3,z);const salt=add(bx(5.6,1,4.6),0xffffff,x,.5,z),w=add(bx(5.6,1,4.6),0x3fa7d6,x,.8,z,{transparent:true,opacity:.75});pond.push({salt,w,x,z});h=1.6}
 else if(t=="t"||t=="r"){add(cy(t=="r"?2:1.5,t=="r"?4:3.4),0x9aa7ad,x,t=="r"?2:1.7,z,{metalness:.4});add(new T.ConeGeometry(t=="r"?2:1.5,1,32),0x6f7d83,x,t=="r"?4.5:3.9,z);h=5.6}
 else if(t=="f"){add(bx(3,2.4,3),0x7d9aa6,x,1.2,z);h=3.4}
 else if(t=="d"){const m=add(cy(1.1,4),0xc2a14a,x,1.2,z);m.rotation.z=Math.PI/2;h=2.6}
 else{h=2}
 const d=document.createElement("div");d.className="lb";d.textContent=(i+1)+". "+n;d.onclick=()=>sel(code);V.appendChild(d);L.push({d,p:new T.Vector3(x,h+.3,z),code});
 $("pn").insertAdjacentHTML("beforeend",`<div class="it" id="it_${code}"><b>${i+1}. ${n}</b> <small>(${code})</small><p>${ex}</p><p class="lv" id="lv_${code}"></p></div>`);$("it_"+code).onclick=()=>sel(code)});
function sel(c){document.querySelectorAll(".it,.lb").forEach(e=>e.classList.remove("on","sel"));$("it_"+c).classList.add("on");$("it_"+c).scrollIntoView({block:"nearest",behavior:"smooth"});L.find(l=>l.code==c).d.classList.add("sel")}
const prod=add(new T.ConeGeometry(1.5,1.2,24),0xffffff,-6.5,.6,10);
// tuyaux et trajet des particules
const pts=N.map(a=>new T.Vector3(a[2],1.2,a[3]));
for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1],dx=Math.abs(b.x-a.x),dz=Math.abs(b.z-a.z);add(bx(dx||.25,.25,dz||.25),0x3b4a52,(a.x+b.x)/2,1.2,(a.z+b.z)/2)}
const seg=[],cum=[0];for(let i=0;i<pts.length-1;i++){seg.push(pts[i].distanceTo(pts[i+1]));cum.push(cum[i]+seg[i])}const LEN=cum[cum.length-1];
const pg=new T.SphereGeometry(.22,10,10),P=[];for(let i=0;i<70;i++){const m=new T.Mesh(pg,mat(0x2f8fe6));S.add(m);P.push({m,u:i/70})}
const vap=[];pond.forEach((p,i)=>{for(let k=0;k<8;k++){const m=new T.Mesh(new T.SphereGeometry(.18,8,8),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.5}));S.add(m);vap.push({m,p,u:Math.random(),i})}});
let sp=1,ev=[.5,.7,.65];
function pos(u){const d=u*LEN;let i=0;while(i<seg.length-1&&cum[i+1]<d)i++;return[pts[i].clone().lerp(pts[i+1],(d-cum[i])/seg[i]),i]}
// caméra orbitale
let th=.3,ph=.85,rad=30;const tg=new T.Vector3(-2.5,0,3);
const place=()=>{cam.position.set(tg.x+rad*Math.sin(ph)*Math.sin(th),tg.y+rad*Math.cos(ph),tg.z+rad*Math.sin(ph)*Math.cos(th));cam.lookAt(tg)};
let drag=null;V.onpointerdown=e=>{drag=[e.clientX,e.clientY];V.style.cursor="grabbing"};addEventListener("pointerup",()=>{drag=null;V.style.cursor="grab"});
V.onpointermove=e=>{if(!drag)return;th-=(e.clientX-drag[0])*.008;ph=Math.min(1.5,Math.max(.2,ph-(e.clientY-drag[1])*.008));drag=[e.clientX,e.clientY]};
V.onwheel=e=>{e.preventDefault();rad=Math.min(60,Math.max(10,rad+e.deltaY*.03))};
const size=()=>{R.setSize(V.clientWidth,V.clientHeight);cam.aspect=V.clientWidth/V.clientHeight;cam.updateProjectionMatrix()};addEventListener("resize",size);size();
const clk=new T.Clock(),q=new T.Vector3();
function loop(){const dt=clk.getDelta();
 P.forEach(p=>{p.u=(p.u+dt*.04*sp)%1;const[v,i]=pos(p.u);p.m.position.copy(v);p.m.material.color.set(i>=8?0xffffff:0x2f8fe6)});
 vap.forEach(v=>{v.u=(v.u+dt*.25*ev[v.i])%1;v.m.position.set(v.p.x+(Math.sin(v.u*9+v.i*3)*2),1+v.u*3,v.p.z+Math.cos(v.u*7+v.i)*1.6);v.m.material.opacity=.5*(1-v.u)});
 place();L.forEach(l=>{q.copy(l.p).project(cam);l.d.style.left=(q.x*.5+.5)*V.clientWidth+"px";l.d.style.top=(-q.y*.5+.5)*V.clientHeight+"px"});
 R.render(S,cam);requestAnimationFrame(loop)}loop();
let no=0;async function run(){const id=++no,qs=new URLSearchParams();document.querySelectorAll("input").forEach(i=>{qs.set(i.id,i.value);$("o_"+i.id).value=i.value});
 const d=await api(qs);if(id!==no||d.erreur)return;const f=d.flux,k=d.kpi,pr=["S-02","S-03","S-04"];
 sp=d.params.debit/10000;ev=[d.params.evap1,d.params.evap2,d.params.evap3];
 pond.forEach((p,i)=>{const salt=Object.values(f["SALT-"+(i+1)]||{}).reduce((a,b)=>a+b,0),hs=.05+Math.min(.5,salt/1500*.4),hw=.15+.5*(1-ev[i]),c=new T.Color().setHSL(.55-.4*Math.min(1,d.profil[pr[i]]/2.2),.65,.5);
  p.salt.scale.y=hs;p.salt.position.y=.6+hs/2;p.w.scale.y=hw;p.w.position.y=.6+hs+hw/2;p.w.material.color.copy(c)});
 prod.scale.setScalar(.4+Math.min(2,k.li2co3_kg_h/60));prod.position.y=.6*prod.scale.y;
 const t=n=>Object.values(f[n]||{}).reduce((a,b)=>a+b,0),r=v=>v.toFixed(1),H=(c,x)=>$("lv_"+c).textContent=x;
 [1,2,3].forEach(i=>H("POND-"+i,`Évap. ${(ev[i-1]*100).toFixed(0)} % · vapeur ${r(t("V-0"+i))} kg/h · sels ${r(t("SALT-"+i))} kg/h · Li ${d.profil["S-0"+(i+1)].toFixed(2)} %`));
 H("SEP-B",`Bore rejeté ${r((f["B-WASTE"]||{}).H3BO3||0)} kg/h · sortie S-05 ${r(t("S-05"))} kg/h`);
 H("CONV-R1",`Ca(OH)₂ ajouté ${r((f["S-LIME"]||{})["Ca(OH)2"]||0)} kg/h`);H("CS-8",`Gâteau CAKE-1 ${r(t("CAKE-1"))} kg/h`);
 H("RCONV-3",`Na₂CO₃ ajouté ${r((f["S-SODA-1"]||{}).Na2CO3||0)} kg/h`);H("CS-9",`Gâteau CAKE-2 ${r(t("CAKE-2"))} kg/h · S-09 ${r(t("S-09"))} kg/h`);
 H("R-103",`T ${d.params.t_r103} °C · conversion ${r(k.conversion_r103_pct)} % · L50 ${r(k.L50_um)} µm`);
 H("CS-10",`Eau de lavage ${r(t("WASH"))} kg/h · eaux-mères ${r(t("ML-1"))} kg/h`);H("CS-11",`Eau évaporée ${r(t("V-D101"))} kg/h`);
 H("PROD",`Li₂CO₃ ${r(k.li2co3_kg_h)} kg/h · pureté ${r(k.purete_pct)} %`);
 $("kpi").innerHTML=[["Li₂CO₃ (kg/h)",k.li2co3_kg_h],["Rendement Li (%)",k.rendement_li_pct],["Pureté (%)",k.purete_pct],["Écart bilan (%)",k.ecart_bilan_pct]].map(([t,v])=>`<div>${t}<b>${v.toFixed(2)}</b></div>`).join("")}
document.querySelectorAll("input").forEach(i=>i.onchange=run);run();
