from itertools import count
sequence = count(start=9, step=1)
while(next(sequence) <= 20):
    print(next(sequence))
