const api=q=>fetch("/api/simulate?"+q).then(r=>r.json());
const NAV=[["","Accueil"],["calcul.html","Calcul & résultats"],["flowsheet.html","Flowsheet"],["simulation3d.html","Simulation 3D"],["optimisation.html","Optimisation"]];
const cur=location.pathname.split("/").pop();
document.body.insertAdjacentHTML("afterbegin",`<nav class="nav">${NAV.map(([h,t])=>`<a href="/${h}" class="${h===cur?"on":""}">${t}</a>`).join("")}</nav>`);
