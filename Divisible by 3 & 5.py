#Number Divisible by 3 And 5
value =int(input("Enter the Value :"))
if value%3==0 and value%5==0:
    print("Number is Divisible By Both 3 & 5!")
elif value%3==0:
    print("Number is Divisible by 3 but not 5")
elif value%5==0:
    print("Number is Divisible by 5 but not 3")    
else:
    print("Number is not Divisible by both 3 & 5")