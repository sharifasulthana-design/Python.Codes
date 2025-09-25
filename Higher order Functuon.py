#map()
def squares(x):
    return x*x
numbers=[1,2,3,4,5]
squared=list(map(squares,numbers))
print(squared)
#Filter()
def is_even(x):
    return x%2==0
numbers=[1,2,3,4,6,12,5]
even_numbers=list(filter(is_even,numbers))
print(even_numbers)

#Reduce()
from functools import reduce
def add(x,y):
    return x+y
numbers=[1,2,3,4,5]
sum=reduce(add,numbers)
print(sum)