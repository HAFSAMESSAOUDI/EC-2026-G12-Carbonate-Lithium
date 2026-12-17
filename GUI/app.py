"""Serveur web (Flask) : sert GUI/index.html et l'API de simulation."""
import sys
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "Python"))

from flask import Flask, jsonify, request, send_file, send_from_directory

import config as c
from controles import BORNES, comparer_dwsim
from solveur import run_simulation
from thermodynamics import solubilite_li2co3

app = Flask(__name__)


@app.get("/")
def accueil():
    return send_file(ROOT / "index.html")


@app.get("/<any('style.css','script.js'):fichier>")
def ressource(fichier):
    return send_from_directory(ROOT, fichier)


@app.get("/api/simulate")
def simuler():
    p = c.Params()
    try:
        for nom, (mini, maxi, _unite) in BORNES.items():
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


if __name__ == "__main__":
    app.run(debug=True)
