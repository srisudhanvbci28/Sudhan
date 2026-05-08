a=int(input("Enter mark 1: "))
b=int(input("Enter mark 2: "))
c=int(input("Enter mark 3: "))
d=a+b+c
e=d/3
print("average=",e)
if(e>90):
    print("Grade: O")
elif(e<91)&(e>80):
    print("Grade: A+")
elif(e<81)&(e>70):
    print("Grade: A")
elif(e<71)&(e>60):
    print("Grade: B+")
elif(e<61)&(e>50):
    print("Grade: B")
elif(e<51)&(e>44):
    print("Grade: C")
else:
    print("Grade: Fail")
