import numpy as np
#numpy - numeric python
#data type - nd array - n dimensional array

# np1 = np.array([0,1,2,3,4,5,6,7,8,9])
# print(np1)
# print(type(np1))
# print(np1.shape)
# print(np1.ndim)

# np2 = np.arange(10)
# print(np2)

# np3 = np.arange(1,10,2)
# print(np3)

# np4 = np.linspace(0,10,5)
# print(np4)

# np5 = np.zeros(10)
# print(np5)

#multidimensional array
np6 = np.zeros((2,10))  #2 rows and 10 columns
print(np6)

np7 = np.full((3,5),7)  #3 rows and 5 columns
print(np7)

np8 = np.eye(5)  #identity matrix
print(np8)

#convert list to np array
list1 = [1,2,3,4,5]
np9 = np.array(list1)
print(np9)
print(type(np9))
