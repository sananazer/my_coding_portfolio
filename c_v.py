import numpy as np
x=np.array([5,15,25,35,45,55,65,75])
f=np.array([5,10,20,40,30,20,10,5])
mean=np.sum(f*x)/np.sum(f)
variance=np.sum(f*(x-mean)**2)/np.sum(f)
sd=np.sqrt(variance)
cv=(sd/mean)*100
print("Mean =",mean)
print("Variance =",variance)
print("Standard deviation =",sd)
print("Coefficient of variation =",cv)