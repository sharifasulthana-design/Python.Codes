#Slicing
fruits=('apple','banana','mango','grapes','orange')

#slice from index 1 to 3
print(fruits[1:3]) 

#slice from beginning upto in index 3
print(fruits[:3])

#Slice from index 2 to end
print(fruits[2:])

#Step Slicing
print(fruits[::2])

#Reverse Tuple
print(fruits[::-1])

#COUNT METHOD
numbers=(1,2,3,2,1,2)
count_2=numbers.count(2)
print(count_2)

#INDEX METHOD
fruits=('apple','banana','mango','grapes','orange')
index_apple=fruits.index('apple')
print(index_apple)