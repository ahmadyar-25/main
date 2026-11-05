import random

target=random.randint(1,100)
x=0

while True:
    guess=int(input("Guess the number: "))

    if guess==target:
        print("Value guessed!")
        break
    elif guess>target:
        print("Go lower!")
    elif guess<target:
        print("Go higher!")
    x=x+1
    if(x==3):
        print("Attempts ended!")
        break
