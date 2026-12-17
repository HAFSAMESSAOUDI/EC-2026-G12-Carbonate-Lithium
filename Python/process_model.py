"""Bilans de matière des opérations unitaires (kg/h)."""
import config as c
import equilibres as eq
import thermodynamics as th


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


def abattement_bore(entree):
    sortie = dict(entree)
    rejet = {"H3BO3": entree["H3BO3"] * c.BORE_ELIMINE,
             "LiCl": entree["LiCl"] * c.PERTE_LI_BORE}
    for e, m in rejet.items():
        sortie[e] -= m
    return sortie, rejet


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
    x = eq.precipiter_li2co3(n_li, mol(liq, "Na2CO3"), liq["H2O"], p.t_r103)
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


def une_passe(p, recycle):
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
