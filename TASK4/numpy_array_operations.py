'''
This program creates a NumPy array and performs
different mathematical operations.
'''

import numpy as np

# Create an array with 10 floating-point numbers
numbers = np.array([10.5, 20.2, 15.8, 40.6, 55.5,
                    30.1, 12.4, 28.7, 18.9, 45.3])

print("NumPy Array:")
print(numbers)

# Calculate the total sum
print("\nTotal Sum =", np.sum(numbers))

# Calculate the mean
print("Mean =", np.mean(numbers))

# Find the maximum value
print("Maximum Value =", np.max(numbers))

# Find the minimum value
print("Minimum Value =", np.min(numbers))