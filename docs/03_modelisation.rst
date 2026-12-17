Modélisation mathématique et thermodynamique
===============================================

Hypothèses et régime
--------------------

- Régime permanent, sans accumulation, à 1,01325 bar.
- Les espèces sont suivies sous forme de sels ; les hydrates (carnallite, bischofite) ne sont pas distingués.
- Li₂CO₃ cristallise sous forme anhydre.
- Les solides séparés en zones 1 à 3 n'entraînent pas de liquide.
- Le lavage ne redissout pas Li₂CO₃.

Variables et conditions aux limites
-----------------------------------

.. csv-table:: Variables d'entrée
   :header-rows: 1

   "Variable","Minimum","Maximum","Unité"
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

Les conditions à l'entrée sont le débit, la composition et la température de la saumure. La teneur nominale en lithium
est de 0,1528 % massique.

Bilans de matière
-----------------

Pour chaque opération :

.. math::
   :label: bilan

   \sum \dot m_{entrées} = \sum \dot m_{sorties}

Les débits :math:`\dot m` sont en kg/h. Les réactions sont calculées en kmol/h, :math:`\dot n_i = \dot m_i / M_i`.
Les masses molaires sont calculées à partir des masses atomiques, ce qui ferme exactement :eq:`bilan`.

Pour une évaporation de taux :math:`\tau_e` et une fraction précipitée :math:`f_s` du sel :math:`s` :

.. math::
   :label: bassin

   \dot m_{H_2O}^{s} = (1-\tau_e)\,\dot m_{H_2O}^{e}, \qquad
   \dot m_{s}^{s} = \left(1 - f_s^{ref}\frac{\tau_e}{\tau_e^{ref}}\right)\dot m_{s}^{e}

Réactions
---------

.. math::

   MgSO_4 + Ca(OH)_2 &\rightarrow Mg(OH)_2\downarrow + CaSO_4\downarrow \\
   MgCl_2 + Ca(OH)_2 &\rightarrow Mg(OH)_2\downarrow + CaCl_2 \\
   CaCl_2 + Na_2CO_3 &\rightarrow CaCO_3\downarrow + 2\,NaCl \\
   Ca(OH)_2 + Na_2CO_3 &\rightarrow CaCO_3\downarrow + 2\,NaOH \\
   2\,LiCl + Na_2CO_3 &\rightarrow Li_2CO_3\downarrow + 2\,NaCl

La dose de chaux vaut :math:`\dot n_{Mg}(1+\varepsilon)` et celle de soude de purification
:math:`\dot n_{Ca}(1+\varepsilon)`, où :math:`\varepsilon` est l'excès.

Équilibre solide-liquide
------------------------

La solubilité de Li₂CO₃ dans l'eau pure, en g pour 100 g d'eau, est [CDC]_ :

.. math::
   :label: solubilite

   S(T) = 1{,}54 - 0{,}0138\,T + 0{,}000055\,T^2 \qquad 20 \le T \le 100\ ^\circ C

.. figure:: _static/solubilite.png
   :alt: Solubilité de Li2CO3 en fonction de la température
   :width: 85%

   Solubilité inverse donnée par l'équation :eq:`solubilite`.

Dans R-103, la masse dissoute tient compte d'un effet d'ion commun simplifié :

.. math::
   :label: dissous

   m_{dis} = k_s\,\frac{S(T)}{100}\,m_{H_2O}\sqrt{\frac{c_{CO_3}^{ref}}{c_{CO_3}}}

La constante :math:`k_s` est calée pour obtenir une conversion de 82 % à 85 °C. La quantité cristallisée est la racine
du bilan en lithium, trouvée par dichotomie. Aucun coefficient d'activité n'est calculé : le modèle de Debye-Hückel du
cours [COURS]_ ne s'applique pas aux saumures concentrées, et un modèle de Pitzer serait nécessaire. NaCl précipite si sa
concentration dépasse sa solubilité approchée.

Évaporation solaire
-------------------

.. math::
   :label: solaire

   \dot m_{vap} = \frac{\eta\,G\,A\,a_w}{\Delta H_{vap}}\cdot\frac{1-HR}{1-HR_{ref}}

avec :math:`\eta = 0{,}70`, :math:`HR_{ref} = 0{,}20`, :math:`a_w = \max(0{,}70 ;\ 0{,}98 - 0{,}575\,w_{sels})` et
:math:`\Delta H_{vap} = 2501 - 2{,}361\,T` en kJ/kg. Les surfaces calées sur le point nominal valent
6 491, 4 606 et 1 373 m².

Bilan d'énergie
---------------

.. math::
   :label: chaleur

   Q_{H101} = \frac{\dot m_{S09}\,C_p\,(T_{R103}-T_{amb})}{3600}, \qquad C_p = 3{,}45\ kJ\,kg^{-1}\,K^{-1}

La chaleur de cristallisation est estimée par :math:`Q_c = \dot n_{Li_2CO_3}\,\Delta H_c` avec
:math:`\Delta H_c = 17{,}6` kJ/mol (endothermique, valeur à vérifier).

Sursaturation, nucléation et croissance
---------------------------------------

La sursaturation relative et le rapport de sursaturation sont [COURS]_ :

.. math::

   \sigma = \frac{C - C^*}{C^*}, \qquad \beta = \frac{C}{C^*} = 1 + \sigma

Le germe critique en nucléation primaire homogène a pour rayon et énergie :

.. math::

   r^* = \frac{2 V \gamma}{k T \ln\beta}, \qquad \Delta G^* = \frac{4}{3}\pi r^{*2}\gamma

La cinétique suit :math:`B = k_b\,\sigma^{b}` et :math:`G = k_g\,\sigma^{g}`, avec :math:`b = 2{,}5`, :math:`g = 1{,}7` et
une loi d'Arrhenius sur :math:`k_g` (40 kJ/mol). Pour un cristallisoir parfaitement mélangé :

.. math::

   M_T = 6\,k_v\,\rho_c\,B\,G^3\,\tau^4, \qquad L_{50} = 3{,}67\,G\,\tau

Ces constantes sont calées et non mesurées.

Pureté et rendement
-------------------

.. math::

   P = \frac{m_{Li_2CO_3}}{m_{produit}}, \qquad \eta_{Li} = \frac{m_{Li,\,produit}}{m_{Li,\,alimentation}}
