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
