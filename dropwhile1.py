import itertools  
li = [2, 4, 5, 7, 8, 9]   
print ("The values after condition returns false : ", end ="")   
print (list(itertools.takewhile(lambda x : x % 2 == 0, li))) 
