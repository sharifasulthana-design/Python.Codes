# BREAK
for i in range(1,10):
    if i ==5:
        print("breaking the loop at number 5")  
        break
    print("number:",i)
    
# first even number
count = 0
for i in range(1,100):
    if i%2==0:
        print(f"the first even number is {i}" )
        break
    print("Number:",i)

# first even number in list
my_list=[4,5,6,3,2,6,9,7,5,4,]
for i in my_list: 
    if i%2==0:
        print(f"Found! {i} is the first even number" )
        break
    print("Number:",i) 
else:
    print("there is no even number in given")

# user input simulation
while True:
    user_name = input("Enter the Name::")
    if user_name=="Sharifa":
        print("Exiring the loop.....")
        break
    else:
        print("Entered:",user_name)
#Number
while True:
    number = int(input("Enter the number:"))
    if number ==3:
        print(f"Found the Desired Number {number}")
        break
    print("Entered:",number)     
        
#Continue
for i in range(1,6):
    if i==3:
        print("Skiping the number 3")
        continue
    print(i)
    
#Skipping the -ve numbers
num=[1,-3,4,6,-7]
for i in num:
    if i<0:
        print(f"Skipping the {i}")
        continue
    print(i)   
    
#Skipping the multiples of 3(Using the list)
num=[2,5,3,15,10,9,6]
for i in num:
    if i%3==0:
        print(f"skipping {i} is the multiple of 3")
        continue
    print(i)
    
#skipping the multiple of 3
for i in range(1,10):
    if i%3==0:
        print(f"skipping {i} is the multiple of 3")
        continue
    print(i)
    
#PASS
for i in range(1,5):
    if i==2:
        pass
    print("number",i)
     
#pass in IF Statement
for i in range(1,20):
    if i%2==0:
        pass
    print("number:",i)