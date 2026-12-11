f = open("numbers.txt","r")
numbers = map(int,f.read().split())
for n in numbers:
    if n>1:
       prime = True
       for i in range(2,n):
           if n%i==0:
              prime = False
              break
       if prime:
         print(n)
f.close()