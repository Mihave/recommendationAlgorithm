import numpy as np
#n preporuka
#precision - broj tocnih pogadanja / n
#sensitivity - omjer tocno pogodenih i broja ukupnih pozitivnih (u test podacima)
#specificity - 1-(n-broj_tocnih)/uk broj negativnih afilijacija za korisnika


def pss(A, A_test, sc, k):
    Nu, Ng = A.shape[0], A.shape[1]

    avg_precision=0
    avg_sensitivity=0
    avg_specificity=0

    for i in range(Nu):
        for j in A[i:i+1:].indices:
            sc[i, j] = 0

        row = sc[i:i+1:]
        order = np.argsort(row.data)[::-1]
        if len(order) < k:
            keys = [row.indices[order[j]] for j in range(len(order))]
        else:
            keys = [row.indices[order[j]] for j in range(k)]
        #vrijednosti se dobe s sc[i, keys[j]]

        specificity = 1-(k - A_test[i, keys].nnz)/(Ng-A_test[i:i+1:].nnz)

        if (A_test[i:i+1:].nnz > 0):
            sensitivity = A_test[i, keys].nnz / A_test[i:i+1:].nnz
        else:
            sensitivity = 0

        precision = A_test[i, keys].nnz / k
        avg_precision+=precision
        avg_sensitivity += sensitivity
        avg_specificity += specificity

    avg_precision /= Nu
    avg_sensitivity /= Nu
    avg_specificity /= Nu
    return avg_precision, avg_sensitivity, avg_specificity    
