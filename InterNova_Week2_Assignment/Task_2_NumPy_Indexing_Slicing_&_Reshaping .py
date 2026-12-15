# Access specific elements using indexing.
import numpy as np
a1 = np.arange(10)

print(a1)
#last item -> Positive indexing
print(a1[-1])
#first item -> Negative indexing
print(a1[0])

# Extract a portion of the array using slicing.
print(a1)
# Slicing with 1D array
print(a1[2:5])
# Alternate slicing
print(a1[2:9:2])

# Create a two-dimensional array.
a2 = np.arange(12).reshape(3,4)
print(a2)

# Access specific rows and columns.
print(a2[0,:])
print(a2[:,2])
print(a2[1:,1:3])

#Reshape an array into different dimensions.
a3 = a2.reshape(4,3)

#Display the original and reshaped arrays.
print("original ->",a2)
print("reshape ->",a3)