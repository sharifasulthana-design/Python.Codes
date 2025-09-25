for i in range (1,7):
    print(i+1)
    
# Loops : When we want to repeat same lines of code multiple time we use loops
#Case 1
    count=0
    while count<=10:
        print(count)
        count+=1
#    count=0
#  while count<=10:
#      print(count)
#       count+=1

#Case 2
marks=10
while marks!=40:
    marks=int(input("Enter marks:"))
    if marks>90:
        print("Grade A")
    elif marks>80:
        print("Grade B ")
    elif marks>50:
        print("Grade C")
    else:
        print("Fail")

