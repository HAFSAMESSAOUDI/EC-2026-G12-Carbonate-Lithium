Simulation du procédé avec DWSIM
===================================

Cette section présente la configuration, l'architecture du flowsheet, la convergence ainsi que les résultats et limites de la simulation réalisée sous DWSIM (rapport ``MySimulation_48``) sur la base nominale de 10 000 kg/h (2,778 kg/s) de saumure type Salar d'Atacama à 25 °C (298,15 K) et 1,01325 bar (101 325 Pa).

Version, composants et modèle thermodynamique
---------------------------------------------

La simulation a été construite sous DWSIM en régime permanent (steady-state) avec des espèces moléculaires neutres représentant les sels dissous, les précipités et les réactifs :

* **Solvant** : ``Water`` (H₂O).
* **Sels de la saumure** : ``Sodium Chloride`` (NaCl), ``Potassium Chloride`` (KCl), ``Lithium Chloride`` (LiCl), ``Magnesium Chloride`` (MgCl₂), ``Magnesium Sulfate`` (MgSO₄) et ``Boric Acid`` (H₃BO₃).
* **Réactifs et produits** : ``Calcium Hydroxide`` (Ca(OH)₂), ``Magnesium Hydroxide`` (Mg(OH)₂), ``Calcium Sulfate`` (CaSO₄), ``Calcium Chloride`` (CaCl₂), ``Sodium Carbonate`` (Na₂CO₃), ``Calcium Carbonate`` (CaCO₃), ``Sodium Hydroxide`` (NaOH) et ``Lithium Carbonate`` (Li₂CO₃).

Le modèle thermodynamique est basé sur un package de coefficients d'activité (NRTL/UNIQUAC) configuré en mode équilibre de phases avec gestion des solides, complété par des réactions de conversion et des séparateurs de composés pour maîtriser la stœchiométrie et les rendements par étape.

Flowsheet et spécifications
---------------------------

Le schéma de procédé (`MySimulation_48`) comprend **20 opérations unitaires** : 3 réacteurs de conversion (``RCT_Conversion``), 4 mélangeurs (``NodeIn``), 2 échangeurs/chauffeurs (``Heater``) et 11 séparateurs de composés (``ComponentSeparator``) :

.. csv-table:: Équipements principaux du flowsheet DWSIM
   :header-rows: 1

   "Zone","Blocs DWSIM","Fonction / Spécification"
   "Zone 1 — Bassins solaires","POND-1_EVAP, POND-1_SALT, POND-2_EVAP, POND-2_SALT, POND-3_EVAP, POND-3_SALT","Évaporation isotherme (V-01, V-02, V-03) et précipitation fractionnée (SALT-1, SALT-2, SALT-3)"
   "Zone 2 — Abattement bore","SEP-B","Élimination sélective de 98 % de H₃BO₃ (B-WASTE) avec 5 % de perte sur LiCl"
   "Zone 3 — Purification Mg/SO₄","MIX-1, CONV-R1 (R-101), CS-8 (F-101)","Lait de chaux S-LIME (0,1623 kg/s), conversion isotherme 25 °C, séparation CAKE-1"
   "Zone 3 — Purification Ca","MIX-2, RCONV-3 (R-102), CS-9 (F-102)","Solution SODA-1 (0,1574 kg/s), conversion isotherme 25 °C, séparation CAKE-2"
   "Zone 4 — Carbonatation","HT-1, MIX-3, RCONV-2 (R-103), CS-10 (F-103)","Préchauffage S-09 à 85 °C (106,2 kW), ajout S-SODA-2 (0,1228 kg/s), conversion LiCl 82 %, filtration WET-CAKE / ML-1"
   "Zone 4 — Lavage & Séchage","MIX-4, HT-2, CS-11","Lavage à l'eau chaude (WASH-H2O, 90 °C), séchage à 110 °C (38,35 kW), sortie Li2CO3-PROD"

Solveur et convergence
----------------------

L'ensemble du flowsheet en passe unique (sans boucle de recyclage active dans ``MySimulation_48``) converge sans erreur de bilan matière :

* **Domaine de pression** : 101 325 Pa (1,01325 bar) constant sur l'ensemble des courants.
* **Bilan massique global** : alimentation ``S-01`` = 2,778 kg/s (10 000,8 kg/h) ; produit sec ``Li2CO3-PROD`` = 0,01672 kg/s (60,19 kg/h) ; eaux-mères ``ML-1`` = 0,523 kg/s (1 882,8 kg/h).
* **Puissances thermiques principales** : ``HT-1`` (``E12``) = **106,2 kW** pour chauffer ``S-09`` de 25 °C à 85 °C ; ``HT-2`` (``E16``) = **38,35 kW** pour le séchage à 110 °C ; puissance totale de chauffage rapportée par DWSIM = 241,9 kW (et 778 kW de refroidissement apparent).

Fichier natif et reproduction
-----------------------------

Le fichier natif DWSIM correspondant est à placer dans le dossier ``DWSIM/`` du dépôt (ex. ``DWSIM/MySimulation_48.dwxmz``), accompagné du rapport PDF généré ``DWSIM_Report_20261217_112126.pdf``.

Cristallisation traitée hors DWSIM
----------------------------------

Dans l'édition Open Source de DWSIM, la précipitation thermodynamique multi-sels via produits de solubilité (Extended UNIQUAC / e-NRTL) et la cinétique de cristallisation (sursaturation, nucléation, croissance et distribution de taille $L_{50}$) ne sont pas gérées nativement. La réaction de carbonatation est donc modélisée sous DWSIM par un réacteur de conversion isotherme (``RCONV-2``, conversion fixée à 82 %), tandis que le modèle Python prend en charge la courbe de solubilité inverse du Li₂CO₃ et l'estimation de la taille médiane des cristaux ($L_{50} = 25,0\ \mu m$).

Résultats et limites
--------------------

Les résultats massiques de DWSIM sont pleinement cohérents avec le cahier des charges et le modèle Python (écarts relatifs inférieurs à 0,2 % sur les flux principaux). Deux limites numériques du rapport DWSIM ont toutefois été identifiées et documentées :

* **Températures aberrantes sur les flux solides isolés** : les courants solides purs sortant des ``ComponentSeparator`` (``SALT-1`` à 1 074 K, ``CAKE-2`` à 1 941 K, ``WET-CAKE`` et ``Li2CO3-PROD`` à 2 000 K) atteignent la borne numérique du solveur enthalpique lors du calcul de flash PH sans point d'ébullition valide. Ce comportement n'affecte pas les bilans de matière.
* **Estimation économique générique** : le module de coûts intégré applique des corrélations forfaitaires (±30–50 %, facteur de Lang = 3,5, 8 000 h/an) attribuant un coût identique à tous les séparateurs (50 378 $) et à tous les réacteurs/échangeurs (40 302 $), pour un CAPEX total indicatif de 3,21 M$ et un OPEX de 734 k$/an.
