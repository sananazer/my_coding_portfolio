import math
lam=3.4
x=6
probability=math.exp(-lam)*lam**x/math.factorial(x)
print("poisson probability=",probability)