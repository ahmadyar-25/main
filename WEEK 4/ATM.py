balance=50000

while True:
    print("     LAST ATM")
    print("+++++++++++++++++++++")
    print("1. Check balance\n2. Deposit Money\n3. Withdraw Money\n4. Exit")
    opt=int(input("Enter option: "))
    if opt == 1:
        print("Your balance is: ",balance)
    elif opt == 2:
        amount=int(input("Enter amount: "))
        if amount <=0:
            print("Invalid amount")
        else:
            balance+=amount
            print("Amount has been deposited. Your balance is: ",balance)
    elif opt == 3:
        amount=int(input("Enter amount: "))
        if amount <=0:
            print("Invalid amount")
        elif amount > balance:
            print("You don't have enough money!")
        else:
            balance-=amount
            print("Amount has been withdrawn. Your balance is: ",balance)
    elif opt == 4:
        print("Thank you for using LAST ATM!")
        break
    else:
        print("Invalid option")

