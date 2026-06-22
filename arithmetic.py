import numpy as np

# Scalar arithmetic

array = np.array([1 , 2 , 3 , 4])

# print(array + 1)

# print(array - 2)

# print(array * 3)

# print(array / 2)

# print(array % 2)

#vectorized math functions

# print(np.sqrt(array))

# print(np.var(array))

# print(np.round(array))

# Exercise

# radii = np.array([2 , 4 , 6])

# print(np.pi * radii ** 2 )

#Element wise functions

# array1 = np.array([ 1 , 2 , 3])

# array2 = np.array([4 , 5 , 6])

# print(array1 + array2)

# print(array2 - array1)

# print(array1 * array2)

# print(array1 % array2)

# Comparison Operators

scores = np.array([ 91 , 55 , 100 , 73, 82, 64])

print(scores == 100)
print(scores <= 50)

#Using conditional statements

scores [scores < 60] = 0

print(scores)