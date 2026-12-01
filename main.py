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
    Nu = 5000
    Ng = 76727
elif (website == "flickr"):
    Nu = 5000
    Ng = 39867

#k=25

print("radi matrice")
S, A_pravi, A_test, A_train, A_val, A_t = matrice(website, Nu, Ng)
stat = statistika(A_pravi, S)

print(stat)
print("radi sc matricu")
#sc = tKatzC(A, S, 0.5, 0.5, 3)
sc = svd(A_train, S, 0.5, A_train.T @ A_train, 10)

print("racuna info")
sensitivity, specificity = [], []
for k in range(5, 51, 5):
    prec, sens, spec= pss(A_train, A_test, sc, k)
    sensitivity.append(sens)
    specificity.append(1-spec)
    print(k, prec*100, sens, spec)

fig, ax = plt.subplots()
ax.plot(specificity, sensitivity)
ax.set(xlabel='1-specificity', ylabel='avg sensitivity',
       title='latent factors - Orkut')
ax.grid()
plt.show()