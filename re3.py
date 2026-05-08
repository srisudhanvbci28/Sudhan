import re
string=input("enter the string")
a=re.compile("\d")
b=a.findall(string)
print(b)
print(len(b))
