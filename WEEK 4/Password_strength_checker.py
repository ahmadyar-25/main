sp_list=['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', ']', '^', '_', '`', '{', '|', '}', '~']
password=input("Enter Password: ")
x=0
if len(password)>=10:
    for i in range(0,len(password)):
        if password[i] in sp_list:
            x+=1
            break

    if x==0:
        print("Password does not have special characters!")
        exit(0)
    for i in range(0,len(password)):
        if password[i].isupper():
            x+=1
            break

    if x==1:
        print("Password does not have capital letters!")
        exit(0)
    else:
        print("Password is perfect!")

else:
    print("Password length should be greater than 10")