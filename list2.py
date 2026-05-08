def mullist(c):
    n=1
    for i in c:
        n=n*i
    print(n)
c=[]
for i in range(5):
    a=int(input())
    c.append(a)
print(c)
mullist(c)
