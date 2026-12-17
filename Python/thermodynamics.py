"""Propriétés thermodynamiques, évaporation et cinétique."""
from math import exp, log, pi

import config as c

R, K_BOLTZMANN, N_A = 8.314, 1.380649e-23, 6.022e23


def solubilite_li2co3(t):
    """Solubilité inverse dans l'eau pure, g/100 g H2O (20 à 100 °C)."""
    return 1.54 - 0.0138 * t + 0.000055 * t ** 2


def solubilite_nacl(t):
    """g/100 g H2O, corrélation linéaire approchée."""
    return 35.7 + 0.03 * t


def dh_vaporisation(t):
    """kJ/kg."""
    return 2501.0 - 2.361 * t


def activite_eau(w_sels):
    """De 0,98 (eau) à 0,70 (saumure très concentrée)."""
    return max(0.70, 0.98 - 0.575 * w_sels)


def surface_bassin(i):
    """Surface (m2) dimensionnée pour retrouver l'évaporation nominale."""
    aw = activite_eau(c.W_SELS_ENTREE_REF[i])
    puissance = c.VAP_REF[i] / 3600 * dh_vaporisation(25.0) * 1000       # W
    return puissance / (c.ETA_SOL * c.G_REF * aw)


def evaporation_solaire(i, rayonnement, t_amb, humidite, w_sels):
    """m_vap = eta.G.A.aw / dHvap, corrigé de l'humidité relative (kg/h)."""
    flux = c.ETA_SOL * rayonnement * surface_bassin(i) * activite_eau(w_sels)
    correction_hr = max(0.0, 1 - humidite) / (1 - c.HR_REF)
    return flux / (dh_vaporisation(t_amb) * 1000) * correction_hr * 3600


def germe_critique(beta, t):
    """r* (m) et dG* (J) en nucléation primaire homogène."""
    if beta <= 1:
        return float("inf"), float("inf")
    v = c.M["Li2CO3"] * 1e-3 / (c.RHO_LI2CO3 * N_A)      # volume d'une molécule, m3
    r = 2 * v * c.GAMMA_SL / (K_BOLTZMANN * (t + 273.15) * log(beta))
    return r, 4 * pi * r ** 2 * c.GAMMA_SL / 3


def cinetique_csd(m_cristaux, debit_bouillie, t):
    """Cristallisoir MSMPR : B = kb.sigma^b, G = kg.sigma^g, L50 = 3,67.G.tau."""
    if m_cristaux <= 0 or debit_bouillie <= 0:
        return {"sigma": 0.0, "B": 0.0, "G": 0.0, "L50_um": 0.0, "tau_s": 0.0}
    volume = c.TAU_REF / 3600 * c.DWSIM_REF["S-11"]["TOTAL"] / c.RHO_BOUILLIE   # m3
    debit_vol = debit_bouillie / c.RHO_BOUILLIE                                 # m3/h
    tau = volume / debit_vol * 3600                                             # s
    mt = m_cristaux / debit_vol                                                 # kg/m3
    kg = c.KG_REF * exp(-c.EA_G / R * (1 / (t + 273.15) - 1 / (c.T_REF_R103 + 273.15)))
    a = 6 * c.KV * c.RHO_LI2CO3 * c.KB * kg ** 3 * tau ** 4
    sigma = (mt / a) ** (1 / (c.EXP_B + 3 * c.EXP_G))
    g = kg * sigma ** c.EXP_G
    return {"sigma": sigma, "B": c.KB * sigma ** c.EXP_B, "G": g,
            "L50_um": 3.67 * g * tau * 1e6, "tau_s": tau}
