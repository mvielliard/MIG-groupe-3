import numpy as np
import pandas as pd

def young_poisson(
    cl, cs,
    L, u_L,
    f,
    T_air, T_eau,
    tol_T=0.002,          # tolérance constructeur : 0,2 % de la force mesurée
    rho_eau=997.62,
    N=100000
):

    # TIRAGE DES GRANDEURS

    # Epaisseur : loi uniforme sur +/- u_L
    L_MC = np.random.uniform(L - u_L, L + u_L, N)

    # Temps de propagation : aller-retour (2L)
    dt_l = 2*L / cl
    dt_s = 2*L / cs

    # Incertitude temporelle : loi uniforme sur +/- T/2
    u_dt = 1 / (2*f)
    dt_l_MC = dt_l + np.random.uniform(-u_dt, u_dt, N)
    dt_s_MC = dt_s + np.random.uniform(-u_dt, u_dt, N)

    # Tensions : tolérance constructeur proportionnelle à la mesure
    # -> loi uniforme sur +/- tol_T * T (incertitude de type B)
    h_air = tol_T * T_air
    h_eau = tol_T * T_eau
    T_air_MC = np.random.uniform(T_air - h_air, T_air + h_air, N)
    T_eau_MC = np.random.uniform(T_eau - h_eau, T_eau + h_eau, N)

    # CALCULS

    cl_MC = 2*L_MC / dt_l_MC
    cs_MC = 2*L_MC / dt_s_MC

    rho_MC = rho_eau / (1 - T_eau_MC / T_air_MC)

    E_MC = (
        rho_MC * cs_MC**2
        * (3*cl_MC**2 - 4*cs_MC**2)
        / (cl_MC**2 - cs_MC**2)
    )

    nu_MC = (
        cl_MC**2 - 2*cs_MC**2
    ) / (
        2*(cl_MC**2 - cs_MC**2)
    )

    # VALEURS MOYENNES

    rho = rho_eau / (1 - T_eau / T_air)

    E = (
        rho * cs**2 * (3*cl**2 - 4*cs**2)
        / (cl**2 - cs**2)
    )

    nu = (
        cl**2 - 2*cs**2
    ) / (
        2*(cl**2 - cs**2)
    )

    # INCERTITUDES

    u_cl = np.std(cl_MC, ddof=1)
    u_cs = np.std(cs_MC, ddof=1)
    u_rho = np.std(rho_MC, ddof=1)
    u_E = np.std(E_MC, ddof=1)
    u_nu = np.std(nu_MC, ddof=1)

    # AFFICHAGE DES RESULTATS

    df = pd.DataFrame([
        ["cl", cl, u_cl, "m/s"],
        ["cs", cs, u_cs, "m/s"],
        ["rho", rho, u_rho, "kg/m³"],
        ["E", E/1e9, u_E/1e9, "GPa"],
        ["nu", nu, u_nu, "—"]
    ], columns=["Grandeur", "Valeur", "Incertitude", "Unité"])

    return df


## Verre 3

# Célérités mesurées directement (m/s)
cl = 5784
cs = 3343

# Epaisseur (m)
L = 20.60e-3
u_L = 0.2e-3  # Tolérance

# Fréquence du signal (Hz)
f = 5e6

# Tensions mesurées
T_air = 0.9608
T_eau = 0.6523

# Tolérance constructeur sur les tensions : 0,2 % de la valeur mesurée
# (domine l'incertitude statistique de type A, négligée ici : > 1000 essais)
tol_T = 0.002

# Nombre de simulations
N = 100000

# Calcul
df = young_poisson(
    cl, cs,
    L, u_L,
    f,
    T_air, T_eau,
    tol_T=tol_T,
    N=N
)

# Affichage
print(df.to_string(
    index=False,
    formatters={
        "Valeur": lambda x: f"{x:,.3f}".replace(",", " ").replace(".", ","),
        "Incertitude": lambda x: f"{x:,.3f}".replace(",", " ").replace(".", ",")
    }
))


