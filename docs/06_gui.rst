Interface graphique et utilisation
=====================================

Outil retenu
------------

L'interface est une application web : serveur Flask (``GUI/app.py``), page HTML, feuille CSS et JavaScript, graphiques
Plotly. Les calculs sont faits par le code du dossier ``Python/``.

Écrans
------

- Bandeau : teneur en lithium à chaque étape.
- Panneau de réglages.
- Alertes et indicateurs.
- Trois graphiques : lithium par étape, solubilité, devenir du lithium.
- Comparaison avec la référence du cahier des charges.
- Journal, exportable en CSV et en ``.log``.

.. Ajouter ici les captures, par exemple :
   .. figure:: _static/gui_accueil.png

Entrées
-------

.. csv-table:: Entrées et plages admissibles
   :header-rows: 1

   "Entrée","Minimum","Maximum","Unité"
   "``debit``","5 000,00","20 000,00","kg/h"
   "``li_pct``","0,10","0,25","% mass."
   "``evap1``","0,20","0,80","fraction"
   "``evap2``","0,30","0,85","fraction"
   "``evap3``","0,30","0,85","fraction"
   "``rayonnement``","400,00","900,00","W/m2"
   "``t_amb``","15,00","40,00","°C"
   "``humidite``","0,05","0,60","fraction"
   "``exces_chaux``","-0,10","0,15","fraction"
   "``exces_soude_purif``","-0,10","0,15","fraction"
   "``exces_soude_carb``","-0,10","0,15","fraction"
   "``t_r103``","60,00","95,00","°C"
   "``recyclage``","0,00","0,95","fraction"

Un excès négatif simule un défaut de réactif. Le mode d'évaporation est « par taux » ou « solaire ».

Sorties et messages
-------------------

.. csv-table:: Alertes
   :header-rows: 1

   "Niveau","Condition"
   "INFO","Régime nominal"
   "WARNING","Mg/Li > 5 ou pureté < 99,2 %"
   "CRITICAL","Sous-stœchiométrie ou NaCl à saturation"

Si la simulation échoue, la page affiche « Simulation impossible » suivi de la cause.

Lancement local
---------------

.. code-block:: bash

   pip install -r GUI/requirements.txt
   python GUI/app.py

L'application est alors disponible à l'adresse ``http://127.0.0.1:5000``.

Scénario d'utilisation
----------------------

#. Garder les valeurs par défaut : environ 60,18 kg/h et 74,0 % de rendement.
#. Porter le recyclage à 0,90 : environ 85,7 %.
#. Mettre l'excès de chaux à -0,10 : une alerte CRITICAL apparaît.

Hébergement et limites
----------------------

L'application nécessite un serveur Python ; elle est prévue sur Vercel et non sur GitHub Pages. Les fonctions sont sans
état : le journal est conservé dans le navigateur et disparaît si la page est rechargée. Les graphiques demandent une
connexion au CDN de Plotly.

.. Ajouter ici l'URL publiée après le déploiement.
