import numpy as np
a1 = np.arange(12).reshape(3,4)
a2 = np.arange(12, 24).reshape(3,4)

# Mathematical Operations
print(a1)
print(a2)

# Addition
print(a1+a2)

# Subtraction
print(a1-a2)

# Multiplication
print(a1*a2)

# Division
print(a1/a2)


# Statistical Functions
a3 = np.random.random((3,3))
a3 = np.round(a3*100)

print(a3)

# Mean
print("Mean : ", np.mean(a3))

# Median
print("Median : " ,np.median(a3))

# Minimum
print("Minimum : " ,np.min(a3))

# Maximum
print("Maximum : ", np.max(a3))

# Standard Deviation
print("Standard Deviation : " ,np.std(a3))

# Sum
print("Sum : " ,np.sum(a3))