a=[]
for n in range(100,201):
    x=0
    temp=n
    while(n!=0):
        digit=n%10
        x=x*10+digit
        n=n//10
    if(temp==x):
        a.append(x)
print(a)

    
