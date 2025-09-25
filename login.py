#Simple Login System
user_name=input("Enter Username:")
password=input("Enter Password:")
if user_name=="Sharifa" and password=="password":
     print("Access Granted! Login Successful")
elif user_name=="Sharifa" and password!="password":
    print("Incorrect Password")
else:
     print("Incorrect username and Password ! Try Again")    