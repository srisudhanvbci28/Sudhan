import re
m=re.match(r'(\w+)@(\w+).(\w+)','username@gmail.com')
p=m.group(1)
print(p)
