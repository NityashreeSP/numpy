#slicing array

import numpy as np

np1 = np.array([0,1,2,3,4,5,6,7,8,9])

print(np1[1:5]) #1 to 4 index

#something till end
print(np1[5:]) #5 to end

print(np1[:5]) #0 to 4 index

#negative index
print(np1[-3:-1]) #-3 to -2 index

#step size
print(np1[1:8:2]) #1 to 7 index with step size 2

print(np1[::2])

#slicing 2d array

np2 = np.array([[1,2,3,4,5],[6,7,8,9,10]])
#pull single item
print(np2[1,3])  #9
print(np2[0,4])  #5

print(np2[0:1, 1:3])
print(np2[:, 1:3])  #all rows, 1 to 2 index
print(np2[1:, 1:3])  #1 row, 1 to 2 index
