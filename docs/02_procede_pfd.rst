Étapes de production et PFD
==============================

PFD
---

.. figure:: _static/pfd.svg
   :alt: Schéma du procédé avec équipements et repères des courants
   :width: 100%

   PFD du scénario étudié. Le fichier ``_static/pfd.svg`` est la source éditable.

Zone 1 : évaporation solaire
----------------------------

Trois bassins en série (POND-1 à POND-3) évaporent respectivement 50, 70 et 65 % de l'eau. La halite précipite d'abord,
puis la sylvinite, puis des sels de magnésium. Le modèle suit ces solides sous forme de sels anhydres.

Zone 2 : abattement du bore
---------------------------

SEP-B élimine 98 % de H₃BO₃ et entraîne 5 % du LiCl.

Zone 3 : purification chimique
------------------------------

R-101 ajoute un lait de chaux à 25 % (excès 2 %) qui précipite Mg(OH)₂ et CaSO₄ (CAKE-1). R-102 ajoute une solution de
Na₂CO₃ à 20 % (excès 5 %) qui précipite le calcium en CaCO₃ (CAKE-2).

Zone 4 : cristallisation et finition
------------------------------------

H-101 chauffe la saumure purifiée à 85 °C. R-103 ajoute du Na₂CO₃ à 25 % (excès 5 %) et cristallise Li₂CO₃. F-103 donne un
gâteau à 10 % d'eau, lavé à l'eau chaude, puis séché à 110 °C dans D-101. Les eaux-mères ML-1 sont recyclées à 90 % et
purgées à 10 %. Le retour vers POND-3, où l'eau est réévaporée, est un choix de ce travail.

Tableau des courants
--------------------

.. csv-table:: Courants principaux au point nominal (passe unique)
   :header-rows: 1

   "Flux","Débit (kg/h)","Composition massique principale","T (°C)","P (bar)","État"
   "S-01","9 999,98","H2O 70,6 % ; NaCl 20,4 % ; KCl 3,8 % ; MgCl2 2,1 %","25","1,01325","liquide"
   "S-02","5 140,75","H2O 68,7 % ; NaCl 13,9 % ; KCl 7,4 % ; MgCl2 4,0 %","25","1,01325","liquide"
   "S-03","1 777,25","H2O 59,6 % ; MgCl2 11,6 % ; MgSO4 10,8 % ; NaCl 6,0 %","25","1,01325","liquide"
   "S-04","722,00","H2O 51,3 % ; MgSO4 15,9 % ; MgCl2 12,9 % ; LiCl 12,3 %","25","1,01325","liquide"
   "S-05","693,75","H2O 53,4 % ; MgSO4 16,6 % ; MgCl2 13,4 % ; LiCl 12,1 %","25","1,01325","liquide"
   "S-07","1 035,38","H2O 78,1 % ; CaCl2 10,5 % ; LiCl 8,1 % ; NaCl 1,6 %","25","1,01325","liquide"
   "S-09","1 499,56","H2O 84,1 % ; NaCl 8,7 % ; LiCl 5,6 % ; KCl 0,9 %","25","1,01325","liquide"
   "S-11","1 941,69","H2O 82,1 % ; NaCl 11,6 % ; Li2CO3 3,1 % ; Na2CO3 1,5 %","85","1,01325","bouillie"
   "Li2CO3-PROD","60,30","Li2CO3 99,8 % ; NaCl 0,2 % ; Na2CO3 0,0 % ; LiCl 0,0 %","110","1,01325","solide"

.. csv-table:: Réactifs, rejets et eaux-mères
   :header-rows: 1

   "Flux","Nature","Débit (kg/h)"
   "S-LIME","Lait de chaux à 25 %","584,26"
   "S-SODA-1","Na₂CO₃ à 20 %","565,98"
   "S-SODA-2","Na₂CO₃ à 25 %","442,13"
   "WASH","Eau déionisée de lavage","60,18"
   "V-01, V-02, V-03","Eau évaporée","6 691,0"
   "SALT-1","Halite","1 328,37"
   "SALT-2","Sylvinite","891,89"
   "SALT-3","Sels de Na, K et Mg","366,74"
   "B-WASTE","Rejet borique","28,25"
   "CAKE-1","Mg(OH)₂ et CaSO₄","242,62"
   "CAKE-2","CaCO₃","101,80"
   "ML-1","Eaux-mères","1 934,88"

Utilités
--------

- Rayonnement solaire pour évaporer 6 691,0 kg/h d'eau, soit environ 4,5 MW de chaleur latente.
- Chaleur au préchauffeur H-101 : 86,2 kW.
- Chaux, carbonate de sodium et eau déionisée.
- Chaleur au sécheur D-101 et énergie de pompage, non quantifiées dans ce modèle.
