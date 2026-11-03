import numpy as np
import pandas as pd

def somma_1(n):
    sum_1=0
    for i in range(1, n+1):
       sum_1=sum_1 + i

    return sum_1

def somma_2(n):
    sum_2=0
    for i in range(1, n+1):
        sum_2=sum_2+np.sqrt(i)

    return sum_2

def somma_prodotto(n):
    s=0
    p=1
    for i in range(1, n+1):
        s=s+i

    for i in range(1, n+1):
        p=p*i

    return s, p

def sommatoria(n, alpha=1):
    s=0
    for i in range(1, n+1):
        s=s+i**alpha
    return s