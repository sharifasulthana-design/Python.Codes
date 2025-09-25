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

