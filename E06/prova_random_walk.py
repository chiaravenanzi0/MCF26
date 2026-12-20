import esercizio2_06
from esercizio2_06 import spostamento
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import  transforms

#punto A
N=1000
s=1
n_camm=5
x=np.zeros((5, N+1))
y=np.zeros((5, N+1))

plt.figure(figsize=(9, 7))
for i in range(5):
    x[i], y[i]=spostamento(s, N)
    plt.plot(x[i], y[i], label=f"spostamento {i+1}")


plt.xlabel("spostamento x")
plt.ylabel("spostamento y")
plt.grid(True)
plt.title("spostamento 2D")
plt.legend()
plt.show()

#punto B
#grafico con due pannelli
fig, ax= plt.subplots(1, 2, figsize=(12, 6))
passi = np.arange(N+1)

for i in range (n_camm):
    ax[0].plot(x[i], y[i], label=f"spostamento {i+1}")
    r2=x[i]**2 + y[i]**2
    ax[1].plot(passi, r2, label=f"spostamento {i+1}")

ax[0].set_title("spostamento 2D")
ax[0].set_xlabel("spostamento x")
ax[0].set_ylabel("spostamento y")
ax[0].grid(True)
ax[0].legend()

ax[1].set_title("distanza al quadrato")
ax[1].set_xlabel("numero di passi")
ax[1].set_ylabel("r²")
ax[1].grid(True)
ax[1].legend()

plt.tight_layout()
plt.show()
