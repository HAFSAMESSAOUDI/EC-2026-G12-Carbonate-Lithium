"""Équilibre solide-liquide de Li2CO3."""
from math import sqrt

import config as c
from thermodynamics import solubilite_li2co3


def _calage():
    """Cale le modèle sur le point DWSIM : X = 82 % à 85 °C."""
    ref = c.DWSIM_REF
    n_li = ref["S-09"]["LiCl"] / c.M["LiCl"]
    eau = ref["S-11"]["H2O"]
    n_dissous = (1 - c.X_REF) * n_li / 2
    k_sel = n_dissous * c.M["Li2CO3"] / (eau / 100) / solubilite_li2co3(c.T_REF_R103)
    n_mgcl2 = ref["S-05"]["MgCl2"] / c.M["MgCl2"]
    n_mg = n_mgcl2 + ref["S-05"]["MgSO4"] / c.M["MgSO4"]
    n_ca = n_mgcl2 + 0.02 * n_mg
    co3_libre = 1.05 * n_li / 2 + 0.05 * n_ca - c.X_REF * n_li / 2
    return k_sel, co3_libre / eau


K_SEL, C_CO3_REF = _calage()


def precipiter_li2co3(n_li, n_co3, eau, t):
    """kmol/h de Li2CO3 solide. Les eaux-mères restent saturées à T.

    dissous = K_SEL.S(T).eau/100 . racine(c_CO3_ref / c_CO3)  (effet d'ion commun)
    Résolution par dichotomie.
    """
    maxi = min(n_li / 2, n_co3)
    if maxi <= 0 or eau <= 0:
        return 0.0

    def ecart(p):
        c_co3 = max((n_co3 - p) / eau, 1e-12)
        dissous = K_SEL * solubilite_li2co3(t) / 100 * eau * sqrt(C_CO3_REF / c_co3)
        return p + dissous / c.M["Li2CO3"] - n_li / 2

    if ecart(0.0) >= 0:
        return 0.0
    if ecart(maxi) <= 0:
        return maxi
    bas, haut = 0.0, maxi
    for _ in range(60):
        milieu = (bas + haut) / 2
        bas, haut = (milieu, haut) if ecart(milieu) < 0 else (bas, milieu)
    return (bas + haut) / 2
