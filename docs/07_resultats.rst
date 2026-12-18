Résultats et comparaison DWSIM/Python
========================================

Indicateurs
-----------

.. csv-table:: Indicateurs au point nominal
   :header-rows: 1

   "Indicateur","Valeur","Unité"
   "Productivité en Li₂CO₃","60,18","kg/h"
   "Rendement de récupération du Li","74,0","%"
   "Pureté estimée","99,80","%"
   "Ratio massique Mg/Li (S-04)","3,24","-"
   "Consommation de Na₂CO₃","3,72","kg/kg de produit"
   "Puissance H-101","86,2","kW"
   "Chaleur de cristallisation","4,0","kW"
   "Sursaturation","0,50","-"
   "Taille médiane L50 estimée","25,0","µm"
   "Rayon critique","3,5","nm"

L'eau évaporée dans les bassins (6 691,0 kg/h) n'est pas récupérée.

Bilan de matière Python
-----------------------

.. csv-table:: Débits par espèce (kg/h), passe unique
   :header-rows: 1

   "Espèce","S-01","S-02","S-03","S-04","S-05","S-07","S-09","S-11"
   "H2O","7 061,72","3 530,86","1 059,26","370,74","370,74","808,93","1 261,72","1 593,31"
   "NaCl","2 043,65","715,28","107,29","16,09","16,09","16,09","130,47","225,67"
   "KCl","378,54","378,54","94,64","14,20","14,20","14,20","14,20","14,20"
   "MgCl2","207,03","207,03","207,03","93,16","93,16","0,00","0,00","0,00"
   "MgSO4","191,43","191,43","191,43","114,86","114,86","0,00","0,00","0,00"
   "LiCl","93,31","93,31","93,31","88,64","84,21","84,21","84,21","15,15"
   "H3BO3","24,30","24,30","24,30","24,30","0,49","0,49","0,49","0,49"
   "CaCl2","0,00","0,00","0,00","0,00","0,00","108,60","0,00","0,00"
   "Ca(OH)2","0,00","0,00","0,00","0,00","0,00","2,86","0,00","0,00"
   "Na2CO3","0,00","0,00","0,00","0,00","0,00","0,00","5,39","29,60"
   "NaOH","0,00","0,00","0,00","0,00","0,00","0,00","3,09","3,09"
   "Li2CO3","0,00","0,00","0,00","0,00","0,00","0,00","0,00","60,18"
   "Total","9 999,98","5 140,75","1 777,25","722,00","693,75","1 035,38","1 499,56","1 941,69"

.. figure:: _static/profil_li.png
   :alt: Teneur en lithium à chaque étape
   :width: 85%

   Concentration du lithium au fil du procédé.

.. figure:: _static/pertes_li.png
   :alt: Répartition du lithium entre produit et pertes
   :width: 85%

   Devenir du lithium de l'alimentation.

Scénarios
---------

.. csv-table:: Comparaison des scénarios (Python)
   :header-rows: 1

   "Scénario","Li₂CO₃ (kg/h)","Rendement (%)","Pureté (%)","Mg/Li","H-101 (kW)"
   "Nominal","60,18","74,0","99,80","3,24","86,2"
   "Recyclage 90 %","69,68","85,7","99,81","2,66","136,1"
   "Solaire 400 W/m²","32,35","39,8","99,72","5,45","387,6"
   "Sous-stœchiométrie","50,21","61,7","75,34","3,24","76,8"

Comparaison DWSIM/Python
------------------------

Base commune : 10 000 kg/h (2,778 kg/s), 25 °C, 1,01325 bar, composition de ``S-01``, sans recyclage. Les valeurs DWSIM proviennent du rapport ``MySimulation_48`` (converties de kg/s en kg/h en multipliant par 3 600). L'écart relatif vaut :math:`(\text{Python} - \text{DWSIM}) / \text{DWSIM} \times 100`.

.. csv-table:: Comparaison DWSIM vs Python (régime nominal, passe unique)
   :header-rows: 1

   "Grandeur","DWSIM","Python","Écart (%)"
   "Débit total S-04 (kg/h)","722,16","722,00","-0,02"
   "Débit total S-09 (kg/h)","1 500,84","1 499,56","-0,09"
   "Débit total S-11 (kg/h)","1 942,92","1 941,69","-0,06"
   "Li₂CO₃ produit (kg/h)","60,19","60,18","-0,02"
   "Rendement Li (%)","74,02","74,00","-0,03"
   "Pureté (%)","100,00","99,80","-0,20"

Tous les indicateurs de bilan matière et de performance concordent à **moins de 0,2 %**, bien en dessous du seuil de tolérance de 2 % exigé par le cahier des charges. L'écart résiduel de 0,20 % sur la pureté s'explique par le fait que DWSIM considère une séparation idéale (fraction molaire de ``Li2CO3-PROD`` égale à 1,00), tandis que le modèle Python estime une pureté réaliste de 99,80 % tenant compte de l'entraînement résiduel de sels dissous.

La liste complète se trouve dans ``Resultats/comparaison.csv``.

Vérification par rapport au cahier des charges
----------------------------------------------

Sur 63 valeurs du bilan de référence, 61 sont reproduites à moins de 2 % [CDC]_.

.. csv-table:: Valeurs hors tolérance
   :header-rows: 1

   "Grandeur","Référence","Python","Écart (%)"
   "S-09 Na2CO3","9,40","8,48","-9,76"
   "S-11 Na2CO3","30,15","32,69","8,42"

Ces écarts concernent la base en excès : le modèle additionne Na₂CO₃ et NaOH. Dans la référence, la somme des espèces
de S-11 diffère aussi du total indiqué d'environ 4 kg/h. Ce bon accord vient en partie du calage du modèle sur ces mêmes
données : il ne constitue pas une validation physique.
