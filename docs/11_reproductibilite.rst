Reproduction du travail
==========================

Versions
--------

.. csv-table:: Logiciels
   :header-rows: 1

   "Logiciel","Version"
   "Python","3.12.3 (3.10 ou plus)"
   "Flask","voir ``GUI/requirements.txt``"
   "Sphinx","9.1.0"
   "matplotlib","pour ``Resultats/`` uniquement"
   "DWSIM",""

Fichiers et paramètres
----------------------

Les dossiers ``Python/``, ``GUI/``, ``Resultats/``, ``DWSIM/`` et ``docs/`` sont nécessaires. Les débits sont en kg/h,
les températures en °C et les fractions en décimal. Les scénarios sont définis dans ``Python/scenarios.py`` : nominal,
recyclage 90 %, solaire faible et sous-stœchiométrie.

Ordre des étapes
----------------

#. Ouvrir et résoudre le fichier DWSIM du dossier ``DWSIM/``.
#. Exécuter le modèle Python.
#. Générer les résultats.
#. Lancer l'interface.
#. Construire la documentation.

.. code-block:: bash

   python Python/scenarios.py
   pip install matplotlib
   python Resultats/generer_resultats.py
   pip install -r GUI/requirements.txt
   python GUI/app.py
   pip install -r docs/requirements.txt
   python -m sphinx -n -W -b html docs docs/_build/html

Auteurs et répartition du travail
---------------------------------

.. csv-table:: Répartition
   :header-rows: 1

   "Étudiant","Tâches"
   "MARZAK Anass",""
   "Chrouii Amine",""

Version des résultats
---------------------

.. Ajouter le tag ou le commit correspondant aux résultats présentés.
