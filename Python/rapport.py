"""Rapports d'optimisation : Excel (graphiques natifs) et Word (graphiques en images)."""
import base64
import io
from datetime import date

from docx import Document
from docx.shared import Cm
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

REGLAGES = {"t_r103": "T R-103 (°C)", "exces_chaux": "Excès Ca(OH)2", "exces_soude_purif": "Excès Na2CO3 purification",
            "exces_soude_carb": "Excès Na2CO3 carbonatation", "recyclage": "Taux de recyclage",
            "evap1": "Évaporation bassin 1", "evap2": "Évaporation bassin 2", "evap3": "Évaporation bassin 3"}
KPI = {"li2co3_kg_h": "Li2CO3 (kg/h)", "rendement_li_pct": "Rendement Li (%)", "purete_pct": "Pureté (%)",
       "mg_li": "Mg/Li", "na2co3_par_li2co3": "Na2CO3 / Li2CO3", "q_h101_kw": "Q H-101 (kW)"}
OBJ = {"profit": "Profit horaire ($/h)", "production": "Production de Li2CO3 (kg/h)"}


def _lignes(d, noms, cle):
    return [(t, d["base"][cle][k], d["opt"][cle][k]) for k, t in noms.items()]


def _conclusion(d):
    b, o = d["base"]["kpi"], d["opt"]["kpi"]
    gain = (o["li2co3_kg_h"] / b["li2co3_kg_h"] - 1) * 100 if b["li2co3_kg_h"] else 0
    return (f"L'optimisation ({d['evaluations']} simulations) fait passer la production de {b['li2co3_kg_h']:.2f} à "
            f"{o['li2co3_kg_h']:.2f} kg/h ({gain:+.1f} %), pour une pureté de {o['purete_pct']:.2f} % et un rapport Mg/Li de "
            f"{o['mg_li']:.2f}. Fonction objectif : {d['score_base']:.2f} → {d['score_opt']:.2f}.")


def xlsx_bytes(d):
    wb = Workbook()
    ws = wb.active
    ws.title = "Résumé"
    tete = PatternFill("solid", fgColor="0F3D4C")
    ws["A1"] = "Rapport d'optimisation : procédé Li2CO3"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = f"Date : {date.today():%d/%m/%Y} · Objectif : {OBJ.get(d.get('objectif'), '')}"
    ws["A3"] = _conclusion(d)
    r = 5
    for titre, noms, cle in (("Réglages", REGLAGES, "params"), ("Indicateurs", KPI, "kpi")):
        for j, h in enumerate((titre, "Avant", "Optimisé"), 1):
            c = ws.cell(r, j, h)
            c.font, c.fill = Font(bold=True, color="FFFFFF"), tete
        for t, a, b in _lignes(d, noms, cle):
            r += 1
            ws.cell(r, 1, t), ws.cell(r, 2, round(a, 4)), ws.cell(r, 3, round(b, 4))
        r += 2
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = ws.column_dimensions["C"].width = 14

    def courbe(feuille, titre, x_col, y_col, x_titre, y_titre, ancre, n):
        ch = LineChart()
        ch.title, ch.height, ch.width = titre, 8, 15
        ch.x_axis.title, ch.y_axis.title = x_titre, y_titre
        ch.x_axis.delete = ch.y_axis.delete = False
        ch.add_data(Reference(feuille, min_col=y_col, min_row=1, max_row=n + 1), titles_from_data=True)
        ch.set_categories(Reference(feuille, min_col=x_col, min_row=2, max_row=n + 1))
        ch.legend = None
        feuille.add_chart(ch, ancre)

    wh = wb.create_sheet("Convergence")
    wh.append(["Simulation n°", "Meilleur objectif"])
    for i, v in enumerate(d["historique"], 1):
        wh.append([i, round(v, 4)])
    courbe(wh, "Convergence", 1, 2, "Simulation n°", "Meilleur objectif", "D2", len(d["historique"]))
    for cle, nom, col in (("t_r103", "Sensibilité T R-103", "T R-103 (°C)"), ("recyclage", "Sensibilité recyclage", "Recyclage")):
        s = wb.create_sheet(nom)
        s.append([col, "Li2CO3 (kg/h)", "Pureté (%)", "Rendement Li (%)", "Mg/Li"])
        for x in d["sensibilite"][cle]:
            s.append([x[cle], round(x["li2co3_kg_h"], 3), round(x["purete_pct"], 3), round(x["rendement_li_pct"], 3), round(x["mg_li"], 3)])
        n = len(d["sensibilite"][cle])
        courbe(s, "Production", 1, 2, col, "kg/h", "G2", n)
        courbe(s, "Pureté", 1, 3, col, "%", "G19", n)
        for c in "ABCDE":
            s.column_dimensions[c].width = 18
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def docx_bytes(d, images):
    doc = Document()
    doc.add_heading("Rapport d'optimisation : procédé Li₂CO₃", 0)
    doc.add_paragraph(f"Date : {date.today():%d/%m/%Y}")
    doc.add_heading("1. Objectif et méthode", 1)
    p = d.get("prix", {})
    doc.add_paragraph(f"Fonction objectif : {OBJ.get(d.get('objectif'), '')}. Contraintes : pureté ≥ 99,2 %, Mg/Li ≤ 5. "
                      f"Méthode : exploration aléatoire puis raffinement par coordonnée ({d['evaluations']} simulations). "
                      + (f"Prix : Li₂CO₃ {p['li']} $/kg, Na₂CO₃ {p['soude']} $/kg, Ca(OH)₂ {p['chaux']} $/kg, énergie {p['energie']} $/kWh." if p else ""))
    doc.add_heading("2. Résultats", 1)
    doc.add_paragraph(_conclusion(d))
    for titre, noms, cle in (("Réglages", REGLAGES, "params"), ("Indicateurs", KPI, "kpi")):
        doc.add_heading(titre, 2)
        t = doc.add_table(rows=1, cols=3)
        t.style = "Light Grid Accent 1"
        for c, h in zip(t.rows[0].cells, ("", "Avant", "Optimisé")):
            c.text = h
        for nom, a, b in _lignes(d, noms, cle):
            cells = t.add_row().cells
            cells[0].text, cells[1].text, cells[2].text = nom, f"{a:.3f}", f"{b:.3f}"
    doc.add_heading("3. Graphiques", 1)
    for cle, legende in (("h", "Convergence de l'optimisation"), ("s1", "Production en fonction de la température R-103"),
                         ("s2", "Pureté en fonction de la température R-103"), ("s3", "Production en fonction du recyclage")):
        img = images.get(cle)
        if img:
            doc.add_picture(io.BytesIO(base64.b64decode(img.split(",")[-1])), width=Cm(15))
            doc.add_paragraph(legende).italic = True
    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()
