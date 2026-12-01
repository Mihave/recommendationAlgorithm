import numpy as np
from scipy.sparse import block_array, csr_array
from scipy.sparse.linalg import svds


def tKatzC(A, S, lam, beta, k):
    Nu, Ng = A.shape[0], A.shape[1]
    C = block_array([[lam*S, A], [A.T, None]], format="csr")

    r = beta * C.copy()
    n = C.copy()
    for i in range(2, k+1):
        n = n @ C
        r += beta**i * n
    return r[0:Nu, Nu:Nu+Ng]

def svd(A, S, lam, D, k):
    Nu, Ng = A.shape[0], A.shape[1]
    C = block_array([[lam*S, A], [A.T, D]], format="csr")

    # S = Nu x Nu, A = Nu x Ng
    #zelimo na kraju samo gornji desni kut blok matrice
    # uzmemo gornjih Nu redaka od U i desnih Ng stupaca od vT da ne racunamo cijelu (Nu + Ng) x (Nu x Ng) matricu

    u, s, vT = svds(C, k)

    u1 = u[:Nu, :]
    vT1 = vT[:, Nu: Nu+Ng]

    sc = u1 @ np.diag(s) @ vT1

    return csr_array(sc)