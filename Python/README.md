# Modèles scientifiques Python

Python 3.10 ou plus (testé avec 3.12.3). Aucune dépendance externe.

Lancement, depuis la racine du dépôt : `python Python/scenarios.py` (résultats dans `Resultats/`).

| Fichier | Rôle |
|---|---|
| `data/` | données d'entrée et référence |
| `config.py` | constantes et paramètres |
| `thermodynamics.py` | propriétés, évaporation, cinétique |
| `equilibres.py` | équilibre solide-liquide |
| `process_model.py` | bilans par opération |
| `solveur.py` | boucle de recyclage |
| `scenarios.py` | scénarios et sensibilité |
| `controles.py` | fermeture, lithium, limites, comparaison |
| `logger_manager.py` | journal et alertes |

La référence provient du cahier des charges ; elle reste à confirmer avec DWSIM.
