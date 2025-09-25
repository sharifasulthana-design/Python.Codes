#ARRAYS
#Creating the integer Array
import array
number=array.array('i',[1,2,3,4,5])
print(number)

#Creating the float Array
import array
float=array.array('f',[1.1,2.2,3.3])
print(float)

#OPERATIONS ON ARRAY
#Accessing ELements(Indexing)
import array
num=array.array('i',[10,20,30,40])
print(num[0])
print(num[-2])
print(num[1])
print(num[-1])

#Slicing Array
import array
num=array.array('i',[10,20,30,40,50])
print(num[1:4])
print(num[::-1])
print(num[:3])
print(num[2:])

#Adding Elements
import array
num=array.array('i',[10,20,30,40])
num.append(45)
num.append(50)
print(num)

# adding two arrays
import array
a=array.array('i',[1,2,3])
b=array.array('i',[4,5,6])
result = array.array('i',[a[i] + b[i] for i  in range(len(a))])
print(result)