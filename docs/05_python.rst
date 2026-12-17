Développement et simulation avec Python
==========================================

Architecture
------------

.. csv-table:: Modules du dossier Python
   :header-rows: 1

   "Fichier","Rôle"
   "``data/``","Alimentation et bilan de référence"
   "``config.py``","Constantes et paramètres"
   "``thermodynamics.py``","Solubilités, évaporation, cinétique"
   "``equilibres.py``","Équilibre solide-liquide"
   "``process_model.py``","Bilans des opérations unitaires"
   "``solveur.py``","Boucle de recyclage et indicateurs"
   "``scenarios.py``","Scénarios et sensibilité"
   "``controles.py``","Vérifications"
   "``logger_manager.py``","Journal et alertes"

Dépendances et exécution
------------------------

Le modèle n'utilise que la bibliothèque standard (testé avec Python 3.12.3). Depuis la racine du dépôt :

.. code-block:: bash

   python Python/scenarios.py

Correspondance entre équations et fonctions
-------------------------------------------

.. csv-table:: Équations et code
   :header-rows: 1

   "Équation","Fonction"
   ":eq:`bassin`","``process_model.bassin``"
   ":eq:`solubilite`","``thermodynamics.solubilite_li2co3``"
   ":eq:`dissous`","``equilibres.precipiter_li2co3``"
   ":eq:`solaire`","``thermodynamics.evaporation_solaire``"
   ":eq:`chaleur`","``solveur.run_simulation``"
   "Cinétique","``thermodynamics.cinetique_csd``"
   "Germe critique","``thermodynamics.germe_critique``"

Méthodes numériques
-------------------

Le recyclage est résolu par substitutions successives : le flux recyclé est recalculé jusqu'à une variation inférieure à
:math:`10^{-7}` kg/h, avec 3000 itérations au maximum. L'équilibre de Li₂CO₃ est résolu par dichotomie :

.. code-block:: python

   def precipiter_li2co3(n_li, n_co3, eau, t):
       """kmol/h de Li2CO3 solide. Les eaux-mères restent saturées à T.

       dissous = K_SEL.S(T).eau/100 . racine(c_CO3_ref / c_CO3)  (effet d'ion commun)
       Résolution par dichotomie.
       """
       maxi = min(n_li / 2, n_co3)
       if maxi <= 0 or eau <= 0:
           return 0.0

       def ecart(p):
           c_co3 = max((n_co3 - p) / eau, 1e-12)
           dissous = K_SEL * solubilite_li2co3(t) / 100 * eau * sqrt(C_CO3_REF / c_co3)
           return p + dissous / c.M["Li2CO3"] - n_li / 2

       if ecart(0.0) >= 0:
           return 0.0
       if ecart(maxi) <= 0:
           return maxi
       bas, haut = 0.0, maxi
       for _ in range(60):
           milieu = (bas + haut) / 2
           bas, haut = (milieu, haut) if ecart(milieu) < 0 else (bas, milieu)
       return (bas + haut) / 2

Contrôles
---------

- Fermeture globale et par opération : écart relatif global au nominal de 1.6e-14 %.
- Bilan élémentaire du lithium entre l'alimentation et les sorties.
- Absence de débit négatif et respect des plages d'entrée.
- Comparaison automatique au bilan de référence.
