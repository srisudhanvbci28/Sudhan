import re
a=re.compile('\d+.\d+.\d+')
print(a.findall("today is 07.05.2024 and tomorrow is 08.05.2024"))
