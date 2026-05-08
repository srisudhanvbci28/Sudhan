import collections
dict1={'22bci100':'riki'}
dict2={'22bci101':'vedha'}
chain=collections.ChainMap(dict1,dict2)
print("all the chaimap contents are:")
print(chain.maps)
