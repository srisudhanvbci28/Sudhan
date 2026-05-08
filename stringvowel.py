string=str(input("enter the string"))
for i in range(len(string)):
    if(string[i] in 'aeiou'):
        string = string.replace(string[i],string[i].upper())
print(string)


string=str(input("enter the string"))
words=string.split(" ")
words.sort()
for i in words:
    print(i)
