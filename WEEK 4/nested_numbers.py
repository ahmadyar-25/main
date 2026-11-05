number = int(input("Enter a number: "))
for i in range(1, number+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

print("++++++++++++++++++++++++++++++++")
rev=number
for i in range(1, number+1):
    for j in range(1, rev+1):
        print(j, end=" ")
    rev-=1
    print()
