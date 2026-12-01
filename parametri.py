import numpy as np
import random
random.seed(42)

from scipy.sparse import lil_array, csr_array, block_array
from scipy.sparse.linalg import svds

from obrada import matrice, statistika
from modeli import tKatzC, svd

def evaluate_validation(scores, A_t, A_val):
    Nu, Ng = A_t.shape
    sc = scores.toarray() if hasattr(scores, "toarray") else scores.copy()
    sc[A_t.nonzero()] = -np.inf

    # top 25 * Nu
    
    k_total = 25 * Nu

    flat_scores = sc.ravel()
    top_indices = np.argpartition(flat_scores, -k_total)[-k_total:]
    
    rows, cols = np.unravel_index(top_indices, sc.shape)
    hits = A_val[rows, cols].sum()
    return int(hits)
    '''
    #top 25 od svakog
    if hasattr(scores, "toarray"):
        sc = scores.toarray().astype(np.float64)
    else:
        sc = np.array(scores, dtype=np.float64, copy=True)
    hits = 0

    for i in range(Nu):
        row = sc[i]
        order = np.argsort(row)[::-1]
        top_cols = order[:25]
        top_cols = top_cols[row[top_cols] > 0]

        hits += int(A_val[i:i+1, top_cols].sum())   
    return int(hits)'''

def tune_tKatzC(A_t, S, A_val, k=3):
    best_hits = -1
    best_params = None

    for lam in [0.1 * a for a in range(1, 11)]:
        for beta in [1e-12, 1e-3, 1e-2, 0.1]:
            scores = tKatzC(A_t, S, lam=lam, beta=beta, k=k)
            hits = evaluate_validation(scores, A_t, A_val)
            print(f"tKatz(C) | lam={lam}, beta={beta} -> val hits: {hits}")

            if hits > best_hits:
                best_hits = hits
                best_params = (lam, beta)

    return best_params

def tune_svd(A_t, S, A_val, D="zero", d_values=(5, 10, 20, 30, 40, 50, 60, 70, 90, 100)):
    """
    D opcije:
      - "zero": D = =
      - "ATA":  D = A^T @ A
      - "lam_ATA": D = lam * (A^T @ A)
    """
    best_hits = -1
    best_params = None
    Nu, Ng = A_t.shape
    max_d = max(d_values)

    ATA = (A_t.T @ A_t) if D in ("ATA", "lam_ATA") else None

    for lam in [0.1 * a for a in range(0, 11)]:
        if D == "zero":
            D = None
        elif D == "ATA":
            D = ATA
        elif D == "lam_ATA":
            D = lam * ATA

        C = block_array([[lam * S, A_t], [A_t.T, D]], format="csr")
        
        # Compute largest max_d singular vectors once per lambda
        u, s, vT = svds(C, k=max_d)
        
        # Sort singular values in descending order
        order = np.argsort(s)[::-1]
        u, s, vT = u[:, order], s[order], vT[order, :]

        u1 = u[:Nu, :]
        vT1 = vT[:, Nu:Nu + Ng]

        for d in d_values:
            sc = (u1[:, :d] * s[:d]) @ vT1[:d, :]

            hits = evaluate_validation(sc, A_t, A_val)
            print(f"SVD({D}) | lam={lam}, d={d} -> val hits: {hits}")

            if hits > best_hits:
                best_hits = hits
                best_params = (lam, d)

    return best_params


website='flickr'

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

print(tune_svd(A_t, S, A_val))