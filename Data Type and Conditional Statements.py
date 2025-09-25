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