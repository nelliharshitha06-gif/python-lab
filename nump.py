
import numpy as np

a = np.array([[10,20,30],[40,50,60]])
b = np.array([[1,2,3],[4,5,6]])

print("Array A:\n", a)
print("Array B:\n", b)

print("Number of dimensions:", a.ndim)
print("Shape:", a.shape)
print("Size:", a.size)

print("Matrix:\n", np.matrix(a))

print("Addition:\n", a+b)

print("Subtraction:\n", a-b)

print("Multiplication:\n", a*b)

print("Division:\n", a/b)

