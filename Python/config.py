"""Constantes physico-chimiques, paramètres opératoires et données DWSIM de référence."""
from dataclasses import dataclass
from math import pi

# ---------- Masses molaires (g/mol), calculées pour fermer exactement les bilans ----------
_A = {"H": 1.008, "Li": 6.941, "B": 10.811, "C": 12.011, "O": 15.999, "Na": 22.990,
      "Mg": 24.305, "S": 32.065, "Cl": 35.453, "K": 39.098, "Ca": 40.078}


def _m(**atomes):
    return sum(_A[e] * n for e, n in atomes.items())


M = {
    "H2O": _m(H=2, O=1), "NaCl": _m(Na=1, Cl=1), "KCl": _m(K=1, Cl=1),
    "MgCl2": _m(Mg=1, Cl=2), "MgSO4": _m(Mg=1, S=1, O=4), "LiCl": _m(Li=1, Cl=1),
    "H3BO3": _m(H=3, B=1, O=3), "CaCl2": _m(Ca=1, Cl=2), "Ca(OH)2": _m(Ca=1, O=2, H=2),
    "Na2CO3": _m(Na=2, C=1, O=3), "NaOH": _m(Na=1, O=1, H=1), "Na2SO4": _m(Na=2, S=1, O=4),
    "Li2CO3": _m(Li=2, C=1, O=3), "Mg(OH)2": _m(Mg=1, O=2, H=2),
    "CaSO4": _m(Ca=1, S=1, O=4), "CaCO3": _m(Ca=1, C=1, O=3), "MgCO3": _m(Mg=1, C=1, O=3),
}
M_LI, M_MG = _A["Li"], _A["Mg"]

# ---------- Alimentation de référence (kg/h) ----------
F_REF = 10_000.0
FEED_REF = {"H2O": 7061.72, "NaCl": 2043.65, "KCl": 378.54, "MgCl2": 207.03,
            "MgSO4": 191.43, "LiCl": 93.31, "H3BO3": 24.30}
LI_PCT_REF = FEED_REF["LiCl"] * M_LI / M["LiCl"] / F_REF * 100

# ---------- Zone 1 : bassins ----------
EVAP_REF = (0.50, 0.70, 0.65)
PRECIP_REF = (
    {"NaCl": 0.65},
    {"NaCl": 0.85, "KCl": 0.75},
    {"NaCl": 0.85, "KCl": 0.85, "MgCl2": 0.55, "MgSO4": 0.40, "LiCl": 0.05},
)
VAP_REF = (3530.86, 2471.60, 688.52)          # kg/h
W_SELS_ENTREE_REF = (0.294, 0.313, 0.404)     # fraction de sels à l'entrée de chaque bassin
ETA_SOL, G_REF, HR_REF = 0.70, 650.0, 0.20    # hypothèses (climat type Atacama)

# ---------- Zones 2 et 3 ----------
BORE_ELIMINE, PERTE_LI_BORE = 0.98, 0.05
TITRE_CHAUX, TITRE_SOUDE_PURIF, TITRE_SOUDE_CARB = 0.25, 0.20, 0.25

# ---------- Zone 4 ----------
T_REF_R103, X_REF = 85.0, 0.82
HUMIDITE_GATEAU = 0.10
RATIO_LAVAGE = 1.0          # kg eau / kg solide (hypothèse)
EFFICACITE_LAVAGE = 0.90    # hypothèse
CP_SAUMURE = 3.45           # kJ/(kg.K)
DH_CRIST = 17.6             # kJ/mol, endothermique (à vérifier dans la littérature)

# ---------- Cinétique (modèle MSMPR, constantes calées : sigma=0,5 et L50=25 µm) ----------
KG_REF, EXP_G, EA_G = 6.15e-9, 1.7, 40_000.0   # m/s, -, J/mol
KB, EXP_B = 2.67e10, 2.5                        # nuclei/(m3.s), -
KV, RHO_LI2CO3, RHO_BOUILLIE = pi / 6, 2110.0, 1150.0
TAU_REF = 3600.0                                # s
SIGMA_CRIT, K_INCLUSION = 0.8, 0.002            # co-précipitation de Na+
GAMMA_SL = 0.06                                 # J/m2, énergie interfaciale (hypothèse)

# ---------- Seuils d'alerte ----------
MGLI_MAX, PURETE_MIN, PURETE_CIBLE = 5.0, 99.2, 99.5


@dataclass
class Params:
    """Paramètres réglables depuis le tableau de bord."""
    debit: float = 10_000.0          # kg/h
    li_pct: float = LI_PCT_REF       # % massique de Li
    mode_evap: str = "taux"          # "taux" ou "solaire"
    evap1: float = 0.50
    evap2: float = 0.70
    evap3: float = 0.65
    rayonnement: float = 650.0       # W/m2 (mode solaire)
    t_amb: float = 25.0              # °C
    humidite: float = 0.20           # (mode solaire)
    exces_chaux: float = 0.02
    exces_soude_purif: float = 0.05
    exces_soude_carb: float = 0.05
    t_r103: float = 85.0             # °C
    recyclage: float = 0.0           # 0 = passe unique (base du tableau DWSIM)


# ---------- Référence DWSIM (kg/h) ----------
_COLS = ("H2O", "NaCl", "KCl", "MgCl2", "MgSO4", "LiCl", "H3BO3", "Ca", "Na2CO3", "Li2CO3", "TOTAL")
_TABLE = {
    "S-01": (7061.72, 2043.65, 378.54, 207.03, 191.43, 93.31, 24.30, 0, 0, 0, 10000.00),
    "S-02": (3530.86, 715.28, 378.54, 207.03, 191.43, 93.31, 24.30, 0, 0, 0, 5140.76),
    "S-03": (1059.26, 107.29, 94.64, 207.03, 191.43, 93.31, 24.30, 0, 0, 0, 1777.26),
    "S-04": (370.74, 16.09, 14.20, 93.16, 114.86, 88.64, 24.30, 0, 0, 0, 722.00),
    "S-05": (370.74, 16.09, 14.20, 93.16, 114.86, 84.21, 0.49, 0, 0, 0, 693.75),
    "S-07": (808.93, 16.09, 14.20, 0, 0, 84.21, 0.49, 111.50, 0, 0, 1035.63),
    "S-09": (1262.14, 130.31, 14.20, 0, 0, 84.21, 0.49, 0, 9.40, 0, 1500.75),
    "S-11": (1593.74, 224.98, 14.20, 0, 0, 15.16, 0.49, 0, 30.15, 60.18, 1942.88),
}
DWSIM_REF = {flux: {c: v for c, v in zip(_COLS, vals) if v} for flux, vals in _TABLE.items()}
DWSIM_REF["Li2CO3-PROD"] = {"Li2CO3": 60.18}
