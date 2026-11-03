import numpy as np
import classi

p1=classi.PET(2, 4, 5)
p2=classi.PET(3, 4, 5)

prova=np.array([p1, p2])

prova1=np.sort(prova)
print(prova1)