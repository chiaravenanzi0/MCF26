import numpy as np
# import sys
# import scipy
import matplotlib.pyplot as plt
from matplotlib import  transforms

#metodo montecarlo distribuzione di probabilità secondo legge precisa
#genero numeri casuali con funzione tra 0 e 1

#metodo hit or miss
N=100000
#altezza massima 3*100/1000=0.3
x=np.random.uniform(0, 10, N)
y=np.random.uniform(0, 0.3, N)

presi= y <= ((3/1000)*x**2)
p=x[presi]

# presi=[]
# for i in range (N):
#     if y[i] <= ((3/1000)*x[i]**2):
#         presi.append(x[i])

#grafico 1
plt.figure(figsize=(9,6))
plt.hist(p, bins=40, density=True, label="Hit or Miss")
t = np.linspace(0, 10, 1000)
plt.plot(t, 3/1000*t**2, color="red")
plt.title("hit or miss")
plt.xlabel("valori presi")
plt.ylabel("Densità di probabilità")
plt.grid(True)
plt.legend()
plt.show()

#metodo cumulativa
z=np.random.random(N)

def cum_inv(z):
    return 10*z**(1/3)

c=cum_inv(z)

#grafico 2
plt.figure(figsize=(9,6))
plt.hist(c, bins=40, density=True, label="Cumulativa")
plt.plot(t, 3/1000*t**2, color="red")
plt.title("Cumulativa")
plt.xlabel("valori di c")
plt.ylabel("densità di probabilità")
plt.grid(True)
plt.legend()
plt.show()