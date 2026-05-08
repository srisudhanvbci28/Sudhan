list1=int(input("enter the no:"))
a=[]
for i in range(list1):
    v=int(input())
    a.append(v)
a.sort()
print("the second smallest no is:",a[1])
