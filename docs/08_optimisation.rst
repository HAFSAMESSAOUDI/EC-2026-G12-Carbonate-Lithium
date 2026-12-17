Analyse critique et optimisation
===================================

Problème posé
-------------

- Variables : température de R-103, recyclage, excès de Na₂CO₃ à la carbonatation, évaporation du bassin 3.
- Contraintes : pureté ≥ 99,5 % et Mg/Li ≤ 5.
- Critère : rendement en lithium maximal, puis examen de la chaleur et du réactif.
- Méthode : balayage d'une grille de 240 combinaisons.

.. code-block:: python

   for t, r, x, ev in itertools.product([75, 80, 85, 90, 95], [0, .5, .9, .95],
                                        [.02, .05, .10, .15], [.5, .65, .8]):
       k = run_simulation(Params(t_r103=t, recyclage=r, exces_soude_carb=x, evap3=ev))["kpi"]

Scénarios nominal et améliorés
------------------------------

.. csv-table:: Résultats de l'optimisation
   :header-rows: 1

   "Scénario","T (°C)","Recyclage","Excès soude","Évap. bassin 3","Rendement (%)","kg Na₂CO₃/kg","H-101 (kW)"
   "Nominal","85","0,00","0,05","0,65","74,0","3,72","86,2"
   "Compromis proposé","85","0,90","0,10","0,80","86,4","2,58","79,9"
   "Maximum de la grille","95","0,95","0,15","0,80","87,2","2,55","96,4"

Le compromis est limité à 85 °C, 90 % de recyclage et 10 % d'excès. Un maximum situé au bord de la grille indique que le
modèle ne pénalise pas assez les coûts, l'accumulation d'impuretés et l'énergie.

Sensibilité aux paramètres
--------------------------

.. csv-table:: Température de R-103
   :header-rows: 1

   "T (°C)","Rendement (%)","Li₂CO₃ (kg/h)","H-101 (kW)"
   "60,00","71,7","58,33","50,3"
   "65,00","72,3","58,76","57,5"
   "70,00","72,8","59,16","64,7"
   "75,00","73,2","59,53","71,9"
   "80,00","73,6","59,88","79,0"
   "85,00","74,0","60,18","86,2"
   "90,00","74,3","60,46","93,4"
   "95,00","74,6","60,70","100,6"

.. csv-table:: Recyclage
   :header-rows: 1

   "Taux","Rendement (%)","Li₂CO₃ (kg/h)","H-101 (kW)"
   "0,00","74,0","60,18","86,2"
   "0,20","75,9","61,69","94,3"
   "0,40","78,1","63,48","103,7"
   "0,60","80,7","65,61","114,6"
   "0,80","83,8","68,18","127,9"
   "0,90","85,7","69,68","136,1"
   "0,95","86,7","70,49","141,7"

.. csv-table:: Excès de Na₂CO₃ (carbonatation)
   :header-rows: 1

   "Excès","Rendement (%)","Li₂CO₃ (kg/h)","H-101 (kW)"
   "0,00","73,0","59,37","86,2"
   "0,05","74,0","60,18","86,2"
   "0,10","74,8","60,86","86,2"
   "0,15","75,6","61,44","86,2"

.. csv-table:: Teneur en Li de la saumure
   :header-rows: 1

   "Li (%)","Rendement (%)","Li₂CO₃ (kg/h)","H-101 (kW)"
   "0,10","66,9","35,58","84,6"
   "0,15","73,8","58,89","86,1"
   "0,20","77,2","82,19","87,6"
   "0,25","79,3","105,49","89,1"


.. figure:: _static/temperature.png
   :alt: Rendement selon la température
   :width: 85%

   Effet de la température.

.. figure:: _static/recyclage.png
   :alt: Rendement selon le recyclage
   :width: 85%

   Effet du recyclage.

.. figure:: _static/solaire.png
   :alt: Rendement selon le rayonnement solaire
   :width: 85%

   Effet du rayonnement solaire à surfaces fixes.

Compromis, incertitudes et extrapolation
----------------------------------------

- Une température plus élevée augmente le rendement mais aussi la puissance de H-101.
- Le recyclage augmente le rendement mais aussi le débit à chauffer et le risque d'accumulation d'impuretés.
- La pureté dépend surtout de l'efficacité de lavage, qui est supposée.
- La météo réelle, la géométrie des bassins, les infiltrations et la co-précipitation de sels doubles de lithium ne sont
  pas représentées. L'extrapolation industrielle demande des essais pilotes.
