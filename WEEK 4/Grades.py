print("     Student Grades")
print("+++++++++++++++++++++++++++++")
grades=[]
passed=0
failed=0

for i in range(10):
    while True:
        mark=int(input("Enter Student numbers: "))

        if 0<=mark<=100:

            grades.append(mark)

            if mark >= 90:
                grade = 'A'
            elif mark >= 80:
                grade = 'B'
            elif mark >= 70:
                grade = 'C'
            elif mark >= 60:
                grade = 'D'
            else:
                grade = 'F'

            print(f"Student {i+1}: ", grade)

            if mark >= 50:
                passed += 1
            else:
                failed += 1

            break
        else:
            print("Please enter a number between 0 and 100")


highest=max(grades)
avg=sum(grades)/len(grades)

print("Highest Grade: ", highest)
print("Average Grade: ", avg)
print("Passed Students: ", passed)
print("Failed Students: ", failed)





