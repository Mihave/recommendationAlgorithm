import matplotlib.pyplot as plt
import numpy as np
import random
random.seed(42)

from scipy import sparse, linalg, stats
from scipy.sparse.linalg import svds



a = np.array([1, 2, 3])
b = np.array([0.15, 0.2, 0.3])

fig, ax = plt.subplots()
ax.plot(a, b)
ax.grid()
plt.show()