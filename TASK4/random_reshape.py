'''
This program creates 16 random numbers,
sorts them and reshapes them into matrices.
'''

import numpy as np

# Generate 16 random integers
numbers = np.random.randint(1, 101, 16)

print("Original Array:")
print(numbers)

# Sort the array
numbers.sort()

print("\nSorted Array:")
print(numbers)

# Reshape into 4 x 4
matrix1 = numbers.reshape(4, 4)

print("\n4 x 4 Matrix")
print(matrix1)

# Reshape into 8 x 2
matrix2 = numbers.reshape(8, 2)

print("\n8 x 2 Matrix")
print(matrix2)