# Interface graphique

Outil : Flask, HTML, CSS, JavaScript et Plotly 2.35.2. Nécessite le dossier `Python/`.

Depuis la racine : `pip install -r GUI/requirements.txt` puis `python GUI/app.py` (http://127.0.0.1:5000).

## Entrées et plages de validité

Les fractions s'écrivent en décimal (0,02 = 2 %). Une valeur négative d'excès simule un défaut de réactif.
`mode_evap` vaut `taux` (utilise evap1 à 3) ou `solaire` (utilise rayonnement, t_amb, humidité à 0,20 par défaut).

| Entrée | Min | Max | Unité |
|---|---|---|---|
| debit | 5000 | 20000 | kg/h |
| li_pct | 0.1 | 0.25 | % mass. |
| evap1 | 0.2 | 0.8 | fraction |
| evap2 | 0.3 | 0.85 | fraction |
| evap3 | 0.3 | 0.85 | fraction |
| rayonnement | 400 | 900 | W/m2 |
| t_amb | 15 | 40 | °C |
| humidite | 0.05 | 0.6 | fraction |
| exces_chaux | -0.1 | 0.15 | fraction |
| exces_soude_purif | -0.1 | 0.15 | fraction |
| exces_soude_carb | -0.1 | 0.15 | fraction |
| t_r103 | 60 | 95 | °C |
| recyclage | 0 | 0.95 | fraction |

## Sorties

Production de Li2CO3 (kg/h), rendement en Li (%), pureté estimée (%), ratio massique Mg/Li, réactif par kg de produit, puissance H-101 (kW). Alertes : INFO nominal, WARNING (Mg/Li > 5 ou pureté < 99,2 %), CRITICAL (sous-stœchiométrie ou NaCl saturé). La pureté et la taille L50 sont des estimations.

## Scénario de démonstration

1. Réglages par défaut : environ 60,2 kg/h et 74 % de rendement.
2. Recyclage 0,90 : environ 85,7 %.
3. Excès Ca(OH)2 à -0,10 : alerte CRITICAL.
