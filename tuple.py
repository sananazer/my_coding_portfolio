t = eval(input("enter a tuple:"))
even=()
odd=()
for i in t:
   if i%2==0:
      even=even+(i,)
   else:
      odd=odd+(i,)
print("Even tuple=",even)
print("Odd tuple=",odd)