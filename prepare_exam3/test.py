import numpy as np
from scipy.linalg import svd

# Define the matrix A
A = np.array([[1, 1, 0],
              [-1, -1, -1],
              [1, 1, -1]])

# Perform SVD
U, Sigma, Vt = svd(A)

print("U =", U)
print("Sigma =", Sigma)
print("Vt =", Vt)
