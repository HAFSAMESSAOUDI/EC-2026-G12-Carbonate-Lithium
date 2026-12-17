"""Contrôles : bilans, lithium, valeurs limites et comparaison à la référence."""
import config as c
from process_model import total

BORNES = {'debit': (5000, 20000, 'kg/h'), 'li_pct': (0.1, 0.25, '% mass.'), 'evap1': (0.2, 0.8, 'fraction'), 'evap2': (0.3, 0.85, 'fraction'), 'evap3': (0.3, 0.85, 'fraction'), 'rayonnement': (400, 900, 'W/m2'), 't_amb': (15, 40, '°C'), 'humidite': (0.05, 0.6, 'fraction'), 'exces_chaux': (-0.1, 0.15, 'fraction'), 'exces_soude_purif': (-0.1, 0.15, 'fraction'), 'exces_soude_carb': (-0.1, 0.15, 'fraction'), 't_r103': (60, 95, '°C'), 'recyclage': (0, 0.95, 'fraction')}   # (min, max, unité)

UNITES = {
    "Bassin 1": ("S-01", "S-02 V-01 SALT-1"), "Bassin 2": ("S-02", "S-03 V-02 SALT-2"),
    "Bassin 3": ("S-03 RECYCLE", "S-04 V-03 SALT-3"), "SEP-B": ("S-04", "S-05 B-WASTE"),
    "R-101": ("S-05 S-LIME", "S-07 CAKE-1"), "R-102": ("S-07 S-SODA-1", "S-09 CAKE-2"),
    "R-103": ("S-09 S-SODA-2", "S-11"), "F-103/D-101": ("S-11 WASH", "Li2CO3-PROD V-D101 ML-1"),
    "Purge": ("ML-1", "RECYCLE PURGE"),
}


def controler(p, resultat):
    f = resultat["flux"]

    def somme(noms):
        return sum(total(f[n]) for n in noms.split())

    def li(n):
        return (f[n].get("LiCl", 0) / c.M["LiCl"] + 2 * f[n].get("Li2CO3", 0) / c.M["Li2CO3"]) * c.M_LI

    return {
        "ecart_bilan_max_kg_h": max(abs(somme(e) - somme(s)) for e, s in UNITES.values()),
        "ecart_lithium_kg_h": abs(li("S-01") - sum(li(n) for n in ("SALT-3", "B-WASTE", "Li2CO3-PROD", "PURGE"))),
        "flux_negatifs": sum(v < -1e-6 for s in f.values() for v in s.values()),
        "hors_limites": [f"{n} hors [{a}, {b}] {u}" for n, (a, b, u) in BORNES.items()
                         if not a <= getattr(p, n) <= b],
    }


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
