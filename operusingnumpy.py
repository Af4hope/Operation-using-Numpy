import numpy as np

# Numpy Array
arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))

# Access Array Elements
arr1 = np.array([1, 2, 3, 4])
print(arr1[0])

# Checking Data types in Python
arr2 = np.array([1, 2, 3, 4])
print(arr2.dtype)

# Creating arrays with a defined data type
arr3 = np.array([1, 2, 3, 4], dtype='S')
print(arr3)
print(arr3.dtype)

# Numpy Array Shape
arr4 = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(arr4.shape)

# Reshaping Arrays
arr5 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
newarr = arr5.reshape(4, 3)
print(newarr)

# Numpy Array Iterating
arr6 = np.array([1, 2, 3])
for x in arr6:
    print(x)

# Numpy Array Joining
arr7 = np.array([1, 2, 3])
arr8 = np.array([4, 5, 6])
arr9 = np.concatenate((arr7, arr8))
print(arr9)

# Searching Arrays
arr10 = np.array([1, 2, 3, 4, 5, 4, 4])
x = np.where(arr10 == 4)
print(x)

# Generate Random Number
from numpy import random
x = random.randint(100)
print(x)

# Numpy : Arithmetic Operations
a = np.arange(9, dtype=float).reshape(3, 3)
print('First array:')
print(a)
print('\n')

b = np.array([10, 10, 10])
print('Second array:')
print(b)
print('\n')

print('Add the two arrays:')
print(np.add(a, b))
print('\n')

print('Subtract the two arrays:')
print(np.subtract(a, b))
print('\n')

print('Multiply the two arrays:')
print(np.multiply(a, b))
print('\n')

print('Divide the two arrays:')
print(np.divide(a, b))
print('\n')
