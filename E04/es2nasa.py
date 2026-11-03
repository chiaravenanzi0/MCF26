import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import inset_axes


url = "https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2025/refs/heads/main/dati/moduli_scientifici/ExoplanetsPars_2025.csv"
df = pd.read_csv(url, comment="#")

print(df.columns)

print(df.head())

#4-grafico massa-periodo oritale

#pianeti del sistema solare
sist_sol=np.array(["Mercurio", "Venere", "Terra", "Marte", "Giove", "Saturno", "Urano", "Nettuno"])

periodo_sol=np.array([87.97, 224.70, 365.26, 686.98, 4332.59, 10759, 30688, 60182])

massa_sol=np.array([ 0.000174, 0.00256, 0.00315, 0.000338, 1.0, 0.299, 0.0457, 0.0540])

raggio_sol=np.array([0.387, 0.723, 1.0, 1.524, 5.203, 9.537, 19.19, 30.07])


periodo=df["pl_orbper"]
massa=df["pl_bmassj"]

pianeti_validi=(periodo>0)&(massa>0)    #nel caso in cui ci siano pianeti con queste caratristiche

plt.figure(figsize=(10,7))
plt.scatter(periodo[pianeti_validi], massa[pianeti_validi], color="blue", label="esopianeti")
plt.scatter(periodo_sol, massa_sol, color="red", label="pianeti sist solare", marker='*')
plt.xscale("log")
plt.yscale("log")
plt.xlabel("periodo dell'orbita")
plt.ylabel("massa del pianeta")
plt.title("grafico massa del pianeta in funzione del periodo orbitale")
plt.legend()
plt.grid(True)

plt.show()

#grafico punto 5

r_max=df["pl_orbsmax"]
m_solare=df["st_mass"]
metodo=df["discoverymethod"]

#esopianeti
rapp=r_max**2/m_solare
validi5=(periodo>0)&(rapp>0)

#pianeti sist sol
rapp_sol=raggio_sol**2

#grafico
plt.figure(figsize=(10,7))
plt.scatter(periodo[validi5], rapp[validi5], color="blue", label="esopianeti", alpha=0.3)
plt.scatter(periodo_sol, rapp_sol, color="red", label="pianeti sist solare", marker="*")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("periodo")
plt.ylabel("r^2/m")
plt.title("grafico r^2/m")
plt.legend()
plt.grid(True)

plt.show()

#punto 6

transit = (metodo=="Transit") & pianeti_validi
radial = (metodo=="Radial Velocity") & pianeti_validi

periodo_transit=periodo.loc[transit]
massa_transit=massa.loc[transit]
periodo_radial=periodo.loc[radial]
massa_radial=massa.loc[radial]

plt.figure(figsize=(10,7))
plt.scatter(periodo_transit, massa_transit, color="blue", alpha=0.5, label="transit")
plt.scatter(periodo_radial, massa_radial, color="red", alpha=0.5, label="radial velocity")
plt.scatter(periodo_sol, massa_sol, color="goldenrod", marker="*", label="sistema solare")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("periodo")
plt.ylabel("massa pianeta")
plt.legend()
plt.grid(True)

plt.show()

#punto 7

massa_max=max(massa_transit.max(), massa_radial.max())
bin=np.linspace(0, massa_max, 41)

plt.figure(figsize=(10,7))
plt.hist(massa_transit, bins=bin, color="pink", alpha=0.2, label="transit")
plt.hist(massa_radial, bins=bin, color="mediumpurple", alpha=0.2, label="radial")
plt.hist(massa_sol, bins=bin, color="lightskyblue", alpha=0.2, label="pianeti sistema solare" )
plt.xlabel("massa del pianeta")
plt.ylabel("numero di pianeti")
plt.title("istogramma")
plt.grid(True)

plt.show()

#punto 8

log_transit=np.log10(massa_transit)
log_radial=np.log10(massa_radial)
log_sol=np.log10(massa_sol)

log_min=min(log_transit.min(), log_radial.min())
log_max=max(log_transit.max(), log_radial.max())

bin_log=np.linspace(log_min, log_max, 41)

plt.figure(figsize=(10,7))
plt.hist(log_transit, bins=bin_log, color="pink", alpha=0.2, label="m transit")
plt.hist(log_radial, bins=bin_log, color="mediumpurple", alpha=0.2, label="m radial")
plt.hist(log_sol, bins=bin_log, color="lightskyblue", alpha=0.2, label="m sist solare")
plt.xlabel("log massa pianeta")
plt.ylabel("numero pianeti")
plt.title("log base 10")
plt.grid(True)
plt.legend()

plt.show()