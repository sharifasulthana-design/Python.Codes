#Sum of First 5 Natural Numbers
sum=0     
for i in range(1,6):
     sum+=i
     print("THE SUM OF NUMBERS:",sum)
     
#Reverse Countdown   
print("Countdown")  
for i in range(5,0,-1):
     print(i)
     
#Square of the Numbers
print("Squares")     
for i in range(1,6):
     a=i*i
     print(a)
     
#EVEN AND POSITIVE     
num=int(input("Enter the Value:"))
if num%2==0 and num>=0: # if (num%2==0) & (num>=0)
     print("THE NUMBER IS EVEN")
     
else:
     print("THE NUMBER IS NOT EVEN")
     

