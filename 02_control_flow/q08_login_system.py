USERNAME = "admin"
PASSWORD = "python123"
MAX_ATTEMPTS = 3

curr_attempts = 0

for i in range(MAX_ATTEMPTS):
    username = input("Enter the user name : ")
    password = input("enter password : ")
        
    if username == USERNAME and password == PASSWORD :
        print("Login successful")
        break
    else:
        curr_attempts+=1
        print("Try again ")
        print(f"remaining attempts. : {MAX_ATTEMPTS - curr_attempts}")
        
else:
    print("Account locked")