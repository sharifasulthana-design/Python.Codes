#Multiple of 3 and 5
number=int(input("Enter the Number:"))
if number%3==0:
    if number%5==0:
        print("Number is Multiple of both 3 & 5!")
    else:
        print("Number is Not Multiple of 5")
else:
     print("Number is Not Multiple of 3") 