#Prime Number
number=int(input("Enter The Number:"))
if number%2 !=0 or number==2:
    if number%number==0:
        if number%3 !=0 or number==3:
            print("IT'S A PRIME NUMBER")
        else:                   
            print("IT'S NOT A PRIME NUMBER") 
    else:                   
         print("IT'S NOT A PRIME NUMBER")         
else:                   
    print("IT'S NOT A PRIME NUMBER")
    

    
#Optimized approach
print("----OPTIMIZED APPROACH---")
num=int(input("Enter a Number:"))
count=0
for i in range(1,num+1):
     if (num%i==0): #13%1==0,13%2==0...., 13%13==0
          count+=1 #count=1,count=2
if (count==2):
    print("The Given Number is A Prime Number")
else:   
    print("The Given Number is Not A Prime Number")
    



         