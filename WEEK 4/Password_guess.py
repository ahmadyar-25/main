username="ahmad"
password="python123"

attempts=0

while attempts<3:
    username_guess=input("Enter your username: ")
    password_guess=input("Enter your password: ")
    if username_guess=="" or password_guess=="":
        print("Username or password cannot be empty")
        attempts+=1
    elif username_guess==username and password_guess==password:
        print("**************************************\nYou guessed the correct username and password.\nUsername: ",username_guess, "\nPassword: ",password_guess,"\n**************************************")
        break
    else:
        attempts+=1
        print("Wrong username or password")
if attempts==3:
    print("Your account has been blocked.")