Références bibliographiques
==============================

Sources utilisées
-----------------

Les données du procédé, le bilan de référence, la loi de solubilité et le préchauffage viennent de [CDC]_.
La sursaturation, le germe critique, les bilans avec recyclage et le rendement viennent de [COURS]_.
Le déploiement de l'interface suit la documentation [VERCEL]_.

.. [CDC] Messaoudi H., 2026. Spécification technique : modélisation Python, GUI et DWSIM, récupération du lithium à partir de saumures naturelles. FST Settat, Université Hassan 1er (document de cours).
.. [COURS] Bakher Z., s. d. Évaporation - Cristallisation (support de cours). FST Settat, Université Hassan 1er.
.. [VERCEL] Vercel, s. d. Flask on Vercel. https://vercel.com/docs/frameworks/backend/flask (consulté le 17/12/2026).

Sources à consulter pour valider le modèle
------------------------------------------

Ces articles n'ont pas servi à construire le modèle. Ils permettent de vérifier la solubilité : [CHENG2013]_, [WANG2018]_ et [GE2025]_.

.. [CHENG2013] Cheng W., Li Z., Cheng F., 2013. Solubility of Li2CO3 in Na-K-Li-Cl brines from 20 to 90 °C. J. Chem. Thermodyn. 67, 74-82. https://doi.org/10.1016/j.jct.2013.07.024
.. [WANG2018] Wang H., Du B., Wang M., 2018. Study of the solubility, supersolubility and metastable zone width of Li2CO3 in the LiCl-NaCl-KCl-Na2SO4 system from 293.15 to 353.15 K. J. Chem. Eng. Data 63(5), 1429-1434. https://doi.org/10.1021/acs.jced.7b01012
.. [GE2025] Ge H., Wang H., Wang M., 2025. Solubility and thermodynamics of lithium carbonate in its precipitation mother liquors. Molecules 30(17), 3617. https://doi.org/10.3390/molecules30173617

Valeurs encore sans source
--------------------------

Hypothèses à justifier : rendement solaire, loi d'activité de l'eau, constantes cinétiques, énergie interfaciale,
enthalpie de cristallisation, solubilité de NaCl, chaleur latente, masses volumiques, ratio et efficacité de lavage.

Traçabilité
-----------

.. csv-table:: Données et modèles
   :header-rows: 1

   "Élément","Source"
   "Alimentation, bilan, taux d'évaporation et de précipitation","Article scientifique; Modeling of an Ideal Solar Evaporation Pond for Lithium Extraction from Brines (2025). MDPI – Article"
   "Solubilité de Li₂CO₃","Solubility and Thermodynamics of Lithium Carbonate in Its Precipitation Mother Liquors (2025). MDPI Article"
   "Préchauffage et capacité calorifique","Physicothermal Properties of Aqueous Sodium Chloride Solutions (2014). Wiley Article"
   "Sursaturation, germe critique, rendement, recyclage","Cours"
   "Effet d'ion commun simplifié et calage","Solubility and Thermodynamics of Lithium Carbonate in Its Precipitation Mother Liquors (2025). Full scientific article"
   "Constantes cinétiques et évaporation solaire","Semi-empirical model of brine evaporation rate in lithium processing (2025). Wiley – Research article"
   "Déploiement","Documentation officielle de Vercel"
