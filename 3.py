import numpy as np

a = np.array([[6, 8], [10, 12]])
b = np.array([[2, 4], [5, 3]])

print("Transpose:\n", a.T)
print("Addition:\n", a + b)
print("Sum:", np.sum(a))
print("Multiplication:\n", a * b)
print("Maximum:", np.max(a))
print("Division:\n", a / b)
print("Mean:", np.mean(a))
print("Subtraction:\n", a - b)
print("Minimum:", np.min(a))
print("Matrix Multiplication:\n", a @ b)
print("Modulus:\n", a % b)
print("Square Root:\n", np.sqrt(a))
print("Power:\n", a ** b)
print("Floor Division:\n", a // b)