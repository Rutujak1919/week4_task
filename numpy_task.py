import numpy as np

# 1) 1-D array of first 10 natural numbers
arr1 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(arr1)

# 2) 2-D array of dimension 2*3 shape
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2)

# 3) 3-D array of 2,2,3 shape
arr3 = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(arr3)

# 4) Convert 1-D array [1 2 3 4 5 6 7 8] into 2-D array
arr4 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
arr4_2d = arr4.reshape(2, 4)
print(arr4_2d)

# 5) Vectorization using two different 2-D arrays of 2,2 shape
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a + b)
print(a * b)

# 6) 5X2 integer array of range between 100 to 200 such that difference between each element is 10
arr6 = np.arange(100, 200, 10).reshape(5, 2)
print(arr6)

# 7) Sort following NumPy array
sampleArray = np.array([[34, 43, 73], [82, 22, 12], [53, 94, 66]])

# Case 1: Sort array by the second row
print(sampleArray[:, sampleArray[1, :].argsort()])

# Case 2: Sort the array by the second column
print(sampleArray[sampleArray[:, 1].argsort()])