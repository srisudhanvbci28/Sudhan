a=[1,2,3,4,5,6,7,8,9]
b=[1,2,3,4,5]
c=[]
for i in range(len(a)):
    if a[i] in b:
        c.append(a[i])
if c==b:
    print("b is a subset of a")
else:
    print("b is not a subset of a")
