import numpy as np

array_1 = np.array(['A', 'B', 'C'])

array_2 = np.array([['A', 'B', 'C'], 
                    ['D', 'E', 'F'], 
                    ['G', 'H', 'J']])

array_3 =  np.array([[['A', 'B', 'C'] , ['D', 'E', 'F'], ['G', 'H', 'I']]
                     ,[['J', 'K', 'L'] , ['M', 'N', 'O'], ['P', 'Q', 'R']]
                     ,[['S', 'T', 'U'] , ['V', 'W', 'X'], ['Y', 'Z', 'AA']]])

print(array_1.ndim)

print(array_2.ndim)

print(array_3.ndim)

print(array_1.shape)

print(array_2.shape)

print(array_3.shape)

print(array_3[0][0][0])

# Multi dimentional indexing

print(array_3[2 , 1 , 2 ])

word = array_3[0 , 0 , 0] + array_3[2 , 0 , 0] + array_3[2 , 0 , 0]

word_1 = array_3[1 , 2 , 0] + array_3[0 , 1 , 1] + array_3[1 , 1 , 1] + array_3[0 , 2 , 2] + array_3[2 , 0 , 0]


print(word)

print(word_1)