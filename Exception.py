#1
try:
    x=10/0
except ZeroDivisionError:
    print("X Cannot be divided by Zero")
finally:
    print("Program Ended")
    
#2
try:
    num=int("abc")
    x=10/0
except ValueError:
    print("X invalid Number")
except ZeroDivisionError:
    print("X Cannot be divided by Zero")
finally:
    print("Done")
    
#3
try:
    f=open("data.txt")
except Exception as e:
    print("Error:",e)
finally:
    print("File Handling is done")