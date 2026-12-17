"""Scénarios. Lancement : python scenarios.py"""
import csv
from dataclasses import asdict, replace
from pathlib import Path

import config as c
from controles import comparer_dwsim, controler
from logger_manager import JournalSimulation
from solveur import run_simulation

SCENARIOS = {
    "nominal": c.Params(),
    "recyclage_90": c.Params(recyclage=0.9),
    "solaire_faible": c.Params(mode_evap="solaire", rayonnement=400, t_amb=15),
    "sous_stoechiometrie": c.Params(exces_chaux=-0.1, exces_soude_carb=-0.1),
}


def analyse_sensibilite(nom_param, valeurs, base=None):
    """Ex. : analyse_sensibilite("t_r103", [60, 70, 80, 90])."""
    base = base or c.Params()
    return [{nom_param: v, **run_simulation(replace(base, **{nom_param: v}))["kpi"]} for v in valeurs]


def ecrire_csv(lignes, chemin):
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        w = csv.DictWriter(fichier, fieldnames=lignes[0].keys())
        w.writeheader()
        w.writerows(lignes)


def main():
    dossier = Path(__file__).resolve().parent.parent / "Resultats"
    journal = JournalSimulation(dossier)
    for nom, p in SCENARIOS.items():
        r = run_simulation(p)
        journal.enregistrer(asdict(p), r)
        k = r["kpi"]
        print(f"{nom} : {k['li2co3_kg_h']:.2f} kg/h, rendement {k['rendement_li_pct']:.1f} %, pureté {k['purete_pct']:.2f} %")
        print("  contrôles :", controler(p, r))
    ecrire_csv([{"scenario": "nominal", "grandeur": f"{x['flux']} {x['composant']}", "unite": "kg/h",
                 "valeur_DWSIM": x["dwsim"], "valeur_Python": x["python"],
                 "ecart_absolu": round(x["python"] - x["dwsim"], 2), "ecart_relatif_pct": x["ecart_pct"],
                 "reference_et_commentaire": "référence : cahier des charges"}
                for x in comparer_dwsim(run_simulation())], dossier / "comparaison.csv")
    for param, valeurs in (("t_r103", [60, 70, 80, 85, 90, 95]), ("recyclage", [0, 0.3, 0.6, 0.9, 0.95])):
        ecrire_csv(analyse_sensibilite(param, valeurs), dossier / f"sensibilite_{param}.csv")
    journal.exporter_csv()
    journal.exporter_json()


if __name__ == "__main__":
    main()
