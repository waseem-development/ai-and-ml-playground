import numpy as np

M = np.array([[1, 2],

              [2, 4]])

print(np.linalg.matrix_rank(M))  # 1​

# rank 1 < 2  → dependent​

I = np.eye(2)

print(np.linalg.matrix_rank(I))  # 2​

# rank 2  → independent​