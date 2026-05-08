a=str(input("enter a string:"))
r=reversed(a)
if list(a)==list(r):
    print("palindrome")
else:
    print("not a palindrome")
