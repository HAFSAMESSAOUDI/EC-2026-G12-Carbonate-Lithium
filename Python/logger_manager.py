"""Journal horodaté, alertes opérateur et export CSV / JSON."""
import csv
import json
import logging
from datetime import datetime
from pathlib import Path

import config as c


def evaluer_alertes(p, kpi):
    """Liste de (niveau, message)."""
    alertes = []
    for nom, exces in (("Ca(OH)2", p.exces_chaux), ("Na2CO3 purification", p.exces_soude_purif),
                       ("Na2CO3 carbonatation", p.exces_soude_carb)):
        if exces < 0:
            alertes.append(("CRITICAL", f"Sous-stœchiométrie en {nom} ({exces:.0%})"))
    if kpi["nacl_g_100g"] >= 0.99 * (35.7 + 0.03 * p.t_r103):
        alertes.append(("CRITICAL", "NaCl à saturation : risque de blocage dans la boucle"))
    if kpi["mg_li"] > c.MGLI_MAX:
        alertes.append(("WARNING", f"Ratio Mg/Li = {kpi['mg_li']:.2f} > {c.MGLI_MAX}"))
    if kpi["purete_pct"] < c.PURETE_MIN:
        alertes.append(("WARNING", f"Pureté = {kpi['purete_pct']:.2f} % < {c.PURETE_MIN} %"))
    return alertes or [("INFO", "Régime nominal")]


class JournalSimulation:
    """À conserver dans st.session_state côté Streamlit."""

    def __init__(self, dossier=None):
        self.dossier = Path(dossier or Path(__file__).resolve().parent.parent / "Resultats")
        self.dossier.mkdir(parents=True, exist_ok=True)
        self.historique = []
        self._precedent = None
        chemin = self.dossier / "simulation_control.log"
        self.logger = logging.getLogger(f"li2co3:{chemin}")
        self.logger.setLevel(logging.INFO)
        self.logger.propagate = False
        if not self.logger.handlers:          # évite les lignes en double
            h = logging.FileHandler(chemin, encoding="utf-8")
            h.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
            self.logger.addHandler(h)

    def enregistrer(self, params, resultat):
        """params : dictionnaire (dataclasses.asdict)."""
        if self._precedent:
            for cle, v in params.items():
                if v != self._precedent[cle]:
                    self.logger.info("Paramètre %s : %s -> %s", cle, self._precedent[cle], v)
        self._precedent = dict(params)
        k = resultat["kpi"]
        self.logger.info("Simulation : Li2CO3=%.2f kg/h, rendement=%.1f %%, pureté=%.2f %%",
                         k["li2co3_kg_h"], k["rendement_li_pct"], k["purete_pct"])
        for niveau, message in resultat["alertes"]:
            self.logger.log(getattr(logging, niveau), message)
        self.historique.append({
            "horodatage": datetime.now().isoformat(timespec="seconds"),
            **params, **k,
            "alertes": " | ".join(f"[{n}] {m}" for n, m in resultat["alertes"]),
        })

    def exporter_csv(self, chemin=None):
        chemin = Path(chemin or self.dossier / "historique.csv")
        if self.historique:
            with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.DictWriter(f, fieldnames=self.historique[0].keys())
                w.writeheader()
                w.writerows(self.historique)
        return chemin

    def exporter_json(self, chemin=None):
        chemin = Path(chemin or self.dossier / "historique.json")
        chemin.write_text(json.dumps(self.historique, ensure_ascii=False, indent=2), encoding="utf-8")
        return chemin
