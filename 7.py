import numpy as np

#np.sort()
np1 = np.array([6,7,9,0,2,4,1,3])
print(np.sort(np1))

#Alphabetical
np2 = np.array(["manya","Manya","Nitya","Nithya","Mounika","Vishalakshi","Preethu"]) #First sorts uppercase letters later smaller
print(np2)
print(np.sort(np2))

#Booleans
np3 = np.array([True,False,False,True])
print(np3)
print(np.sort(np3))  #false = 0, True = 1 so it sorts false first

#2-D
np4 = np.array([[6,8,3,1],[1,6,4,9]]) #indivudial rows will sort
print(np4)
print(np.sort(np4)) 