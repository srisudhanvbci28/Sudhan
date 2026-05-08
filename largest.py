x=int(input("Enter the first value: "))
y=int(input("Enter the second value: "))
z=int(input("Enter the third value: "))
if(x>y)&(x>z):
    print(x," is largest")
elif(y>x)&(y>z):
    print(y,"is largest")
else:
    print(z," is largest")
