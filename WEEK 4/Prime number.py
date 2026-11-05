while True:
    start=int(input("Enter starting number: "))
    end=int(input("Enter ending number: "))
    if start<=end:
        break
    else:
        print("Starting number cannot be larger than ending number. Enter again!")
count=0
total=0
if start<2:
    start=2

for i in range(start,end+1):
    is_prime=True
    for j in range(2,i):
        if i%j==0:
            is_prime=False
            #Not a prime number
            break

    if is_prime:
        print("Prime number",i)
        count+=1
        total+=i

print("+++++++++++++++++++++++++++++++")
print("Total Prime Number",count)
print("Sum of Prime Number",total)