import re
p=re.compile('\s')
a=p.findall("have a nice day")
print(len(a))
