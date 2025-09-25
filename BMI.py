#BMI
print("-----Method 1-----")
weight=int(input("Enter The Weight:"))
height=int(input("Enter The Height:"))
BMI=weight/height
if BMI<=50:
    print("UNDER WEIGHT")
elif BMI>=50 and BMI<=80:
    print("NORMAL WEIGHT")
else:
    print("OVER WEIGHT")

print("---Method 2----")
weight=int(input("Enter The Weight:"))
height=int(input("Enter The Height:"))
BMI=weight/height
if BMI<=50:
   weight="UNDER WEIGHT"
elif BMI>=50 and BMI<=80:
    weight="NORMAL WEIGHT"
else:
    weight="OVER WEIGHT"
print(f"A Person with {BMI} BMI is {weight}.")


