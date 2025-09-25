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