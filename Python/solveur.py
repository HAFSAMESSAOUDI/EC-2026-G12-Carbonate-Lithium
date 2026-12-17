"""Solveur du recyclage : run_simulation(Params())."""
import config as c
import thermodynamics as th
from logger_manager import evaluer_alertes
from process_model import mol, total, une_passe


def run_simulation(p=None):
    """Retourne {"flux", "kpi", "alertes"}."""
    p = p or c.Params()
    if not 0 <= p.recyclage < 1:
        raise ValueError("Le recyclage doit être entre 0 et 0,99 (une purge est obligatoire).")

    recycle = {}
    for _ in range(3000):            # convergence du flux de recyclage
        f, conversion, csd = une_passe(p, recycle)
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
