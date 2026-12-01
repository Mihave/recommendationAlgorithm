import numpy as np
import random
from scipy.sparse import lil_array, coo_array, csr_array
from collections import defaultdict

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

def matrice(website, Nu, Ng, seed=42):
    random.seed(seed)
    S = lil_array((Nu, Nu))
    A_pravi = lil_array((Nu, Ng))
    A_train = lil_array((Nu, Ng))      # A_val + A_t
    A_test = lil_array((Nu, Ng))       # 30% svih
    A_t = lil_array((Nu, Ng))          # 70% A_train
    A_val = lil_array((Nu, Ng))        # 30% A_train

    with open(f'data/final_links_{website}.txt', "r") as f:
        for line in f:
            prvi = int(line.split(" ")[0])
            drugi = int(line.split(" ")[1])
            S[prvi-1, drugi-1] = 1
    S = S.maximum(S.T)

    user_groups = defaultdict(list)

    with open(f'data/final_groupmemberships_{website}.txt', "r") as f:
        for line in f:
            prvi = int(line.split(" ")[0])
            drugi = int(line.split(" ")[1])
            user_groups[prvi-1].append(drugi-1)
            A_pravi[prvi-1, drugi-1] = 1

    for u, grupe in user_groups.items():
        random.shuffle(grupe)

        n_test = round(0.3 * len(grupe))
        test_g = grupe[:n_test]
        train_g = grupe[n_test:]

        for g in test_g:
            A_test[u, g] = 1
        for g in train_g:
            A_train[u, g] = 1

        n_val = round(0.3 * len(train_g))
        val_g = train_g[:n_val]
        tr_g = train_g[n_val:]

        for g in val_g:
            A_val[u, g] = 1.0
        for g in tr_g:
            A_t[u, g] = 1.0

    return S.tocsr(), A_pravi.tocsr(), A_test.tocsr(), A_train.tocsr(), A_val.tocsr(), A_t.tocsr()
