#Electricity Bill
print("----Electricity Bill-----")
units=int(input("Enter the Units:"))
if units >=1 and units <=100:
    print("Electricity Bill = ", units*5)
elif units >=101 and units <=200:
    print("Electricity Bill = ", units*7)
else:
    print("Electricity Bill =", units*10)
    