num1=int(input("Enter First Integer:"))
num2=int(input("Enter Second Integer:"))

#Bitwise AND
bitwise_and = num1 & num2

#Bitwise OR
bitwise_or = num1 | num2

#Bitwise XOR
bitwise_xor = num1 ^ num2

#Bitwise NOT
bitwise_not_num1 = ~num1
bitwise_not_num2 = ~num2

#Bitwise Left Shift 
left_shift = num1<<2
Left_shift = num2<<1

#Bitwise Right Shift
right_shift = num1>>1
Right_shift = num2>>1

print(f"\n Bitwise AND of {num1} & {num2} = {bitwise_and}")
print(f"\n Bitwise OR of {num1} | {num2} = {bitwise_or}")
print(f"\n Bitwise XOR of {num1} ^ {num2} = {bitwise_xor}")
print(f"\n Bitwise NOT of {num1} = {bitwise_not_num1}")
print(f"\n Bitwise NOT of {num2} = {bitwise_not_num2}")
print(f"\n Bitwise left shift of {num1} << 2 = {left_shift}")
print(f"\n Bitwise left shift of {num2} << 1 = {Left_shift}")
print(f"\n Bitwise right shift of {num1} >> 1 = {right_shift}")
print(f"\n Bitwise right shift of {num2} >> 1= {Right_shift}")

