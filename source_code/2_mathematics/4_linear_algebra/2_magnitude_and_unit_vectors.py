import numpy as np

v = np.array([3, 4])
mag = np.linalg.norm(v)
print(mag)        # 5.0​

u = v / mag
print(u)          # [0.6 0.8]​
print(np.linalg.norm(u))  # 1.0​