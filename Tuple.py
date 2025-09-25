#TUPLE    
colour=('red', 'blue','orange','green','pink')
print(colour)

#Access to ELement
colour=('red', 'blue','orange','green','pink')
print(colour[0])
print(colour[-1])

#Tuple Indexing
colour=('red', 'blue','orange','green','pink')
print(colour[0])
print(colour[2])
print(colour[-1])
print(colour[-2])

a=int(input("Enter the Value:"))
def fact(num): 
    num=0
    for i in range(1,a+1):
        num+=i
    print(f"The sum:",(num))
fact(a)

