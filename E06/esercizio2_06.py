import numpy as np
# import sys
# import scipy
import matplotlib.pyplot as plt
from matplotlib import  transforms
#RANDOM WALK
def spostamento(s, N):      #questi parametri li definisco io quando richiamo la funzione nello script
    phi=np.random.uniform(0, 2*np.pi, N)
    delta_x=s*np.cos(phi)
    delta_y=s*np.sin(phi)
    tmpx=0
    tmpy=0
    x=np.array([0])
    y=np.array([0])
    for i in range (N):
        tmpx=tmpx+delta_x[i]
        tmpy=tmpy+delta_y[i]

        x=np.append(x, tmpx)
        y=np.append(y, tmpy)

    return x, y