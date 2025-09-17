import numpy as np
#Iterating through numpy
#1-D
np1 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
for x in np1:
    print(x)


#2-D
np2 = np.array([[1,2,3,4,5,6],[7,8,9,10,11,12]])

for y in np2:
    print(y) #print rows
    for z in y:
        print(z)

# using np.nditer
for n in np.nditer(np2):
    print(n)
