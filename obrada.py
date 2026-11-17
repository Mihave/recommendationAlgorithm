import numpy as np
import random
from scipy.sparse import lil_array

def statistika(A, S):
    Nu, Ng = A.shape[0], A.shape[1]
    sve = {'Nu': Nu, 'Ng': Ng, 'avg_groups_per_user': 0, 'avg_users_per_group': 0, 'avg_friends_per_user': 0}
    for i in range(Nu):
        sve['avg_friends_per_user'] += S[i].sum()
        sve['avg_groups_per_user'] += A[i].sum()
    sve['avg_friends_per_user'] /= Nu
    sve['avg_groups_per_user'] /= Nu
    A_t = A.T
    for j in range(Ng):
        sve['avg_users_per_group'] += A_t[j].sum()
    sve['avg_users_per_group'] /= Ng
    return sve    

def matrice(website, Nu, Ng):
    S = lil_array((Nu, Nu))
    A = lil_array((Nu, Ng))
    A_pravi = lil_array((Nu, Ng))
    A_test = lil_array((Nu, Ng))

    with open(f'data/links_{website}.txt', "r") as f:
        for line in f:
            prvi = int(line.split("\t")[0])
            drugi = int(line.split("\t")[1])
            
            S[prvi-1, drugi-1] = 1

    with open(f'data/groupmemberships_{website}.txt', "r") as f:
        for line in f:
            prvi = int(line.split("\t")[0])
            drugi = int(line.split("\t")[1])

            A_pravi[prvi-1, drugi-1] = 1

            if random.randint(1, 3) == 1:
                A_test[prvi-1, drugi-1] = 1
            else:
                A[prvi-1, drugi-1] = 1

    if website == "orkut":
        S = S.maximum(S.T) #u slucaju Orkuta prijateljstva nisu usmjerena, dok podaci jesu


    return S, A, A_pravi, A_test
