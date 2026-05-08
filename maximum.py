def maxfunc(a,b,c):
    if(a>b)and(a>c):
        print ("a is maximum")
    elif(b>c)and(b>a):
         print("b is maximum")
    else:
         print("c is ,maximum")
x=int(input("enter a number1:"))
y=int(input("enter a number2:"))
z=int(input("enter a number3:"))
maxfunc(x,y,z)
