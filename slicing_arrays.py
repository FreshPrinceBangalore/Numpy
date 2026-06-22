import numpy as np 

array = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10, 11, 12],
                  [13, 14, 15, 16]])

array_1 = array[1:2:1]

array_2 = array[1:2]

array_3 = array[3:3:1]

print(array_1)

print(array_2)

print(array_3)
