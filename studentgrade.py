name = input("Enter student name: ")
maths = int(input("Enter Maths mark: "))
english = int(input("Enter English mark: "))
computer = int(input("Enter Computer mark: "))
science = int(input("Enter Science mark: "))
tamil = int(input("Enter Tamil mark: "))
total = maths + english + computer + science + tamil
average = total / 5
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "Fail"
print("\n----- STUDENT REPORT -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)
