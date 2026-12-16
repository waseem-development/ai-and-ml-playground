import numpy as np

s = 5                  # scalar​

v = np.array([3, 2])    # vector​

print(v.shape)   # (2,)​
print(v.ndim)    # 1​
print(v[0], v[1])  # 3 2​

print(v + 1)     # [4 3]  (adds to each)​