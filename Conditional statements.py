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