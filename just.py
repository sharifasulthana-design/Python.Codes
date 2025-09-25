#Asssigning Grades
Marks = int(input("Enter The Marks:"))
if Marks > 90:
    grade="A"
elif Marks>80:
    grade="B"
elif Marks>70:
    grade="C"
elif Marks>60:
    grade="D"
else:
    grade="F"
print(f"A Marks of {Marks} gets a grade of {grade} ") #f= formatting string
print(f"A Marks of " + str(Marks) + " gets a grade of "+ grade + ".\n") 
#We can use any one of the print statement to get the output

#While Loop
#Example 1
counter=1
while counter <=5:
    print(f"Counter is: {counter}")
    counter+=1
print("Loop Finished")

#Example 2
number = 2
while number <=20:
    print(f"Number is:{number}")
    number+=2
    if number==18:
        break
print("Loop Finished")

   #PASS
for i in range(1,4):
    if i==2:
        pass
    print("Number:",i)

#IF Statement
for i in range(1,5):
    if i%2==0:
        pass
    print("Number:",i)
    
num1=int(input("Enter The Value of a:"))
num2=int(input("Enter the Value of b:"))
def mul_numbers(a,b):
    return num1*num2
print(f"The product of {num1} & {num2} is", num1*num2)
mul_numbers(num1,num2)

#Sum of First 5 Natural Numbers
sum=0     
for i in range(1,6):
     sum+=i
     print("THE SUM OF NUMBERS:",sum)
     
#Reverse Countdown   
print("Countdown")  
for i in range(5,0,-1):
     print(i)
     
#Square of the Numbers
print("Squares")     
for i in range(1,6):
     a=i*i
     print(a)
     
#EVEN AND POSITIVE     
num=int(input("Enter the Value:"))
if num%2==0 and num>=0: # if (num%2==0) & (num>=0)
     print("THE NUMBER IS EVEN")
     
else:
     print("THE NUMBER IS NOT EVEN")
     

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
 
 
 #TUPLE    
colour=('red', 'blue','orange','green','pink')
print(colour)

#Access to ELement
colour=('red', 'blue','orange','green','pink')
print(colour[0])
print(colour[-1])

#Tuple Indexing
colour=('red', 'blue','orange','green','pink')
print(colour[0])
print(colour[2])
print(colour[-1])
print(colour[-2])

a=int(input("Enter the Value:"))
def fact(num): 
    num=0
    for i in range(1,a+1):
        num+=i
    print(f"The sum:",(num))
fact(a)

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

#Sum of +ve Integers
print("-----Sum of +ve Integers-----")
number1 = int(input("Enter the Number 1:"))
number2 = int(input("Enter the Number 2:"))
print("Sum : ",number1+number2)

#Electricity Bill
print("----Electricity Bill-----")
units=int(input("Enter the Units:"))
if units >=1 and units <=100:
    print("Electricity Bill = ", units*5)
elif units >=101 and units <=200:
    print("Electricity Bill = ", units*7)
else:
    print("Electricity Bill =", units*10)
    
#PRIME NUMBER(Method-1 )
num=int(input("Enter the Value:"))
count=0
for i in range(1,num+1):
    if num%i==0:
        count+=1
if count==2:
    if num>15:
        print("The Given Number Is A PRIME NUMBER")
else:
    print("The Given Number Is Not A PRIME NUMBER")
    
    
#PRIME NUMBER(Method-2)
number=int(input("Enter the Value:"))
if number%2 !=0 or number==2:
    if number%number==0:
        if number%3 !=0 or number==3:
            if number>15:
                print("The Given Number Is A PRIME NUMBER")
            else:
                print("The Given Number Is Not A PRIME NUMBER")
        else:
            print("The Given Number Is Not A PRIME NUMBER")
    else:
        print("The Given Number Is Not A PRIME NUMBER")
else:
    print("The Given Number Is Not A PRIME NUMBER")
    
# FIRSt 10 PRIME NUMBERS
for i in range(2,30):
    if i%2 !=0 or i==2:
        if i%i==0:
            if i%3 !=0 or i==3:
                print(i)

#PRIME NUMBERS BETWEEN 100 and 500
#Print statements
print("Sharifa Sulthana")
Name="Sharifa Sulthana"
print("My name is" +Name )
# DATA TYPES
#int Data Types
a=int(input("Enter a:"))
b=int(input("Enter b:"))
print("a+b =",a+b)
print("a-b =",a-b)
print("a*b =",a*b)
print("a/b =",a/b)
# float Data Types
a=float(input("Enter a:"))
b=float(input("Enter b:"))
print("a+b =",a+b)
print("a-b =",a-b)
print("a*b =",a*b)
print("a/b =",a/b)
#String data Types
#concetation
first_name=input("Enter first name:")
last_name=input("Enter last name:")
print("Full name:",first_name +""+last_name)
#length
print("length of the name:", len(first_name))
#Conversion
print("Upper case:",first_name.upper())
print("Lower Case:",last_name.lower())
#Swap 
print("Swap:", first_name.swapcase())
#Conditions
 
 #OPERATORS : The special symbols in python that perform operations on values or variables 
