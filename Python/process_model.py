"""Modèle des 4 zones du procédé. Point d'entrée : run_simulation(Params()).

Un flux est un dictionnaire {espèce: kg/h}.
Hypothèses à signaler : le recyclage des eaux-mères retourne au bassin 3 (l'eau y est
réévaporée) ; le lavage ne redissout pas Li2CO3 ; les espèces sont suivies sous forme de sels.
"""
import csv
from dataclasses import asdict, replace
from pathlib import Path

import config as c
import thermodynamics as th
from logger_manager import JournalSimulation, evaluer_alertes


def total(flux):
    return sum(flux.values())


def mol(flux, espece):
    """kmol/h."""
    return flux.get(espece, 0.0) / c.M[espece]


def ajouter(flux, espece, n):
    """Ajoute n kmol/h (n négatif = consommation)."""
    flux[espece] = flux.get(espece, 0.0) + n * c.M[espece]


def melanger(*flux):
    resultat = {}
    for f in flux:
        for espece, m in f.items():
            resultat[espece] = resultat.get(espece, 0.0) + m
    return resultat


def solution(espece, kmol, titre):
    m = kmol * c.M[espece]
    return {espece: m, "H2O": m * (1 - titre) / titre}


def alimentation(p):
    f = {e: m * p.debit / c.F_REF for e, m in c.FEED_REF.items()}
    licl = p.li_pct / 100 * p.debit * c.M["LiCl"] / c.M_LI
    f["H2O"] += f["LiCl"] - licl      # le débit total reste égal à p.debit
    f["LiCl"] = licl
    return f


# ---------- Zone 1 ----------
def bassin(i, entree, p):
    eau = entree["H2O"]
    if p.mode_evap == "solaire":
        w_sels = 1 - eau / total(entree)
        vap = th.evaporation_solaire(i, p.rayonnement, p.t_amb, p.humidite, w_sels)
        taux = min(0.95, vap / eau)
    else:
        taux = (p.evap1, p.evap2, p.evap3)[i]
    sortie = dict(entree)
    sortie["H2O"] = eau * (1 - taux)
    sels = {}
    for sel, f_ref in c.PRECIP_REF[i].items():
        # la précipitation suit le taux d'évaporation
        fraction = min(0.99, f_ref * taux / c.EVAP_REF[i])
        sels[sel] = entree.get(sel, 0.0) * fraction
        sortie[sel] = entree.get(sel, 0.0) - sels[sel]
    return sortie, {"H2O": eau * taux}, sels


# ---------- Zone 2 ----------
def abattement_bore(entree):
    sortie = dict(entree)
    rejet = {"H3BO3": entree["H3BO3"] * c.BORE_ELIMINE,
             "LiCl": entree["LiCl"] * c.PERTE_LI_BORE}
    for e, m in rejet.items():
        sortie[e] -= m
    return sortie, rejet


# ---------- Zone 3 ----------
def reacteur_chaux(entree, exces):
    n_so4, n_cl = mol(entree, "MgSO4"), mol(entree, "MgCl2")
    n_chaux = max(0.0, (n_so4 + n_cl) * (1 + exces))
    lait = solution("Ca(OH)2", n_chaux, c.TITRE_CHAUX)
    s, gateau = melanger(entree, lait), {}
    x = min(n_so4, n_chaux)          # MgSO4 + Ca(OH)2 -> Mg(OH)2 + CaSO4
    ajouter(s, "MgSO4", -x)
    ajouter(s, "Ca(OH)2", -x)
    ajouter(gateau, "Mg(OH)2", x)
    ajouter(gateau, "CaSO4", x)
    y = min(n_cl, n_chaux - x)       # MgCl2 + Ca(OH)2 -> Mg(OH)2 + CaCl2
    ajouter(s, "MgCl2", -y)
    ajouter(s, "Ca(OH)2", -y)
    ajouter(s, "CaCl2", y)
    ajouter(gateau, "Mg(OH)2", y)
    return s, lait, gateau


def reacteur_soude(entree, exces):
    n_ca = mol(entree, "CaCl2") + mol(entree, "Ca(OH)2")
    soude = solution("Na2CO3", max(0.0, n_ca * (1 + exces)), c.TITRE_SOUDE_PURIF)
    s, gateau = melanger(entree, soude), {}
    for sel, coproduit in (("CaCl2", "NaCl"), ("Ca(OH)2", "NaOH")):
        x = min(mol(s, sel), mol(s, "Na2CO3"))
        ajouter(s, sel, -x)
        ajouter(s, "Na2CO3", -x)
        ajouter(s, coproduit, 2 * x)
        ajouter(gateau, "CaCO3", x)
    return s, soude, gateau, n_ca


