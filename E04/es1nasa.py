import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

#esercizio 1
url = "https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2025/refs/heads/main/dati/moduli_scientifici/kplr010666592-2011240104155_slc.csv"

df = pd.read_csv(url)

#esercizio 2

print(df.columns)

#esercizio 3-4

tempo=df["TIME"]
flusso=df["PDCSAP_FLUX"]
flusso_err=df["PDCSAP_FLUX_ERR"]

plt.figure(figsize=(10, 7))
plt.errorbar(tempo, flusso,  yerr=flusso_err, fmt='o' )
plt.xlabel("tempo")
plt.ylabel("flusso")
plt.title("Flusso dati NASA")

#5
plt.savefig("grafico_err.pdf")

plt.show()

#6
df1=df.loc[(df["TIME"] > 954.5) & (df["TIME"] < 955.5)]
tempo1=df1["TIME"]
flusso1 = df1["PDCSAP_FLUX"]
flusso_err1 = df1["PDCSAP_FLUX_ERR"]


fig, ax = plt.subplots(figsize=(6,3))
ax.errorbar(tempo1, flusso1, yerr=flusso_err1, fmt='o', markersize=3)

ax.set_xlabel("Tempo")
ax.set_ylabel("Flusso")
ax.set_title("Flusso tra 954 e 956")

plt.show()

#7 

fig, ax = plt.subplots(figsize=(10, 6))

ax.errorbar(tempo, flusso, yerr=flusso_err, fmt='o', markersize=2)

ax.set_xlabel("Tempo")
ax.set_ylabel("Flusso")
ax.set_title("Flusso dati NASA con ingrandimento")


ins_ax = ax.inset_axes([0.55, 0.50, 0.4, 0.4])

ins_ax.errorbar(tempo1, flusso1, yerr=flusso_err1, fmt='o', markersize=3)

ins_ax.set_xlim(954.5, 955.5)

ins_ax.set_title("Zoom 954-956", fontsize=9)

ax.indicate_inset_zoom(ins_ax, edgecolor="black")

plt.savefig("grafico_punto7.pdf")
plt.show()
