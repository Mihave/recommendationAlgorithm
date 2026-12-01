import matplotlib.pyplot as plt
import numpy as np
import random
random.seed(42)

from scipy.sparse import lil_array, csr_array, block_array
from scipy.sparse.linalg import svds

from obrada import matrice, statistika
from modeli import tKatzC, svd
from evaluation import pss

website='flickr'

lam = 0.1
#beta = 0.1
d = 90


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
#sc = tKatzC(A_train, S, lam, beta, 3)
#sc = svd(A_train, S, lam, lam * A_train.T @ A_train, d)

print("racuna info")
bete, precision = [], []
k = 50
for beta in [1e-12, 1e-6, 1e-3, 1e-2, 1e-1, 0.5]:
    sc = tKatzC(A_train, S, lam, beta, 3) 
    prec, sens, spec= pss(A_train, A_test, sc.copy(), k)
    bete.append(beta)
    precision.append(prec)
    print(beta, prec*100, sens, spec)

fig, ax = plt.subplots()

ax.plot(bete, precision, marker='o')
ax.set_xscale('log')

ax.set(
    xlabel='beta',
    ylabel='avg precision',
    title='tKatz(C) - Orkut'
)
ax.grid(True, which="both", linestyle="--", alpha=0.6)
plt.show()