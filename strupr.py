string=str(input("enter the string"))
for i in range(len(string)):
    if(string[i].isspace()):
        string = string.replace(string[i+1],string[i+1].upper())
print(string)
