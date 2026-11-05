import random

number=random.randint(1,100)
attempts=0
win=0
while attempts<7:
    guess=int(input("Guess the number: "))
    if guess<0 or guess>100:
        print("Guess the number between 0 and 100")
        continue
    attempts+=1
    if guess==number:
        if attempts==1:
            print("Perfect! You guessed the correct number in the first attempt.")
        else:
            print("You guessed the correct number.")
        win+=1
        break
    elif guess<number:
        print("Go Higher!")
        print("Remaining attempts: ", 7-attempts)
    elif guess>number:
        print("Go Lower!")
        print("Remaining attempts: ", 7 - attempts)

if attempts==7 and win==0:
    print("You failed to guess the correct number.\nCorrect number: ",number)