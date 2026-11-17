import numpy as np
from scipy.sparse import block_array, csr_array
from scipy.sparse.linalg import svds


def tKatzC(A, S, lam, beta, k):
    Nu, Ng = A.shape[0], A.shape[1]
    C = beta * block_array([[lam*S, A], [A.T, None]])

    r = beta * C.copy()
    n = C.copy()
    for i in range(2, k+1):
        n = n @ C
        r += beta**i * n
    return r[0:Nu, Nu:Nu+Ng]

def svd(A, S, lam, D, k):
    Nu, Ng = A.shape[0], A.shape[1]
    C = block_array([[lam*S, A], [A.T, D]])

    u, s, vT = svds(C, k)

    sc = u @ np.diag(s) @ vT

    sc = csr_array(sc)
    return sc[0:Nu, Nu:Nu+Ng]