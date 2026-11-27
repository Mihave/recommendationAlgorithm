import matplotlib.pyplot as plt
import numpy as np
import random
random.seed(42)

from scipy.sparse import lil_array, csr_array, block_array
from scipy.sparse.linalg import svds

from obrada import matrice, statistika
from modeli import tKatzC, svd
from evaluation import pss

website='orkut'

if (website == "orkut"):
    Nu = 500
    Ng = 68888

#k=25


S, A, A_pravi, A_test = matrice(website, Nu, Ng)
stat = statistika(A, S)

print(stat)

#sc = tKatzC(A, S, 0.5, 0.5, 5)
sc = svd(A, S, 0.5, A.T @ A, 10)


A = A.tocsr()

sensitivity, specificity = [], []
for k in range(5, 51, 5):
    prec, sens, spec= pss(A, A_test, sc, k)
    sensitivity.append(sens)
    specificity.append(1-spec)
    print(k, prec*100, sens, spec)

fig, ax = plt.subplots()
ax.plot(specificity, sensitivity)
ax.set(xlabel='1-specificity', ylabel='avg sensitivity',
       title='latent factors - Orkut')
ax.grid()
plt.show()