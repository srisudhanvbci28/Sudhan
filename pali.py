a=int(input("enter the num:",))
temp=a
x=0
while(a!=0):
    digit=a%10
    x=x*10+digit
    a=a//10
if (temp==x):
    print("palindrome")
else:
    print("not palindrome")
