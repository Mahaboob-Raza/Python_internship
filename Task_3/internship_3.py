import numpy as np

# Function to get matrix input from user
def input_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter elements of {name}:")
    matrix = []
    for i in range(rows):
        row = list(map(float, input().split()))
        matrix.append(row)
    return np.array(matrix)

# Get matrices from user
print("Matrix Operations Tool")
A = input_matrix("Matrix A")
B = input_matrix("Matrix B")

print("\nMatrix A:\n", A)
print("Matrix B:\n", B)

# Addition
if A.shape == B.shape:
    print("\nAddition:\n", A + B)
else:
    print("\nAddition: Not possible (different dimensions)")

# Subtraction
if A.shape == B.shape:
    print("\nSubtraction:\n", A - B)
else:
    print("\nSubtraction: Not possible (different dimensions)")

# Multiplication
if A.shape[1] == B.shape[0]:
    print("\nMultiplication:\n", np.dot(A, B))
else:
    print("\nMultiplication: Not possible (columns of A != rows of B)")

# Transpose
print("\nTranspose of Matrix A:\n", A.T)
print("Transpose of Matrix B:\n", B.T)

# Determinant
if A.shape[0] == A.shape[1]:
    print("\nDeterminant of Matrix A:", np.linalg.det(A))
else:
    print("\nDeterminant of Matrix A: Not possible (not square)")

if B.shape[0] == B.shape[1]:
    print("Determinant of Matrix B:", np.linalg.det(B))
else:
    print("Determinant of Matrix B: Not possible (not square)")