# Résultats et comparaison

Reproduction : `pip install matplotlib` puis `python Resultats/generer_resultats.py` (nécessite `Python/`).

## Base de calcul (identique pour DWSIM)

- Alimentation : 10 000 kg/h, 25 °C, 1,01325 bar.
- Composition (kg/h) : H2O 7061,72 ; NaCl 2043,65 ; KCl 378,54 ; MgCl2 207,03 ; MgSO4 191,43 ; LiCl 93,31 ; H3BO3 24,30.
- Évaporation 50, 70 et 65 % ; R-103 à 85 °C, conversion 82 % ; excès chaux 2 %, soude 5 % ; sans recyclage.
- Convergence du recyclage : variation maximale inférieure à 1e-7 kg/h.
- Écart relatif : (Python - DWSIM) / DWSIM. Si la référence est nulle, seul l'écart absolu est donné.

La colonne `valeur_DWSIM` de `comparaison.csv` est à remplir, puis relancer le script.

## Interprétation (modèle Python)

- L'évaporation retire l'eau et précipite NaCl et KCl ; le lithium se concentre jusqu'au bassin 3 (Mg/Li = 3,24).
- Production : 60,18 kg/h de Li2CO3, rendement 74,0 %.
- Une température plus élevée diminue la solubilité de Li2CO3 et augmente le rendement.
- À 90 % de recyclage, le rendement atteint 85,7 %. Les pertes au bassin 3 et au traitement du bore le limitent.
- La pureté (99,8 %) dépend de l'efficacité de lavage supposée (90 %) : c'est une estimation.
