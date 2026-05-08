import collections
a=[1,2,3,4,5,5,8,8,4,9,3,2]
b=[]
for i in a:
    if (i%2==0):
        b.append(i)
print(b)
print(collections.Counter(b))
    
