#LIST
fruits=['apple','banana','mango']
print(fruits)

#Adding an Element
print("----Adding an Element----")
fruits.append('orange')
print(fruits)

#Removing an ELement
print("---Removing an Element---")
fruits.remove('banana')
print(fruits)

#Changing an Element
print("---Changing an ELement----")
fruits[1]='grapes'
print(fruits)

#Access Element from a list
print("---Access Element from a list---")
fruits=['apple','banana','mango','grapes','orange']
print(fruits[0])
print(fruits[-1])

#Sort the list
numbers=[5,2,9,1,7]
numbers.sort()
print(numbers)

#Check if an ELement Exist
fruits=['apple','banana','mango','grapes','orange']
if 'grapes' in fruits:
    print("Grapes is in the list")
else:
    print("Grapes is not in the list")
