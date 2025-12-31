from functools import reduce

lis = (8,10,11,15,20,24,34,21,43)
lis1 = ['new ', 'up']
upper = list(map(lambda n: len(n), lis1))
even = tuple(filter(lambda n: n%2==0, lis))
even = list(even)
print (even)
print (upper)