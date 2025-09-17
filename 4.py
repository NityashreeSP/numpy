import numpy as np

#copy vs view
np1 = np.array([1,2,3,4,5,6,7,8,9,10])

#create a view
# np2 = np1.view()

# print(f'Original NP1 {np1}')
# print(f'Original Np2 {np2}')

# np1[0] = 41

# print(f'Original NP1 {np1}')
# print(f'Original Np2 {np2}')  

#create a copy
np2 = np1.copy()

print(f'Original NP1 {np1}')
print(f'Original Np2 {np2}')

np1[0] = 41

print(f'Original NP1 {np1}')
print(f'Original Np2 {np2}')  

#view 
#if we change or alter original array, duplicate array also alters and viceversa

#copy
#changes in both array independent on each other 