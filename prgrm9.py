list = list(map(int,input("enter list elements :").split()))
n = int(input("enter the number:"))
new_list=[]
for x in list:
    if x!=n:
        new_list.append(x)
print("modified list:",new_list)