# ---------- Zone 4 ----------
def carbonatation(entree, p, n_ca_purif):
    n_li = mol(entree, "LiCl")
    # le carbonate apporté par le recyclage réduit la dose fraîche
    surplus = max(0.0, mol(entree, "Na2CO3") - max(0.0, p.exces_soude_purif) * n_ca_purif)
    dose = max(0.0, (1 + p.exces_soude_carb) * n_li / 2 - surplus)
    soude = solution("Na2CO3", dose, c.TITRE_SOUDE_CARB)
    liq, solides = melanger(entree, soude), {}
    # Ca et Mg résiduels précipitent d'abord et polluent le produit
    for sel, solide, coproduit, nu in (("CaCl2", "CaCO3", "NaCl", 2), ("Ca(OH)2", "CaCO3", "NaOH", 2),
                                       ("MgCl2", "MgCO3", "NaCl", 2), ("MgSO4", "MgCO3", "Na2SO4", 1)):
        x = min(mol(liq, sel), mol(liq, "Na2CO3"))
        if x > 1e-12:
            ajouter(liq, sel, -x)
            ajouter(liq, "Na2CO3", -x)
            ajouter(liq, coproduit, nu * x)
            ajouter(solides, solide, x)
    x = th.precipiter_li2co3(n_li, mol(liq, "Na2CO3"), liq["H2O"], p.t_r103)
    ajouter(liq, "LiCl", -2 * x)
    ajouter(liq, "Na2CO3", -x)
    ajouter(liq, "NaCl", 2 * x)
    ajouter(solides, "Li2CO3", x)
    nacl_max = th.solubilite_nacl(p.t_r103) / 100 * liq["H2O"]
    if liq["NaCl"] > nacl_max:
        solides["NaCl"] = liq["NaCl"] - nacl_max
        liq["NaCl"] = nacl_max
    conversion = 2 * x / n_li if n_li else 0.0
    return liq, solides, soude, conversion


def filtration_sechage(liq, solides, sigma):
    m_solide = total(solides)
    eau_gateau = m_solide * c.HUMIDITE_GATEAU / (1 - c.HUMIDITE_GATEAU)
    retenus = {e: m * eau_gateau / liq["H2O"] * (1 - c.EFFICACITE_LAVAGE)
               for e, m in liq.items() if e != "H2O"}
    # co-précipitation de Na+ si la sursaturation est excessive
    inclusion = c.K_INCLUSION * max(0.0, sigma - c.SIGMA_CRIT) * solides.get("Li2CO3", 0.0)
    retenus["NaCl"] = min(liq["NaCl"], retenus.get("NaCl", 0.0) + inclusion)
    lavage = {"H2O": c.RATIO_LAVAGE * m_solide}
    ml = melanger(liq, lavage)
    ml["H2O"] -= eau_gateau
    for e, m in retenus.items():
        ml[e] -= m
    produit = melanger(solides, retenus)
    gateau_humide = melanger(produit, {"H2O": eau_gateau})
    return gateau_humide, produit, ml, lavage, {"H2O": eau_gateau}


def _une_passe(p, recycle):
    f = {"S-01": alimentation(p)}
    f["S-02"], f["V-01"], f["SALT-1"] = bassin(0, f["S-01"], p)
    f["S-03"], f["V-02"], f["SALT-2"] = bassin(1, f["S-02"], p)
    f["S-04"], f["V-03"], f["SALT-3"] = bassin(2, melanger(f["S-03"], recycle), p)
    f["S-05"], f["B-WASTE"] = abattement_bore(f["S-04"])
    f["S-07"], f["S-LIME"], f["CAKE-1"] = reacteur_chaux(f["S-05"], p.exces_chaux)
    f["S-09"], f["S-SODA-1"], f["CAKE-2"], n_ca = reacteur_soude(f["S-07"], p.exces_soude_purif)
    liq, solides, f["S-SODA-2"], conversion = carbonatation(f["S-09"], p, n_ca)
    f["S-11"] = melanger(liq, solides)
    csd = th.cinetique_csd(solides.get("Li2CO3", 0.0), total(f["S-11"]), p.t_r103)
    (f["WET-CAKE"], f["Li2CO3-PROD"], f["ML-1"],
     f["WASH"], f["V-D101"]) = filtration_sechage(liq, solides, csd["sigma"])
    return f, conversion, csd


