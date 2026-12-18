"""Serveur web (Flask) : à placer dans GUI/ avec index.html et les fichiers statiques."""
import sys
import random
from dataclasses import asdict, replace
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "Python"))

from flask import Flask, jsonify, request, send_file, send_from_directory

import config as c
import io
import rapport
from process_model import analyse_sensibilite, comparer_dwsim, run_simulation
from thermodynamics import solubilite_li2co3

app = Flask(__name__)
BORNES = {"debit": (5000, 20000), "li_pct": (0.10, 0.25), "evap1": (0.2, 0.8), "evap2": (0.3, 0.85),
          "evap3": (0.3, 0.85), "rayonnement": (400, 900), "t_amb": (15, 40), "humidite": (0.05, 0.6),
          "exces_chaux": (-0.1, 0.15), "exces_soude_purif": (-0.1, 0.15),
          "exces_soude_carb": (-0.1, 0.15), "t_r103": (60, 95), "recyclage": (0, 0.95)}


@app.get("/")
def accueil():
    return send_file(ROOT / "index.html")


@app.get("/<path:fichier>")
def ressource(fichier):
    return send_from_directory(ROOT, fichier)


@app.get("/api/simulate")
def simuler():
    p = c.Params()
    try:
        for nom, (mini, maxi) in BORNES.items():
            if nom in request.args:
                setattr(p, nom, min(maxi, max(mini, float(request.args[nom]))))
        p.mode_evap = "solaire" if request.args.get("mode_evap") == "solaire" else "taux"
        r = run_simulation(p)
    except (ValueError, RuntimeError) as e:
        return jsonify(erreur=str(e)), 400
    f = r["flux"]
    li = lambda n: f[n].get("LiCl", 0) * c.M_LI / c.M["LiCl"]
    produit = f["Li2CO3-PROD"].get("Li2CO3", 0) * 2 * c.M_LI / c.M["Li2CO3"]
    return jsonify(
        params=asdict(p), kpi=r["kpi"], alertes=r["alertes"], comparaison=comparer_dwsim(r),
        profil={n: li(n) / sum(f[n].values()) * 100 for n in ("S-01", "S-02", "S-03", "S-04", "S-09")},
        pertes={"Produit": produit, "Sels bassin 3": li("SALT-3"), "Rejet bore": li("B-WASTE"),
                "Purge": li("PURGE")},
        solubilite=[[t, solubilite_li2co3(t)] for t in range(20, 101, 5)],
        flux={n: {e: round(v, 2) for e, v in s.items() if v > 0.005} for n, s in f.items()})


VARIABLES = ("t_r103", "exces_chaux", "exces_soude_purif", "exces_soude_carb", "recyclage", "evap1", "evap2", "evap3")


def _objectif(p, prix):
    """Objectif à maximiser, avec pénalités si pureté ou Mg/Li hors limites."""
    r = run_simulation(p)
    f, k = r["flux"], r["kpi"]
    soude = f["S-SODA-1"].get("Na2CO3", 0) + f["S-SODA-2"].get("Na2CO3", 0)
    valeur = (prix["li"] * k["li2co3_kg_h"] - prix["soude"] * soude
              - prix["chaux"] * f["S-LIME"].get("Ca(OH)2", 0) - prix["energie"] * k["q_h101_kw"])
    penalite = 1000 * (max(0, c.PURETE_MIN - k["purete_pct"]) + max(0, k["mg_li"] - c.MGLI_MAX))
    return valeur - penalite, r


@app.get("/api/optimize")
def optimiser():
    a = request.args
    try:
        prix = {"li": float(a.get("p_li", 10)), "soude": float(a.get("p_soude", .3)),
                "chaux": float(a.get("p_chaux", .15)), "energie": float(a.get("p_energie", .05))}
        if a.get("objectif") == "production":
            prix = {"li": 1.0, "soude": 0.0, "chaux": 0.0, "energie": 0.0}
        base = c.Params()
        sb, rb = _objectif(base, prix)
        meilleur, sm, rm, hist, n = base, sb, rb, [sb], 1
        rng = random.Random(1)
        for _ in range(80):                      # exploration aléatoire
            cand = replace(base, **{v: rng.uniform(*BORNES[v]) for v in VARIABLES})
            s, r = _objectif(cand, prix)
            n += 1
            if s > sm:
                meilleur, sm, rm = cand, s, r
            hist.append(sm)
        for ronde in range(4):                   # raffinement par coordonnée
            for v in VARIABLES:
                lo, hi = BORNES[v]
                pas = (hi - lo) * 0.1 / (ronde + 1)
                for signe in (1, -1):
                    cand = replace(meilleur, **{v: min(hi, max(lo, getattr(meilleur, v) + signe * pas))})
                    s, r = _objectif(cand, prix)
                    n += 1
                    if s > sm:
                        meilleur, sm, rm = cand, s, r
                    hist.append(sm)
        sens = {"t_r103": analyse_sensibilite("t_r103", list(range(60, 100, 5)), meilleur),
                "recyclage": analyse_sensibilite("recyclage", [0, .2, .4, .6, .8, .9], meilleur)}
    except (ValueError, RuntimeError) as e:
        return jsonify(erreur=str(e)), 400
    return jsonify(base={"params": asdict(base), "kpi": rb["kpi"]}, opt={"params": asdict(meilleur), "kpi": rm["kpi"]},
                   score_base=sb, score_opt=sm, evaluations=n, objectif=a.get("objectif", "profit"), prix=prix, historique=hist, sensibilite=sens)


def _telecharger(octets, nom, mime):
    return send_file(io.BytesIO(octets), as_attachment=True, download_name=nom, mimetype=mime)


@app.post("/api/report/xlsx")
def rapport_xlsx():
    return _telecharger(rapport.xlsx_bytes(request.get_json()), "rapport_optimisation.xlsx",
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")


@app.post("/api/report/docx")
def rapport_docx():
    j = request.get_json()
    return _telecharger(rapport.docx_bytes(j["data"], j.get("images", {})), "rapport_optimisation.docx",
                        "application/vnd.openxmlformats-officedocument.wordprocessingml.document")


if __name__ == "__main__":
    app.run(debug=True)
