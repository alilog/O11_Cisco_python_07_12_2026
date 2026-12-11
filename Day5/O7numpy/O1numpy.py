'''
NumPy is a powerful library for numerical computing in Python.
It provides support for arrays, matrices, and a wide range of mathematical functions.

NumPy is widely used in scientific computing, data analysis, and machine learning due to its efficiency and ease of use.
It works on multi-dimensional arrays efficiently, providing fast operations and broadcasting capabilities.
'''
# pip install numpy

'''
selling points of numpy
1. Efficient multi-dimensional array operations
2. Broadcasting capabilities for arithmetic operations
3. Wide range of mathematical functions
4. Integration with other scientific libraries like SciPy and pandas
5. vectorization for efficient element-wise operations
'''

'''
numpy  vs list
numpy is faster than python list by several orders of magnitude for large arrays
numpy is completely built using C and Fortran, making it highly efficient for numerical computations.

'''

import numpy as np

# Creating a NumPy array
arr = np.array([1, 2, 3, 4, 5])
print("Array:", arr)

# Array operations
print("Array + 2:", arr + 2) # vectorized addition
print("Array * 2:", arr * 2)

# Multi-dimensional array
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrix:\n", matrix)

# Broadcasting example
print("Matrix + 10:\n", matrix + 10)
print("=" * 60)

# Element-wise mathematical functions
print("Square root of array:", np.sqrt(arr))
print("Exponential of array:", np.exp(arr))
print("=" * 60)

# matrix of 3 X 4
arr3 = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print("3x4 Matrix:\n", arr3)
# advanced indexing
print("Element at row 1, column 2:", arr3[1, 2])
print("First row:", arr3[0, :])
print("Last column:", arr3[:, -1])
# print("Submatrix (first 2 rows, last 2 columns):\n", arr3[:2, -2:])

print("=" * 60)
# matrix multiplcation
 # declare 2 matrix for multiplication
A = np.array([[1, 2], [3, 4], [5, 6]])
B = np.array([[7, 8, 9], [10, 11, 12]])
print("Matrix A:\n", A)
print("Matrix B:\n", B)
product = np.dot(A, B)
print("Matrix multiplication result:\n", product)
product2 = A @ B
print("Matrix multiplication result using @ operator:\n", product2)
print("=" * 60)
print("=" * 60)

# mtrix multiplication using einsum
product3 = np.einsum('ik,kj->ij', A, B)
print("Matrix multiplication result using einsum:\n", product3)
print("=" * 60)