def run_simulation(p=None):
    """Retourne {"flux", "kpi", "alertes"}."""
    p = p or c.Params()
    if not 0 <= p.recyclage < 1:
        raise ValueError("Le recyclage doit être entre 0 et 0,99 (une purge est obligatoire).")

    recycle = {}
    for _ in range(3000):            # convergence du flux de recyclage
        f, conversion, csd = _une_passe(p, recycle)
        nouveau = {e: m * p.recyclage for e, m in f["ML-1"].items()}
        ecart = max(abs(nouveau[e] - recycle.get(e, 0.0)) for e in nouveau)
        if ecart < 1e-7:
            break
        recycle = nouveau
    else:
        raise RuntimeError("Le recyclage ne converge pas.")
    f["RECYCLE"] = recycle
    f["PURGE"] = {e: m * (1 - p.recyclage) for e, m in f["ML-1"].items()}

    prod, s04 = f["Li2CO3-PROD"], f["S-04"]
    li2co3 = prod.get("Li2CO3", 0.0)
    li_entree = f["S-01"]["LiCl"] * c.M_LI / c.M["LiCl"]
    mg = (mol(s04, "MgCl2") + mol(s04, "MgSO4")) * c.M_MG
    li = mol(s04, "LiCl") * c.M_LI
    na2co3 = f["S-SODA-1"]["Na2CO3"] + f["S-SODA-2"]["Na2CO3"]
    entrees = sum(total(f[n]) for n in ("S-01", "S-LIME", "S-SODA-1", "S-SODA-2", "WASH"))
    sorties = sum(total(f[n]) for n in ("V-01", "V-02", "V-03", "SALT-1", "SALT-2", "SALT-3",
                                        "B-WASTE", "CAKE-1", "CAKE-2", "V-D101",
                                        "Li2CO3-PROD", "PURGE"))
    r_crit, _dg = th.germe_critique(1 + csd["sigma"], p.t_r103)
    kpi = {
        "li2co3_kg_h": li2co3,
        "rendement_li_pct": li2co3 * 2 * c.M_LI / c.M["Li2CO3"] / li_entree * 100,
        "purete_pct": li2co3 / total(prod) * 100 if total(prod) else 0.0,
        "mg_li": mg / li if li else 0.0,
        "na2co3_par_li2co3": na2co3 / li2co3 if li2co3 else 0.0,
        "q_h101_kw": total(f["S-09"]) * c.CP_SAUMURE * (p.t_r103 - p.t_amb) / 3600,
        "q_cristallisation_kw": li2co3 / c.M["Li2CO3"] * 1000 * c.DH_CRIST / 3600,
        "conversion_r103_pct": conversion * 100,
        "sigma": csd["sigma"],
        "L50_um": csd["L50_um"],
        "r_critique_nm": r_crit * 1e9,
        "nacl_g_100g": f["S-11"]["NaCl"] / f["S-11"]["H2O"] * 100,
        "ecart_bilan_pct": (entrees - sorties) / entrees * 100,
    }
    return {"flux": f, "kpi": kpi, "alertes": evaluer_alertes(p, kpi)}


def comparer_dwsim(resultat, tolerance=2.0):
    """Écarts Python / DWSIM (valable à conditions nominales, sans recyclage)."""
    lignes = []
    for nom, ref in c.DWSIM_REF.items():
        flux = resultat["flux"][nom]
        for comp, valeur in ref.items():
            if comp == "TOTAL":
                calcul = total(flux)
            elif comp == "Ca":              # CaCl2 + Ca(OH)2 (colonne DWSIM unique)
                calcul = flux.get("CaCl2", 0) + flux.get("Ca(OH)2", 0)
            elif comp == "Na2CO3":          # base en excès : Na2CO3 + NaOH
                calcul = flux.get("Na2CO3", 0) + flux.get("NaOH", 0)
            else:
                calcul = flux.get(comp, 0.0)
            ecart = (calcul - valeur) / valeur * 100
            lignes.append({"flux": nom, "composant": comp, "dwsim": valeur,
                           "python": round(calcul, 2), "ecart_pct": round(ecart, 2),
                           "valide": abs(ecart) <= tolerance})
    return lignes


def analyse_sensibilite(nom_param, valeurs, base=None):
    """Ex. : analyse_sensibilite("t_r103", [60, 70, 80, 90])."""
    base = base or c.Params()
    return [{nom_param: v, **run_simulation(replace(base, **{nom_param: v}))["kpi"]} for v in valeurs]


def ecrire_csv(lignes, chemin):
    with open(chemin, "w", newline="", encoding="utf-8-sig") as fichier:
        w = csv.DictWriter(fichier, fieldnames=lignes[0].keys())
        w.writeheader()
        w.writerows(lignes)


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parent.parent / "Resultats"
    journal = JournalSimulation(dossier)
    for nom, p in (("Passe unique", c.Params()), ("Recyclage 90 %", c.Params(recyclage=0.9))):
        res = run_simulation(p)
        journal.enregistrer(asdict(p), res)
        print(f"\n=== {nom} ===")
        for cle, v in res["kpi"].items():
            print(f"  {cle:22s} {v:10.3f}")
        for niveau, message in res["alertes"]:
            print(f"  [{niveau}] {message}")

    comparaison = comparer_dwsim(run_simulation())
    ecrire_csv(comparaison, dossier / "comparaison_dwsim_python.csv")
    hors = [x for x in comparaison if not x["valide"]]
    print(f"\nValidation : {len(comparaison) - len(hors)}/{len(comparaison)} valeurs à moins de 2 %")
    for x in hors:
        print(f"  {x['flux']} {x['composant']} : DWSIM {x['dwsim']} / Python {x['python']} ({x['ecart_pct']} %)")
    for param, valeurs in (("t_r103", [60, 70, 80, 85, 90, 95]),
                           ("recyclage", [0, 0.3, 0.6, 0.9, 0.95])):
        ecrire_csv(analyse_sensibilite(param, valeurs), dossier / f"sensibilite_{param}.csv")
    journal.exporter_csv()
    journal.exporter_json()
