# mports NumPy.
import numpy as np

# Creates a NumPy array containing at least 10 numbers.
a = np.arange(10)

# Displays the array.
print(a)

# Displays the array's shape, size, and data type.
print(a.shape)
print(a.size)
print(a.dtype)

# Creates a one-dimensional and two-dimensional array.
a1 = np.arange(12).reshape(3,4)
a2 = np.arange(12, 24).reshape(3,4)
print(a1)
print(a2)