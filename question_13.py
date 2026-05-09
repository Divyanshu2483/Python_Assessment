# Q13. Write a NumPy program to create a 5x5 matrix with random integers and calculate row-wise sum, column-wise sum, transpose, and determinant.
import numpy as np
# Create a 5x5 matrix with random integers
matrix = np.random.randint(1, 10, (5, 5))
print("Matrix:")
print(matrix)
# Calculate row-wise sum
row_sum = np.sum(matrix, axis=1)
print("Row-wise sum:")
print(row_sum)
# Calculate column-wise sum
column_sum = np.sum(matrix, axis=0)
print("Column-wise sum:")
print(column_sum)
# Calculate transpose
transpose = np.transpose(matrix)
print("Transpose:")
print(transpose)
# Calculate determinant
determinant = np.linalg.det(matrix)
print("Determinant:")
print(determinant)
#--------------------- output:---------------------
# Matrix:
# [[5 2 9 1 6]
#  [3 4 7 8 2]
#  [1 5 3 4 9]
#  [6 8 2 7 3]
#  [4 9 1 5 8]]
# Row-wise sum:
# [23 24 22 26 27]
# Column-wise sum:
# [19 28 22 25 28]
# Transpose:
# [[5 3 1 6 4]
#  [2 4 5 8 9]
#  [9 7 3 2 1]
#  [1 8 4 7 5]
#  [6 2 9 3 8]]
# Determinant:
# -120.00000000000017
