Références bibliographiques
==============================

Sources utilisées
-----------------

Les données du procédé, le bilan de référence, la loi de solubilité et le préchauffage viennent de [CDC]_.
La sursaturation, le germe critique, les bilans avec recyclage et le rendement viennent de [COURS]_.
Le déploiement de l'interface suit la documentation [VERCEL]_.

.. [CDC] Messaoudi H., 2026. Spécification technique : modélisation Python, GUI et DWSIM, récupération du lithium à partir de saumures naturelles. FST Settat, Université Hassan 1er (document de cours).
.. [COURS] Bakher Z., s. d. Évaporation - Cristallisation (support de cours). FST Settat, Université Hassan 1er.
.. [VERCEL] Vercel, s. d. Flask on Vercel. https://vercel.com/docs/frameworks/backend/flask.

Sources à consulter pour valider le modèle
------------------------------------------

Ces articles n'ont pas servi à construire le modèle. Ils permettent de vérifier la solubilité : [CHENG2013]_, [WANG2018]_ et [GE2025]_.

.. [CHENG2013] Cheng W., Li Z., Cheng F., 2013. Solubility of Li2CO3 in Na-K-Li-Cl brines from 20 to 90 °C. J. Chem. Thermodyn. 67, 74-82. https://doi.org/10.1016/j.jct.2013.07.024
.. [WANG2018] Wang H., Du B., Wang M., 2018. Study of the solubility, supersolubility and metastable zone width of Li2CO3 in the LiCl-NaCl-KCl-Na2SO4 system from 293.15 to 353.15 K. J. Chem. Eng. Data 63(5), 1429-1434. https://doi.org/10.1021/acs.jced.7b01012
.. [GE2025] Ge H., Wang H., Wang M., 2025. Solubility and thermodynamics of lithium carbonate in its precipitation mother liquors. Molecules 30(17), 3617. https://doi.org/10.3390/molecules30173617

Sources scientifiques complémentaires
=======================================

Ces articles scientifiques permettent de vérifier les modèles,
les propriétés physico-chimiques et les phénomènes étudiés :

.. [POND2025] Silva M., Ruiz M. C. et Padilla R., 2025.
   Modeling of an Ideal Solar Evaporation Pond for Lithium Extraction
   from Brines. Minerals, 15(10), 1078.
   https://doi.org/10.3390/min15101078

.. [GE2025] Ge H., Wang H. et Wang M., 2025.
   Solubility and Thermodynamics of Lithium Carbonate in Its
   Precipitation Mother Liquors. Molecules, 30(17), 3617.
   https://doi.org/10.3390/molecules30173617

.. [NACL2014] Physicothermal Properties of Aqueous Sodium Chloride
   Solutions, 2014. Journal of Food Process Engineering, 38(3), 234-242.
   https://doi.org/10.1111/jfpe.12160

.. [EVAP2025] Aleman-Sanchez D. et Bertin D., 2025.
   Semi-empirical model of brine evaporation rate in lithium processing.
   Canadian Journal of Chemical Engineering, 103(8), 3704-3712.
   https://doi.org/10.1002/cjce.25604

.. [CRYST2024] Chen P.-C., Jhuang J.-H., Tseng C.-E. et Lin Z.-Y., 2024.
   Crystallization Kinetics of Lithium Carbonate in a Continuous
   Stirred-Tank Crystallizer. Crystals, 14(12), 1021.
   https://doi.org/10.3390/cryst14121021

.. [BATTAGLIA2022] Battaglia G. et al., 2022.
   Recovery of Lithium Carbonate from Dilute Li-Rich Brine via
   Homogeneous and Heterogeneous Precipitation.
   Industrial & Engineering Chemistry Research, 61(36), 13589-13602.
   https://doi.org/10.1021/acs.iecr.2c01397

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
