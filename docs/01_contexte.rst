Présentation et contexte industriel
======================================

Sujet attribué
--------------

Récupération du lithium à partir de saumures naturelles : évaporation solaire, séparation des sels et cristallisation du Li₂CO₃.

Produit et usages
-----------------

Le carbonate de lithium (Li₂CO₃) est un solide blanc, peu soluble dans l'eau, dont la solubilité diminue quand la
température augmente. Il sert à fabriquer les matériaux de cathode des batteries lithium-ion, et il est aussi employé
dans les verres et vitrocéramiques, l'électrolyse de l'aluminium et la pharmacie. La qualité « batterie » vise ici une
pureté massique d'au moins 99,5 %.

Matière première
----------------

La matière première est une saumure naturelle de type Salar d'Atacama, à 25 °C et 1,01325 bar, avec un débit nominal de
10 000 kg/h [CDC]_. Le lithium y est très dilué et accompagné de sels de sodium, potassium et magnésium et d'acide borique.

Enjeux industriels
------------------

- Concentrer le lithium par énergie solaire, ce qui limite l'énergie achetée mais demande de grandes surfaces.
- Séparer le magnésium, le calcium, les sulfates et le bore, qui dégradent la pureté.
- Limiter les pertes de lithium entraîné avec les sels et dans les eaux-mères.
- Gérer l'eau évaporée et les solides rejetés, dans des régions souvent arides.

Objectifs quantifiés
--------------------

.. csv-table:: Objectifs de l'étude
   :header-rows: 1

   "Objectif","Cible"
   "Écart entre DWSIM et Python","< 2 %"
   "Pureté du Li₂CO₃","≥ 99,5 %"
   "Alerte sur le ratio Mg/Li","> 5"
   "Alerte sur la pureté","< 99,2 %"
   "Rendement avec recyclage (cahier des charges)","> 90 %"

Périmètre
---------

Le périmètre va de l'alimentation en saumure brute au Li₂CO₃ séché : trois bassins, abattement du bore, deux étages de
purification chimique, préchauffage, carbonatation, filtration, lavage, séchage et recyclage des eaux-mères. L'extraction
de la saumure, le traitement des rejets et l'étude économique sont hors périmètre.

Nature des données
------------------

.. csv-table:: Origine des données
   :header-rows: 1

   "Catégorie","Contenu"
   "Données industrielles mesurées","Aucune dans ce travail"
   "Données de référence","Composition, bilan et paramètres opératoires du cahier des charges"
   "Données bibliographiques","Définitions et équations du cours ; articles à consulter pour validation"
   "Hypothèses pédagogiques","Cinétique, évaporation solaire, lavage, masses volumiques (voir la modélisation)"
