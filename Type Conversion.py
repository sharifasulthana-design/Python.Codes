#TYPE CONVERSION
#list to Tuple
print("List to Tuple")
my_list=[1,2,3,4]
my_tuple=tuple(my_list)
print(my_tuple)
print(type(my_tuple))

#Tuple to List
print('Tuple to List')
my_tuple=(5,6,7,8)
my_list=list(my_tuple)
print(my_list)
print(type(my_list))

#List To Set
print("List to Set")
my_list=[1,2,2,3,3,4]
my_set=set(my_list)
print(my_set)
print(type(my_set))

#Set to list
print("Set to list")
my_set={10,20,30}
my_list=list(my_set)
print(my_list)
print(type(my_list))

#Dictionary to List of keys
print("Dictionary to List of keys")
student={'name':'john','age':20,'grade':'A'}
keys_list=list(student.keys())
print(keys_list)

#Dictionary to List of Values
print("Dictionary to List of Values")
student={'name':'john','age':20,'grade':'A'}
values_list=list(student.values())
print(values_list)

#Dictionary to List of Items
print("Dictionary to List of Items")
student={'name':'john','age':20,'grade':'A'}
items_list=list(student.items())
print(items_list)
 