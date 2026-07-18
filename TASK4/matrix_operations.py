'''
This program performs matrix addition,
subtraction and multiplication.
'''

import numpy as np

try:

    print("Enter values for Matrix 1")

    matrix1 = []

    for i in range(2):
        row = list(map(int, input().split()))
        matrix1.append(row)

    print("Enter values for Matrix 2")

    matrix2 = []

    for i in range(2):
        row = list(map(int, input().split()))
        matrix2.append(row)

    matrix1 = np.array(matrix1)
    matrix2 = np.array(matrix2)

    if matrix1.shape != matrix2.shape:
        raise ValueError("Matrix sizes are not the same.")

    print("\nAddition")
    print(matrix1 + matrix2)

    print("\nSubtraction")
    print(matrix1 - matrix2)

    print("\nMultiplication")
    print(np.dot(matrix1, matrix2))

except ValueError as error:
    print(error)