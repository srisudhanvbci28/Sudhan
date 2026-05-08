a=[1,2,2,3,4,1,5,10,9,9]
n=len(a)
for i in range(n):
    if(a[i]%2==0):
        del a[i]
        n=n-1
print(a)