# Arithmetic operator
#ADDITION
num1=int(input("Enter First Integer:"))
num2=int(input("Enter Second Integer:"))

# BREAK
for i in range(1,10):
    if i ==5:
        print("breaking the loop at number 5")  
        break
    print("number:",i)
    
# first even number
count = 0
for i in range(1,100):
    if i%2==0:
        print(f"the first even number is {i}" )
        break
    print("Number:",i)

# first even number in list
my_list=[4,5,6,3,2,6,9,7,5,4,]
for i in my_list: 
    if i%2==0:
        print(f"Found! {i} is the first even number" )
        break
    print("Number:",i) 
else:
    print("there is no even number in given")

# user input simulation
while True:
    user_name = input("Enter the Name::")
    if user_name=="Sharifa":
        print("Exiring the loop.....")
        break
    else:
        print("Entered:",user_name)
#Number
while True:
    number = int(input("Enter the number:"))
    if number ==3:
        print(f"Found the Desired Number {number}")
        break
    print("Entered:",number)     
        
#Continue
for i in range(1,6):
    if i==3:
        print("Skiping the number 3")
        continue
    print(i)
    
#Skipping the -ve numbers
num=[1,-3,4,6,-7]
for i in num:
    if i<0:
        print(f"Skipping the {i}")
        continue
    print(i)   
    
#Skipping the multiples of 3(Using the list)
num=[2,5,3,15,10,9,6]
for i in num:
    if i%3==0:
        print(f"skipping {i} is the multiple of 3")
        continue
    print(i)
    
#skipping the multiple of 3
for i in range(1,10):
    if i%3==0:
        print(f"skipping {i} is the multiple of 3")
        continue
    print(i)
    
#PASS
for i in range(1,5):
    if i==2:
        pass
    print("number",i)
     
#pass in IF Statement
for i in range(1,20):
    if i%2==0:
        pass
    print("number:",i)
    
#Simple Login System
user_name=input("Enter Username:")
password=input("Enter Password:")
if user_name=="Sharifa" and password=="password":
     print("Access Granted! Login Successful")
elif user_name=="Sharifa" and password!="password":
    print("Incorrect Password")
else:
     print("Incorrect username and Password ! Try Again")    
    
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

#FUNCTIONS
#Syntax
def function_name():
    print("Hello World!")
function_name()
    
#Examples
def greet ():
    print("Welcome to The Python Functions!")
greet()

#Passing Parameters and Arguments
def greet_user(name):
    print("Hello",name)
greet_user("Hero")
greet_user("Vaishnavi")

#Functions Arguments Types
#Positional Arguments
def add(a,b):
    print("Sum is:",a+b)
add(5,10)

def sub(a,b,c):
    print(f"Difference of two numbers: first {a-b} second {b-c} third {c-a}")
sub(10,15,20)

#Keyword Arguments
def introduce(name,age):
    print(f"My name is {name} and I am {age} years old.")
introduce(age=29,name="Hero")
introduce(age=18,name="Sharifa Sulthana")

#Default Argument
def greet (name = "Guest"):
    print("Hello",name)
greet()
greet("Ram")

#Scope of Variables
x=100 #Global variable
def func():
    y=50 #Local Varaible
    print(f"Inside the Function x={x}")
    print(f"Inside the Function y={y}")
func()
print(f"Outside the Function x={x}") 

#Multiplication
def mul_numbers():
    num1=int(input("Enter The Value of a:"))
    num2=int(input("Enter the Value of b:"))
    print(num1*num2)
mul_numbers()

#Even or Odd
def even_odd():
    num=int(input("Enter the value:"))
    if num%2==0:
        print(f"{num} is Even Number")
    else:
        print(f"{num} is Odd Number")
even_odd()

#Factorial
def fact():
    a=int(input("Enter the Value:"))
    num=1
    for i in range(1,a+1):
        num*=i
    print(f"The Factorial of {i} is {num} ")
fact()

#Largest
def largest_of_3():
    a=int(input("Enter the Value of a:"))
    b=int(input("Enter the Value of b:"))
    c=int(input("Enter the Value of c:"))
    if a>b and a>c:
        print(f"{a} is Greater than {b},{c}")
    elif b>a and b>c:
        print(f"{b} is Greater than {a},{c}")
    elif c>a and c>b:
        print(f"{c} is Greater than {a},{b}")   
    else:
        print("Can't Find Out")
