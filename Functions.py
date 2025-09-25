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
