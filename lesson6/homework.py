import numpy as np

array = np.arange(1, 17, 1)

array = np.reshape(array, (4,4))

print(array)

final = np.where(array % 2 == 1, 1, 0)

print(final)