largest_of_3()

#Reverse String
def reverse_string():
    s=input("Enter the String:")
    rev_s=s[::-1]
    print("Reversed String:",rev_s)
reverse_string()

#Number of Vowels
def vowels():
    word=input("Enter the Word:")
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count+=1
    print(f"The word {word} has {count} vowels in it ")
vowels()

print("Method-2")
#Multiplication
num1=int(input("Enter The Value of a:")) 
num2=int(input("Enter the Value of b:"))
def mul_numbers(a,b):
    return num1*num2
print(f"The product of {num1} & {num2} is", num1*num2)
mul_numbers(num1,num2)

#Factorial
a=int(input("Enter the Value:"))
def fact(num): 
    num=1
    for i in range(1,a+1):
        num*=i
    print(f"The Factorial of {i} is",(num))
fact(a)

#Reverse String
s=input("Enter the String:")
def reverse_string(rev_s):
    rev_s=s[::-1]
    print("Reversed String:",rev_s)
reverse_string(s)

#Largest
n1=int(input("Enter the Value of a:"))
n2=int(input("Enter the Value of b:"))
n3=int(input("Enter the Value of c:"))
def largest_of_3(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>a and b>c:
        return b
    elif c>a and c>b:
        return c
    else:
        print("Can't Find Out")
print(f"The largest number between {n1},{n2},{n3} is ",largest_of_3(n1,n2,n3))
largest_of_3(n1,n2,n3)  

#Number of Vowels
word=input("Enter the Word:")
def vowels(vowels):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count+=1
    return count        
print("The Number of vowels in the word are ", vowels(word))
vowels(word)

#FOR LOOP
#Range (stop)
for i in range (8):
    print(i)
    
for i in range (4):
    print(i)
    
#Range(start , stop)
for i in range(9,25):
    print(i)
    
for i in range(5,8):
    print(i)
    
#Range(start,stop,step)
for i in range(2,30,2):
    print(i)  
    
for i in range(2,11,2):
    print(i)  
    
#Multiplication Table
num=7
print(f"---- Multiplication Table for {num} ----")
for i in range(1,11): #from 1 to 10
    print(f"{num} x {i} = {num*i}")
    
num=9
print(f"---- Multiplication Table for {num} ----")
for i in range(1,11): #from 1 to 10
    print(f"{num} x {i} = {num*i}")
    
a=[10,12,16,19,44,55,23,45]
b=0
for i in range(len(a)):
    if a[i]>b:
        b=a[i]
        print(b)   

#Finding the number is Even or Odd 
num=int(input("Enter the value:"))
#Case 1
if num%2 == 0:
    print("Even")
else:
    print("Odd")
#Case 2
#if num%2 == 1:
#    print("Odd")
#else:
#   print("Even")

#Even Numbers
#Case 1
print("-----Even Numbers----")
for i in range(2,20,2):
    print(i)
    
    
#Case 2
print("EVEN NUMBERS")
N= int(input("Enter the value:"))
for i in range(1,N+1):
    if i%2 == 0:
        print(i, end=" ")


# Examples for String data types

#Concatenation of Two strings
first_name =input("Enter First Name:")
last_name= input("Enter Last Name:")
print("Full Name:",first_name+" "+ last_name )

#String Slicing


#String Repetation
Repeated_word= first_name*3
print("Repeated word:", first_name)

#String Length
print("length of string:",len(first_name))

#string Conversion
print("String to Upper Case:",first_name.upper())
print("String to Lower case:",last_name.lower())

#Swap Case
print("String Swap Case:", last_name.swapcase())

#IF statement
score=90
if score>85:
    print("Excellent!")
    
#IF - ELSE Stamenet
score=90
if score>85:
    print("Excellent!")
else:
    print("Try again")
    
# IF- ELIF - ELSE Statement
Marks = 90
if Marks > 90:
    grade="A"
elif Marks>80:
    grade="B"
elif Marks>70:
    grade="C"
elif Marks>60:
    grade="D"
else:
    grade="F"
print(f"A Marks of {Marks} gets a grade of {grade} ")

# Voting Eligibilty
Age=int(input("Enter the Age:"))
if Age>=18:
    print(f"Age of {Age} is Eligible to vote.")
else:
    print(f"Age of {Age} is Not Eligible to vote.")
    
#Countdown
print("---------Countdown--------")
for i in range (1,10):
    print(i)
    
    #Conditional Statements in Python

#IF Statement
score=95
if score>85:
    print("The IF Statement ")
    print("Excellent")

#IF-ELSE Statements
Age=17
if Age>18:
    print("The IF Statement")
    print("Your Eligible to vote")
else:
    print("The ELSE Statement")
    print("Your not eligible to vote")
    
#IF-ELIF-ELSE Staements(Else if Ladder or Chained Conditional)
score=78
if score>90:   
    grade="A"
elif score>80:
    grade="B"
elif score>70:
    grade="C"
elif score>60:
    grade="D"
else:
    grade="F"
    
print("The IF-ELIF-ELSE Statement")
print(f"A Score of {score} gets a grade of {grade}.") #f- string or formatted string
print(f"A Score of "+str(score)+" gets a grade of "+grade+".\n")

#Nested IF-ELSE Satement
#First
num=78
if num> 0:
    if num>25:
        if num>50:
            if num>75:
                print("The Nested IF-ELSE Statements")
                print(f"{num} is greater than 75.\n")
else:
    print("The Nested IF-ELSE Statements")
    print(f"{num} is not greater than 75.\n")
#Second
num=20
if num> 0:
    if num>25:
        if num>50:
            if num>75:
                print("The Nested IF-ELSE Statements")
                print(f"{num} is greater than 75.\n")
            else:
                print("The Nested IF-ELSE Statements")
                print(f"{num} is not greater than 75.\n")
        else:
            print("The Nested IF-ELSE Statements")
            print(f"{num} is not greater than 50.\n")
    else:
        print("The Nested IF-ELSE Statements")    
        print(f"{num} is not greater than 25.\n")
else:
  print("The Nested IF-ELSE Statements")   
  print(f"{num} is not greater than 0.\n") 
  
  #Calculator
#Int Type
num1=int(input("Enter the num1:"))
num2=int(input("Enter the num2:"))
print("num1 + num2=",num1+num2)#Addition
print("num1 - num2=",num1-num2)#Subraction
print("num1 * num2=",num1*num2)#Multiplication
print("num1 / num2=",num1/num2)#Division
#Float Type
num1=float(input("Enter the num1:"))
num2=float(input("Enter the num2:"))
print("num1 + num2=",num1+num2)#Addition
print("num1 - num2=",num1-num2)#Subraction
print("num1 * num2=",num1*num2)#Multiplication
print("num1 / num2=",num1/num2)#Division

num1=int(input("Enter First Integer:"))
num2=int(input("Enter Second Integer:"))

#Bitwise AND
bitwise_and = num1 & num2

#Bitwise OR
bitwise_or = num1 | num2

#Bitwise XOR
bitwise_xor = num1 ^ num2

#Bitwise NOT
bitwise_not_num1 = ~num1
bitwise_not_num2 = ~num2

#Bitwise Left Shift 
left_shift = num1<<2
Left_shift = num2<<1

#Bitwise Right Shift
right_shift = num1>>1
Right_shift = num2>>1

print(f"\n Bitwise AND of {num1} & {num2} = {bitwise_and}")
print(f"\n Bitwise OR of {num1} | {num2} = {bitwise_or}")
print(f"\n Bitwise XOR of {num1} ^ {num2} = {bitwise_xor}")
print(f"\n Bitwise NOT of {num1} = {bitwise_not_num1}")
print(f"\n Bitwise NOT of {num2} = {bitwise_not_num2}")
print(f"\n Bitwise left shift of {num1} << 2 = {left_shift}")
print(f"\n Bitwise left shift of {num2} << 1 = {Left_shift}")
print(f"\n Bitwise right shift of {num1} >> 1 = {right_shift}")
print(f"\n Bitwise right shift of {num2} >> 1= {Right_shift}")

#Array of Integers (First and last Element)
array=[10,20,30,40,50]
print("First Element:",array[0])
print("Last Element:",array[-1])

#Slice from index 2 to 5
import array
arr=array.array('i',[10,20,30,40,50])
print("Elements from index 2 to 5:", arr[2:6])

#slice using negative index
arr=array.array('i',[10,20,30,40,50])
slice_arr=arr[-5:-2]
print("slicied array with negative index:",slice_arr)

#Slice Every Second Element
array=[10,20,30,40,50,60]
sec_elnt=array[::2]
print("Every second Element:",sec_elnt) 

#Slicing First four Element and there Sum
array=[5,10,15,20,25,30]
slice=array[:4]
total =0
for num in slice:
    total += num
print("Slicied Elements:",slice)
print("sum",total)

#reversed Array
import array
arr=array.array('i',[1,2,3,4,5,6])
rev_arr=arr[::-1]
print("Revrsed Array:",rev_arr)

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

#Areas
print("-----Areas-----")
#Rectangle
length = int(input("Enter the value:"))
breadth =int(input("Enter the value:"))
print("Area of Rectangle:",length*breadth)

#Square
Side_length =int(input("Enter the value:"))
print("Area of Square:",(Side_length)**2)

#Circle
Radius=int(input("Enter the value:"))
print("Area of circle:",22/7*(Radius)**2)
