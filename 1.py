n=int(input("Enter the value of N:"))
def even_num():
    for i  in range(n):
        if i%2==0:
            print("Even")
        else:
            print("Odd")
even_num()